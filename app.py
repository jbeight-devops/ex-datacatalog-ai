"""
데이터 카탈로그 검색 Agent
LangGraph와 RAG를 사용하여 테이블/컬럼 메타데이터를 검색하는 AI Agent
"""

import os
import csv
import glob
from typing import TypedDict, List, Annotated, Dict
from operator import add
from collections import defaultdict

from dotenv import load_dotenv

from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from langgraph.graph import StateGraph, END

# .env 파일 로드
load_dotenv()


# ==================== 메타데이터 로딩 ====================

def load_metadata_from_csv(csv_dir: str = "datacatalog") -> List[Dict]:
    """
    datacatalog 폴더 내 모든 CSV 파일에서 메타데이터를 로드하여 구조화된 형태로 변환

    CSV 형식:
    table_name,column_name,column_description,data_type,key_type,remarks
    """
    # datacatalog 폴더 내 모든 .csv 파일 찾기
    csv_pattern = os.path.join(csv_dir, "*.csv")
    csv_files = glob.glob(csv_pattern)

    if not csv_files:
        raise FileNotFoundError(f"CSV 파일을 찾을 수 없습니다: {csv_dir}")

    print(f"   발견된 CSV 파일: {len(csv_files)}개")
    for csv_file in csv_files:
        print(f"   - {os.path.basename(csv_file)}")

    # 테이블별로 컬럼 정보를 그룹화
    tables_dict = defaultdict(lambda: {"columns": [], "remarks": set()})

    # 모든 CSV 파일 읽기
    for csv_path in csv_files:
        print(f"   로딩 중: {os.path.basename(csv_path)}")

        with open(csv_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                table_name = row['table_name'].strip()
                column_name = row['column_name'].strip()
                column_description = row['column_description'].strip()
                data_type = row['data_type'].strip()
                key_type = row.get('key_type', '').strip()
                remarks = row.get('remarks', '').strip()

                # 컬럼 정보 추가
                column_info = {
                    "name": column_name,
                    "type": data_type,
                    "description": column_description,
                    "key_type": key_type
                }
                tables_dict[table_name]["columns"].append(column_info)

                # remarks 수집 (테이블 설명에 사용)
                if remarks:
                    tables_dict[table_name]["remarks"].add(remarks)

    # 최종 METADATA_CATALOG 형식으로 변환
    metadata_catalog = []
    for table_name, table_data in tables_dict.items():
        # remarks를 테이블 설명으로 조합
        table_description = ", ".join(sorted(table_data["remarks"])) if table_data["remarks"] else f"{table_name} 테이블"

        metadata_catalog.append({
            "table_name": table_name,
            "table_description": table_description,
            "columns": table_data["columns"]
        })

    return metadata_catalog


# ==================== Vector Store 초기화 ====================

def create_metadata_documents(metadata_catalog: List[Dict]):
    """메타데이터를 Document 객체로 변환"""
    documents = []

    for table in metadata_catalog:
        table_name = table["table_name"]
        table_desc = table["table_description"]

        for column in table["columns"]:
            # Key type 정보 추가
            key_info = f" (키: {column['key_type']})" if column.get('key_type') else ""

            # 각 컬럼을 개별 Document로 생성
            content = f"""
테이블: {table_name}
테이블 설명: {table_desc}
컬럼명: {column['name']}{key_info}
데이터 타입: {column['type']}
컬럼 설명: {column['description']}
"""
            metadata = {
                "table_name": table_name,
                "column_name": column['name'],
                "column_type": column['type'],
                "table_description": table_desc,
                "column_description": column['description'],
                "key_type": column.get('key_type', '')
            }

            documents.append(Document(page_content=content, metadata=metadata))

    return documents


def initialize_vector_store(csv_dir: str = None):
    """FAISS Vector Store 초기화"""
    # 1. 현재 app.py 파일이 위치한 디렉토리 경로를 얻습니다.
    if csv_dir is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        csv_dir = os.path.join(base_dir, "datacatalog")

    # CSV에서 메타데이터 로드
    metadata_catalog = load_metadata_from_csv(csv_dir)

    # Document 객체로 변환
    documents = create_metadata_documents(metadata_catalog)

    # Azure OpenAI Embeddings 생성
    embeddings = AzureOpenAIEmbeddings(
        azure_deployment=os.getenv("AOAI_DEPLOY_EMBED_3_SMALL"),
        openai_api_version=os.getenv("AOAI_API_VERSION", "2024-02-15-preview"),
        azure_endpoint=os.getenv("AOAI_ENDPOINT"),
        api_key=os.getenv("AOAI_API_KEY")
    )

    # Vector Store 생성
    vector_store = FAISS.from_documents(documents, embeddings)

    return vector_store, metadata_catalog


# ==================== LangGraph State 정의 ====================

class AgentState(TypedDict):
    """Agent의 상태를 정의하는 TypedDict"""
    messages: Annotated[List, add]  # 대화 히스토리
    user_query: str  # 사용자 질의
    intent: str  # 질문 의도 (general | catalog_search)
    retrieved_metadata: List[dict]  # 검색된 메타데이터
    final_answer: str  # 최종 답변


# ==================== Agent 노드 함수들 ====================

def classify_intent(state: AgentState, llm) -> AgentState:
    """
    사용자 질문의 의도를 분류: 일반 질문 vs 데이터 카탈로그 검색
    """
    user_query = state["user_query"]

    # 의도 분류 프롬프트
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="""당신은 사용자 질문의 의도를 분류하는 전문가입니다.
사용자의 질문을 분석하여 다음 두 가지 중 하나로 분류하세요:

1. "catalog_search": 데이터베이스 테이블, 컬럼, 스키마 등 데이터 카탈로그와 관련된 질문
   예시:
   - "제품 가격 정보가 있는 컬럼 알려줘"
   - "고객 정보는 어느 테이블에 있어?"
   - "매출 데이터를 보려면 어떤 테이블을 봐야 해?"
   - "카테고리별로 제품을 분류하고 싶어"

2. "general": 데이터 카탈로그와 무관한 일반적인 질문이나 대화
   예시:
   - "안녕하세요"
   - "오늘 날씨 어때?"
   - "파이썬으로 리스트를 정렬하는 방법은?"

답변은 반드시 "catalog_search" 또는 "general" 중 하나만 출력하세요."""),
        HumanMessage(content=f"질문: {user_query}")
    ])

    # LLM 호출
    response = llm.invoke(prompt.format_messages())
    intent = response.content.strip().lower()

    # 안전장치: 예상하지 못한 답변 처리
    if intent not in ["catalog_search", "general"]:
        intent = "general"

    return {
        "messages": state["messages"],
        "user_query": user_query,
        "intent": intent,
        "retrieved_metadata": [],
        "final_answer": ""
    }


