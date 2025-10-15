제공해 주신 README.md 파일과 요청하신 문서 양식에 맞춰 **데이터 카탈로그 검색 AI Agent** 프로젝트 문서를 작성했습니다.

-----

# 데이터 카탈로그 검색 AI Agent

## 1\. 과제 개요 - 프로젝트 기획 배경 및 핵심 내용

이 프로젝트는 **데이터 카탈로그(Data Catalog)의 메타데이터 및 지식 정보를 활용하여, 사용자의 자연어 질문에 답하고, 데이터 검색을 최적화하며, SQL 문 생성 등에 활용하는 AI Agent를 개발**하는 것을 목표로 합니다.

  * **기획 배경 및 목적:** 데이터가 방대해짐에 따라 사용자들이 필요한 데이터를 찾는 데 소요되는 비효율성을 해소하고, 복잡한 SQL 문 작성 없이도 자연어로 데이터를 활용할 수 있도록 분석 진입 장벽을 낮추고자 기획되었습니다.
  * **핵심 내용:**
      * **의도 분석:** 질문의 성격(데이터 카탈로그 관련 vs. 일반 질문)을 분류하여 처리 흐름을 결정합니다.
      * **RAG 기반 검색:** 데이터 카탈로그의 메타데이터를 활용하여 사용자 질문에 가장 관련성이 높은 정보를 검색하고 답변을 생성합니다.
      * **SQL 활용:** 데이터 카탈로그 정보를 기반으로 필요한 정보를 검색할 뿐만 아니라, 복잡한 분석을 위한 SQL 문을 생성하는 데 활용됩니다.

## 2\. 기술 구성 - 프로젝트에 포함된 주요 기술 스택

### 1\) Prompt Engineering

  * **용도:** AI Agent의 의도 분석 및 최종 답변 생성 시, LLM(거대 언어 모델)이 정확하고 일관성 있는 결과를 도출하도록 역할, 제약 조건, 출력 형식을 명시적으로 정의하는 데 활용됩니다.
  * **활용:**
      * **의도 분류 프롬프트:** 사용자의 질문을 '데이터 카탈로그 검색'과 '일반 질문'으로 명확하게 분류하도록 지시.
      * **RAG 답변 생성 프롬프트:** RAG 검색 결과를 바탕으로 사용자가 이해하기 쉬운 형태로 답변을 생성하고, SQL 생성 요청 시 해당 SQL을 정확히 도출하도록 유도.

### 2\) Azure OpenAI 활용

  * **모델:**
      * **GPT-4o-mini:** 의도 분류 및 최종 답변 생성에 사용됩니다. 빠른 속도와 효율적인 비용으로 Agent의 핵심 로직을 담당합니다.
      * **text-embedding-3-small:** 데이터 카탈로그의 메타데이터를 Vector Store(FAISS)에 저장하기 위한 벡터 임베딩 생성에 사용됩니다.
  * **역할:** 고성능 LLM 및 임베딩 모델을 활용하여 AI Agent의 지능적 판단(의도 분류) 및 답변 생성 능력을 극대화합니다.

### 3\) RAG (Retrieval-Augmented Generation)

  * **구성:**
      * **Vector Store:** **FAISS**를 사용하여 `datacatalog/fake_table.csv` 파일의 메타데이터를 벡터 형태로 저장합니다.
      * **Retrieval:** 사용자 질문의 벡터와 메타데이터 벡터 간의 유사도를 검색하여 가장 관련성이 높은 메타데이터(테이블명, 컬럼명, 설명 등)를 추출합니다.
  * **흐름:**
    1.  사용자 질문이 데이터 카탈로그 관련으로 분류됩니다.
    2.  질문 키워드를 임베딩하여 **FAISS**에서 관련 메타데이터를 검색합니다.
    3.  검색된 메타데이터를 Prompt에 추가하여 **GPT-4o-mini**에 전달합니다.
    4.  LLM은 이를 기반으로 데이터 검색 결과 또는 SQL 문 등을 생성하여 답변합니다.

### 4\) Streamlit 및 서비스 개발/패키징

  * **Agent Core:** **LangGraph**를 사용하여 Agent의 전체 Workflow를 구성합니다. '의도 분석' 노드를 통한 **조건부 라우팅**으로 효율적인 처리 흐름을 구현합니다.
  * **Backend:** **LangChain**을 활용하여 LLM 통합 및 RAG 파이프라인을 구축합니다.
  * **Frontend (UI):** **Streamlit**을 사용하여 사용자 친화적인 채팅 인터페이스를 웹으로 제공합니다. 사이드바에서 카탈로그 확인, 예시 질문 버튼 등의 부가 기능을 지원합니다.

