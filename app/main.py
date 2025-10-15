"""
데이터 카탈로그 검색 Agent - Streamlit UI
LangGraph와 RAG를 사용하여 테이블/컬럼 메타데이터를 검색하는 AI Agent
"""

import os
import sys
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.messages import HumanMessage

# 상위 디렉토리를 sys.path에 추가
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# app.py의 함수들 import
from app import initialize_vector_store, create_agent_workflow

# .env 파일 로드
load_dotenv()


# ==================== Streamlit 설정 ====================

st.set_page_config(
    page_title="데이터 카탈로그 검색 Agent",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 데이터 카탈로그 검색 Agent")
st.markdown("""
이 Agent는 데이터베이스 테이블과 컬럼 메타데이터를 검색하는 AI 어시스턴트입니다.
- **데이터 카탈로그 질문**: 테이블, 컬럼, 스키마 등 데이터 구조에 대한 질문
- **일반 질문**: 일반적인 대화나 질문도 가능합니다.
""")


# ==================== 세션 상태 초기화 ====================

@st.cache_resource
def init_agent():
    """Agent 초기화 (캐싱)"""
    # OpenAI API Key 확인
    if not os.getenv("AOAI_API_KEY"):
        st.error("⚠️ AOAI_API_KEY 환경변수를 설정해주세요.")
        st.stop()

    # Vector Store 초기화
    with st.spinner("메타데이터 로딩 중..."):
        vector_store, metadata_catalog = initialize_vector_store()

    # LLM 초기화
    llm = AzureChatOpenAI(
        azure_deployment=os.getenv("AOAI_DEPLOY_GPT4O_MINI", "gpt-4o-mini"),
        openai_api_version=os.getenv("AOAI_API_VERSION", "2024-02-15-preview"),
        azure_endpoint=os.getenv("AOAI_ENDPOINT"),
        api_key=os.getenv("AOAI_API_KEY"),
        temperature=0
    )

    # Agent Workflow 생성
    agent = create_agent_workflow(vector_store, llm)

    return agent, metadata_catalog


# Agent 초기화
agent, metadata_catalog = init_agent()

# 세션 상태 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []


# ==================== 사이드바 정보 ====================

with st.sidebar:
    st.header("📊 데이터 카탈로그 정보")

    # 메타데이터 통계
    total_tables = len(metadata_catalog)
    total_columns = sum(len(table["columns"]) for table in metadata_catalog)

    # 통계 정보를 컬럼으로 나누어 표시
    col1, col2 = st.columns(2)
    with col1:
        st.metric(
            label="테이블",
            value=total_tables,
            delta=None,
            help="전체 데이터베이스 테이블 수"
        )
    with col2:
        st.metric(
            label="컬럼",
            value=total_columns,
            delta=None,
            help="전체 컬럼 수"
        )

    st.divider()

    # 테이블 목록
    st.subheader("테이블 목록")
    for table in metadata_catalog:
        with st.expander(f"📁 {table['table_name']}"):
            st.caption(table['table_description'])
            st.write(f"**컬럼 수**: {len(table['columns'])}")

            # 컬럼 목록 표시
            for col in table['columns']:
                key_badge = f" `{col.get('key_type')}`" if col.get('key_type') else ""
                st.markdown(f"- **{col['name']}** ({col['type']}){key_badge}")
                st.caption(f"  _{col['description']}_")

    st.divider()

    # 예시 질문
    st.subheader("💡 질문 예시")

    st.caption("**데이터 카탈로그 질문**")
    catalog_questions = [
        "매출 관련 데이터를 보려면 어떤 테이블을 봐야 해?",
        "고객 정보는 어느 테이블에 있어?",
        "제품 가격 정보가 있는 컬럼 알려줘",
        "카테고리별로 제품을 분류하고 싶어",
        "월별 제품의 판매 수량을 집계하는 SQL 작성해줘"
    ]

    for q in catalog_questions:
        if st.button(q, key=f"catalog_{q}", use_container_width=True):
            st.session_state.example_question = q

    st.divider()

    st.caption("**일반 질문**")
    general_questions = [
        "오늘 점심메뉴 추천해줘.",
        "파이선으로 csv 파일에서 특정 항목의 데이터만 추출하는 코드 작성해줘."
    ]

    for q in general_questions:
        if st.button(q, key=f"general_{q}", use_container_width=True):
            st.session_state.example_question = q


# ==================== 메인 채팅 인터페이스 ====================

# 대화 히스토리 표시
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        # 메타데이터가 있는 경우 표시
        if "metadata" in message and message["metadata"]:
            with st.expander("📋 검색된 메타데이터 보기"):
                for i, meta in enumerate(message["metadata"], 1):
                    key_info = f" `{meta['key_type']}`" if meta.get('key_type') else ""
                    st.markdown(f"**{i}. {meta['table_name']}.{meta['column_name']}**{key_info}")
                    st.caption(f"타입: {meta['column_type']}")
                    st.caption(f"설명: {meta['column_description']}")
                    if i < len(message["metadata"]):
                        st.divider()


# 예시 질문 처리
if "example_question" in st.session_state:
    user_input = st.session_state.example_question
    del st.session_state.example_question
else:
    # 사용자 입력
    user_input = st.chat_input("질문을 입력하세요...")

# 사용자 입력 처리
if user_input:
    # 사용자 메시지 추가
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    # Agent 실행
    with st.chat_message("assistant"):
        with st.spinner("생각 중..."):
            # Agent 실행
            initial_state = {
                "messages": [HumanMessage(content=user_input)],
                "user_query": user_input,
                "intent": "",
                "retrieved_metadata": [],
                "final_answer": ""
            }

            result = agent.invoke(initial_state)

            # 답변 표시
            st.markdown(result["final_answer"])

            # 메타데이터가 있는 경우 표시
            if result.get("intent") == "catalog_search" and result["retrieved_metadata"]:
                with st.expander("📋 검색된 메타데이터 보기", expanded=False):
                    for i, meta in enumerate(result["retrieved_metadata"], 1):
                        key_info = f" `{meta['key_type']}`" if meta.get('key_type') else ""
                        st.markdown(f"**{i}. {meta['table_name']}.{meta['column_name']}**{key_info}")
                        st.caption(f"타입: {meta['column_type']}")
                        st.caption(f"설명: {meta['column_description']}")
                        if i < len(result["retrieved_metadata"]):
                            st.divider()

    # 어시스턴트 메시지 저장
    st.session_state.messages.append({
        "role": "assistant",
        "content": result["final_answer"],
        "metadata": result.get("retrieved_metadata", [])
    })


# ==================== 푸터 ====================

st.divider()

col1, col2 = st.columns(2)
with col1:
    if st.button("🗑️ 대화 기록 초기화", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

with col2:
    st.caption("Powered by LangGraph + RAG")