def answer_general_question(state: AgentState, llm) -> AgentState:
    """
    일반 질문에 대한 답변 생성
    """
    user_query = state["user_query"]

    # 일반 질문 답변 프롬프트
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="""당신은 친절한 AI 어시스턴트입니다.
사용자의 일반적인 질문에 대해 정확하고 친절하게 답변하세요.
만약 데이터 카탈로그에 대한 질문이라면, 더 구체적으로 질문해달라고 안내하세요.
답변은 한국어로 작성하세요."""),
        HumanMessage(content=user_query)
    ])

    # LLM 호출
    response = llm.invoke(prompt.format_messages())
    final_answer = response.content

    return {
        "messages": state["messages"] + [AIMessage(content=final_answer)],
        "user_query": user_query,
        "intent": state["intent"],
        "retrieved_metadata": [],
        "final_answer": final_answer
    }


def retrieve_metadata(state: AgentState, vector_store) -> AgentState:
    """
    RAG: 사용자 질의를 기반으로 관련 메타데이터 검색
    """
    user_query = state["user_query"]

    # Vector Store에서 유사도 검색
    results = vector_store.similarity_search(user_query, k=5)

    retrieved_metadata = []
    for doc in results:
        retrieved_metadata.append({
            "table_name": doc.metadata["table_name"],
            "column_name": doc.metadata["column_name"],
            "column_type": doc.metadata["column_type"],
            "table_description": doc.metadata["table_description"],
            "column_description": doc.metadata["column_description"],
            "key_type": doc.metadata.get("key_type", ""),
            "relevance_score": "high"  # 실제로는 similarity score 사용 가능
        })

    return {
        "messages": state["messages"],
        "user_query": user_query,
        "intent": state.get("intent", "catalog_search"),
        "retrieved_metadata": retrieved_metadata,
        "final_answer": ""
    }


def generate_answer(state: AgentState, llm) -> AgentState:
    """
    검색된 메타데이터를 바탕으로 사용자 질의에 대한 답변 생성
    """
    user_query = state["user_query"]
    retrieved_metadata = state["retrieved_metadata"]

    # 검색된 메타데이터를 텍스트로 포맷팅
    metadata_context = "\n\n".join([
        f"테이블: {meta['table_name']}\n"
        f"테이블 설명: {meta['table_description']}\n"
        f"컬럼: {meta['column_name']} ({meta['column_type']})\n"
        f"컬럼 설명: {meta['column_description']}"
        for meta in retrieved_metadata
    ])

    # 프롬프트 생성
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="""당신은 데이터 카탈로그 전문가입니다.
사용자의 질문에 대해 검색된 메타데이터를 바탕으로 정확하고 친절하게 답변하세요.
답변 시 다음 정보를 포함하세요:
1. 관련 테이블명
2. 해당 컬럼명과 데이터 타입
3. 컬럼에 대한 설명
4. 필요시 추가 컨텍스트나 사용 팁

답변은 한국어로 작성하세요."""),
        HumanMessage(content=f"""
사용자 질문: {user_query}

검색된 메타데이터:
{metadata_context}

위 메타데이터를 기반으로 사용자 질문에 답변해주세요.
""")
    ])

    # LLM 호출
    response = llm.invoke(prompt.format_messages())
    final_answer = response.content

    return {
        "messages": state["messages"] + [AIMessage(content=final_answer)],
        "user_query": user_query,
        "intent": state.get("intent", "catalog_search"),
        "retrieved_metadata": retrieved_metadata,
        "final_answer": final_answer
    }