## 3\. 주요 기능 및 동작 시나리오 - AI Agent 사용자 흐름

### 주요 기능

  * **의도 분석:** 데이터 카탈로그 질문 (RAG 검색) / 일반 질문 (일반 답변) 자동 분류
  * **RAG 기반 검색:** 메타데이터 유사도 검색을 통한 정보 추출
  * **LangGraph Workflow:** 의도에 따른 조건부 라우팅 처리
  * **Streamlit UI:** 채팅 및 카탈로그 정보 확인 기능

### 사용자 플로우(Flow) 다이어그램

```mermaid
flowchart TB
    A[사용자가 질문 입력] --> B{의도 분석};
    B -- "일반 질문" --> C[GPT-4o-mini 일반 답변 생성];
    B -- "데이터 카탈로그 질문" --> D[질문 임베딩];
    D --> E["FAISS Vector Store<br> 유사도 검색"];
    E --> F[관련 메타데이터 검색 결과 추출];
    F --> G["RAG 답변/<br>SQL 생성 프롬프트 구성"];
    G --> H[GPT-4o-mini 기반 최종 답변];
    C --> I["[Streamlit UI]<br>사용자에게 답변 제공"];
    H --> I;
```

### 프로젝트의 서비스 아키텍처 다이어그램

```mermaid
flowchart LR
    subgraph Frontend
        Streamlit[Streamlit Web UI]
    end
    
    subgraph Backend ["Agent Core Python"]
        LC[LangChain RAG Pipeline]
        LG[LangGraph Workflow - 조건부 라우팅]
    end
    
    subgraph Data & Models
        DCSV[datacatalog/fake_table.csv]
        FAISS[FAISS Vector Store]
        AOAI[Azure OpenAI]
    end

    Streamlit --> LG
    LG --> LC
    LC --> AOAI
    LC --> FAISS
    DCSV --> FAISS
    AOAI -- GPT-4o-mini, text-embedding-3-small --> LC
    
    style Streamlit fill:#aaf,stroke:#333,stroke-width:2px
    style LG fill:#faa,stroke:#333,stroke-width:2px
    style LC fill:#faa,stroke:#333,stroke-width:2px
    style AOAI fill:#afa,stroke:#333,stroke-width:2px
```

## 4\. 프로젝트 실행 방법 (참고)

  * **Next step (개발환경)에서 test 가능**

  * **개인 로컬에 직접 개발환경 구성하여 개발하셔도 됩니다**

    1.  가상환경 생성 및 활성화 (`python -m venv myvenv`)
    2.  패키지 설치 (`pip install -r requirements.txt`)
    3.  환경 변수 설정 (`.env` 파일에 Azure OpenAI 정보 설정)
    4.  CLI 버전 실행: `python app.py`
    5.  Streamlit UI 실행: `streamlit run app/main.py`

  * 실행 결과 확인 후 해당 소스코드를 아래 첨부 파일에 반영해 제출

## 5\. 프로젝트 산출물 - 최종 제출 파일

### 1\) 소스 코드

개발 환경 페이지에서 작업하신 코드들이 최종 소스 코드로 제출처리됩니다.

  * 핵심 파일: `app.py`, `app/main.py`, `datacatalog/fake_table.csv`

### 2\) 데모 영상 또는 스크린샷

*(실제 제출 시 스크린샷 또는 데모 영상 첨부)*

| 미리보기 (README.md 참고) |
| :---: |
|  |
|  |

## 6\. 추가 구현 사항 및 개선 아이디어 (선택)

  * **SQL 실행 및 결과 피드백 기능 추가:** Agent가 SQL 문을 생성하는 것에 그치지 않고, 실제로 데이터베이스에 연결하여 해당 쿼리를 실행하고 그 결과를 사용자에게 보여주는 기능을 추가하여 사용성을 극대화할 수 있습니다.
  * **데이터 카탈로그 실시간 연동 (API):** 현재 CSV 파일로 메타데이터를 관리하지만, 실제 운영 중인 데이터 카탈로그 시스템의 API와 연동하여 실시간으로 메타데이터를 가져오고 업데이트할 수 있도록 구조를 개선합니다.

## 7\. 프로젝트 피드백 및 한 줄 소감

- 과제를 수행하면서 LangGraph의 조건부 라우팅 기능을 활용하여 AI Agent의 동작 흐름을 명확하게 정의하고, 복잡한 RAG 파이프라인을 효율적으로 관리하는 방법을 익힐 수 있었습니다. 