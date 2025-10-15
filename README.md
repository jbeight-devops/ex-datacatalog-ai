# 데이터 카탈로그 검색 Agent

## 개요
데이터 카탈로그 데이터 기반으로 필요한 정보를 검색하고, SQL 문 생성 등에 활용하고자 함

## 목표

사용자의 질문 의도를 분석하여 데이터 카탈로그 검색 또는 일반 질문에 대한 답변을 제공합니다.

## 주요 기능

- **의도 분석**: 사용자 질문이 데이터 카탈로그 관련 질문인지 일반 질문인지 자동 분류
- **RAG 기반 검색**: Vector Store를 활용한 메타데이터 유사도 검색
- **LangGraph Workflow**: 조건부 라우팅을 통한 효율적인 처리 흐름
- **Streamlit UI**: 사용자 친화적인 웹 인터페이스

## 아키텍처

```mermaid
flowchart TB
    A[사용자가 질문] --> B{의도 분석};
    B --> C{일반 질문};
    B --> D{데이터 카탈로그 검색};
    C --> E[답변];
    D --> F[RAG 검색];
    F --> G[메타데이터 기반 답변];
    G --> E;
```

## 프로젝트 구조

```
myaiagent/
├── app.py                  # CLI 실행 파일 (LangGraph Agent 코어)
├── app/
│   └── main.py              # Streamlit UI 실행 파일
├── datacatalog/            # 메타데이터 저장 폴더
│   └── fake_table.csv      # 테이블/컬럼 메타데이터
├── docs/                   # 문서 폴더
│   ├── prd.md             # 제품 요구사항 문서
│   ├── UI.md              # UI 상세 명세
│   └── Screenshot_*.png   # UI 스크린샷
├── .env                    # 환경 변수 설정 (gitignore)
├── .env.example           # 환경 변수 템플릿
├── .gitignore             # Git 제외 파일 목록
├── requirements.txt        # 의존성 패키지
└── README.md              # 프로젝트 설명 (이 파일)
```

## 설치 방법

### 1. 가상환경 생성 및 활성화

```bash
python -m venv myvenv
source myvenv/bin/activate  # macOS/Linux
# myvenv\Scripts\activate   # Windows
```

### 2. 패키지 설치

```bash
pip install -r requirements.txt
```

### 3. 환경 변수 설정

`.env.example` 파일을 복사하여 `.env` 파일을 생성하고, Azure OpenAI 설정을 추가하세요:

```bash
cp .env.example .env
```

`.env` 파일 예시:
```
AOAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AOAI_API_KEY=your-api-key-here
AOAI_DEPLOY_GPT4O_MINI=gpt-4o-mini
AOAI_DEPLOY_EMBED_3_SMALL=text-embedding-3-small
AOAI_API_VERSION=2024-02-15-preview
```

> **중요**: `.env` 파일은 민감한 정보를 포함하므로 Git에 커밋하지 마세요. (`.gitignore`에 이미 포함됨)

## 사용 방법

### CLI 버전 실행

```bash
python app.py
```

터미널에서 대화형으로 질문을 입력할 수 있습니다.

**예시:**
```
질문: 제품 가격 정보가 있는 컬럼 알려줘

🔍 처리 중...

============================================================
📋 검색된 메타데이터:
============================================================

1. product.price [PK]
   타입: DECIMAL(10,2)
   설명: 판매가

============================================================
💡 답변:
============================================================
제품 가격 정보는 'product' 테이블의 'price' 컬럼에 있습니다.
...
```

### Streamlit UI 실행

```bash
streamlit run app/main.py
```

브라우저에서 `http://localhost:8501`로 접속하여 웹 UI를 사용할 수 있습니다.

**주요 기능:**
- 채팅 인터페이스로 질문 입력
- 사이드바에서 전체 데이터 카탈로그 확인
- 예시 질문 버튼으로 빠른 테스트
- 검색된 메타데이터 상세 정보 확인

## 메타데이터 형식

`datacatalog/fake_table.csv` 형식:

```csv
table_name,column_name,column_description,data_type,key_type,remarks
product,product_id,제품 고유 식별자,INT,PK,제품 기본 정보
product,product_name,제품명,VARCHAR(255),,제품 기본 정보
...
```

## 기술 스택

### Backend
- **LangGraph**: Agent workflow 구성 및 조건부 라우팅
- **LangChain**: LLM 통합 및 RAG 파이프라인
- **FAISS**: 벡터 유사도 검색 (Vector Store)
- **Azure OpenAI**:
  - GPT-4o-mini: 의도 분류 및 답변 생성
  - text-embedding-3-small: 벡터 임베딩

### Frontend
- **Streamlit**: 웹 UI 프레임워크

## 질문 예시

### 데이터 카탈로그 질문
- "매출 관련 데이터를 보려면 어떤 테이블을 봐야 해?"
- "고객 정보는 어느 테이블에 있어?"
- "제품 가격 정보가 있는 컬럼 알려줘"
- "카테고리별로 제품을 분류하고 싶어"
- "월별 제품의 판매 수량을 집계하는 SQL 작성해줘"

### 일반 질문
- "오늘 점심메뉴 추천해줘."
- "파이선으로 csv 파일에서 특정 항목의 데이터만 추출하는 코드 작성해줘."

## 문서

- [PRD (제품 요구사항 문서)](./docs/prd.md)
- [UI 상세 명세](./docs/UI.md)

## 미리보기

![UI 미리보기](./docs/Screenshot_UI1.png)
![UI 미리보기](./docs/Screenshot_UI2.png)

## 라이선스

이 프로젝트는 학습 목적으로 만들어졌습니다.