# ==================== LangGraph Workflow 구성 ====================

def route_by_intent(state: AgentState) -> str:
    """
    의도에 따라 다음 노드를 결정하는 라우팅 함수
    """
    intent = state.get("intent", "general")
    if intent == "catalog_search":
        return "retrieve"
    else:
        return "answer_general"


def create_agent_workflow(vector_store, llm):
    """LangGraph를 사용한 Agent Workflow 생성"""

    # StateGraph 생성
    workflow = StateGraph(AgentState)

    # 노드 추가
    workflow.add_node("classify_intent", lambda state: classify_intent(state, llm))
    workflow.add_node("answer_general", lambda state: answer_general_question(state, llm))
    workflow.add_node("retrieve", lambda state: retrieve_metadata(state, vector_store))
    workflow.add_node("generate", lambda state: generate_answer(state, llm))

    # 엣지 정의
    workflow.set_entry_point("classify_intent")

    # 조건부 라우팅: 의도에 따라 분기
    workflow.add_conditional_edges(
        "classify_intent",
        route_by_intent,
        {
            "retrieve": "retrieve",
            "answer_general": "answer_general"
        }
    )

    # 일반 질문은 바로 종료
    workflow.add_edge("answer_general", END)

    # 카탈로그 검색은 retrieve -> generate -> 종료
    workflow.add_edge("retrieve", "generate")
    workflow.add_edge("generate", END)

    # 컴파일
    app = workflow.compile()

    return app


# ==================== Main 실행 ====================

def main():
    """메인 실행 함수"""
    print("=" * 60)
    print("데이터 카탈로그 검색 Agent")
    print("=" * 60)
    print("\n초기화 중...")

    # OpenAI API Key 확인
    if not os.getenv("AOAI_API_KEY"):
        print("⚠️  AOAI_API_KEY 환경변수를 설정해주세요.")
        return

    # Vector Store 초기화
    print("1. CSV에서 메타데이터 로딩 중...")
    vector_store, metadata_catalog = initialize_vector_store()
    total_columns = sum(len(table["columns"]) for table in metadata_catalog)
    print(f"   ✓ {len(metadata_catalog)}개 테이블, {total_columns}개 컬럼 로딩 완료")

    # LLM 초기화
    print("2. LLM 초기화 중...")
    llm = AzureChatOpenAI(
        azure_deployment=os.getenv("AOAI_DEPLOY_GPT4O_MINI", "gpt-4o-mini"),
        openai_api_version=os.getenv("AOAI_API_VERSION", "2024-02-15-preview"),
        azure_endpoint=os.getenv("AOAI_ENDPOINT"),
        api_key=os.getenv("AOAI_API_KEY"),
        temperature=0
    )
    print("   ✓ Azure OpenAI LLM 준비 완료")

    # Agent Workflow 생성
    print("3. Agent Workflow 생성 중...")
    agent = create_agent_workflow(vector_store, llm)
    print("   ✓ LangGraph Agent 준비 완료\n")

    print("=" * 60)
    print("준비 완료! 질문을 입력하세요. (종료: 'quit' 또는 'exit')")
    print("=" * 60)
    print("\n예시 질문:")
    print("  - 제품 가격 정보가 있는 컬럼 알려줘")
    print("  - 고객 정보는 어느 테이블에 있어?")
    print("  - 매출 관련 데이터를 보려면 어떤 테이블을 봐야 해?")
    print("  - 카테고리별로 제품을 분류하고 싶어")
    print()

    # 대화 루프
    while True:
        try:
            user_input = input("\n질문: ").strip()

            if user_input.lower() in ['quit', 'exit', '종료']:
                print("\n👋 Agent를 종료합니다.")
                break

            if not user_input:
                continue

            # Agent 실행
            print("\n🔍 처리 중...")
            initial_state = {
                "messages": [HumanMessage(content=user_input)],
                "user_query": user_input,
                "intent": "",
                "retrieved_metadata": [],
                "final_answer": ""
            }

            result = agent.invoke(initial_state)

            # 결과 출력
            intent = result.get("intent", "")

            # 카탈로그 검색인 경우에만 메타데이터 표시
            if intent == "catalog_search" and result["retrieved_metadata"]:
                print("\n" + "=" * 60)
                print("📋 검색된 메타데이터:")
                print("=" * 60)
                for i, meta in enumerate(result["retrieved_metadata"], 1):
                    key_info = f" [{meta['key_type']}]" if meta.get('key_type') else ""
                    print(f"\n{i}. {meta['table_name']}.{meta['column_name']}{key_info}")
                    print(f"   타입: {meta['column_type']}")
                    print(f"   설명: {meta['column_description']}")

            print("\n" + "=" * 60)
            print("💡 답변:")
            print("=" * 60)
            print(result["final_answer"])

        except KeyboardInterrupt:
            print("\n\n👋 Agent를 종료합니다.")
            break
        except Exception as e:
            print(f"\n❌ 오류 발생: {e}")
            continue


if __name__ == "__main__":
    main()
