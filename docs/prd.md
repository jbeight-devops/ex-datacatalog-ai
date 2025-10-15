# 데이터 카탈로그 검색 Agent - PRD (Product Requirements Document)

## 목표
데이터 카탈로그 검색 Agent
LangGraph와 RAG를 사용하여 테이블/컬럼 메타데이터를 검색하는 AI Agent

사용자의 질문 의도를 자동으로 분석하여:
- 데이터 카탈로그 관련 질문에는 RAG 기반 메타데이터 검색 제공
- 일반 질문에는 직접적인 답변 제공

## 사전 준비

### 데이터 구조
- `/datacatalog` 폴더 하위에 테이블/컬럼 메타데이터 CSV 파일 위치
- CSV 형식:
  ```csv
  table_name,column_name,column_description,data_type,key_type,remarks
  ```

### 환경 설정
- Azure OpenAI API 키 및 엔드포인트 설정 (.env 파일)
- Python 3.10+ 환경
- 필수 패키지: langchain, langgraph, streamlit, faiss-cpu 등

## Process Flow

```mermaid
flowchart TB
    A[사용자가 질문] --> B{의도 분석};
    B -->|일반 질문| C[LLM 직접 답변];
    B -->|데이터 카탈로그 검색| D[RAG 검색];
    D --> E[메타데이터 검색];
    E --> F[컨텍스트 기반 답변 생성];
    C --> G[답변 출력];
    F --> G;
```

### 상세 워크플로우

1. **의도 분류 (classify_intent)**
   - LLM을 사용하여 사용자 질문 분석
   - 분류: "catalog_search" 또는 "general"

2. **조건부 라우팅 (route_by_intent)**
   - catalog_search → RAG 검색 노드로 이동
   - general → 일반 답변 노드로 이동

3. **RAG 검색 (retrieve_metadata)**
   - FAISS Vector Store에서 유사도 검색
   - 상위 5개 관련 메타데이터 추출

4. **답변 생성 (generate_answer / answer_general_question)**
   - 검색된 메타데이터 기반 답변 생성 (카탈로그 검색)
   - 직접 답변 생성 (일반 질문)

## 기술 스택

### Backend
- **LangGraph**: Agent workflow 구성 및 조건부 라우팅
- **LangChain**: LLM 통합 및 RAG 파이프라인
- **FAISS**: 벡터 유사도 검색
- **Azure OpenAI**:
  - GPT-4o-mini: 의도 분류 및 답변 생성
  - text-embedding-3-small: 벡터 임베딩

### Frontend
- **Streamlit**: 웹 UI 프레임워크

## 사용자 화면

### UI 구성
- **Streamlit 웹 인터페이스** 구현
- **채팅 형태**의 대화형 UI
- **사이드바**:
  - 데이터 카탈로그 통계 (테이블 수, 컬럼 수)
  - 전체 테이블/컬럼 목록
  - 예시 질문 버튼

### 주요 기능

#### 1. 채팅 인터페이스
- 사용자 질문 입력창
- 대화 히스토리 표시
- AI 응답 실시간 표시

#### 2. 메타데이터 표시
- 검색된 메타데이터를 접을 수 있는 Expander로 제공
- 테이블명, 컬럼명, 데이터 타입, 설명 표시
- 키 타입 (PK, FK) 뱃지 표시

#### 3. 예시 질문 버튼
- 클릭 시 자동으로 질문 입력

#### 4. 대화 기록 관리
- 세션 기반 대화 히스토리 유지
- 대화 기록 초기화 버튼

### 질문 예시

#### 데이터 카탈로그 질문
- "매출 관련 데이터를 보려면 어떤 테이블을 봐야 해?"
- "고객 정보는 어느 테이블에 있어?"
- "제품 가격 정보가 있는 컬럼 알려줘"
- "카테고리별로 제품을 분류하고 싶어"
- "월별 제품의 판매 수량을 집계하는 SQL 작성해줘"

#### 일반 질문
- "오늘 점심메뉴 추천해줘."
- "파이선으로 csv 파일에서 특정 항목의 데이터만 추출하는 코드 작성해줘."

## 구현 파일 구조

```
myaiagent/
├── app.py                  # CLI 기반 Agent 코어 로직
├── app/
│   └── main.py            # Streamlit UI
├── datacatalog/            # 메타데이터 저장
│   └── fake_table.csv
├── docs/
│   ├── prd.md             # 이 문서
│   ├── UI.md              # UI 상세 명세
│   └── Screenshot_*.png   # UI 스크린샷
├── .env                    # 환경 변수 (gitignore)
├── .env.example           # 환경 변수 템플릿
├── .gitignore
├── requirements.txt
└── README.md
```

## 주요 요구사항

### 기능적 요구사항
1. 사용자 질문 의도 자동 분류
2. 데이터 카탈로그 메타데이터 RAG 검색
3. 검색 결과 기반 답변 생성
4. 일반 질문 직접 답변
5. 대화 히스토리 관리

### 비기능적 요구사항
1. 응답 시간: 5초 이내
2. 검색 정확도: 관련 메타데이터 Top 5
3. UI 반응성: 즉각적인 피드백
4. 확장성: 추가 테이블/컬럼 쉽게 추가 가능

## 향후 개선 사항
- 다국어 지원
- 검색 결과 정확도 개선 (Hybrid Search)
- SQL 쿼리 자동 생성 및 검증
- 사용자 피드백 수집 및 학습
- 테이블 간 관계(Join) 정보 활용