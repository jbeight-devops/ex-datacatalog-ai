# 배터리 모니터링 대시보드 (Battery Monitoring Dashboard)

경운기 배터리 고장 예측 모니터링 시스템

## 기술 스택

- **Vue.js 3** - Composition API 사용
- **Vite** - 빠른 개발 서버 및 빌드 도구
- **Tailwind CSS** - 유틸리티 기반 CSS 프레임워크
- **Lucide Vue Next** - 아이콘 라이브러리

## 주요 기능

- 실시간 배터리 상태 모니터링
- 위험/주의/정상 상태별 필터링
- 경운기별 상세 정보 표시
- 고객 알림 상태 관리
- 방전 예상 시간 표시

## 설치 및 실행

### 1. 의존성 설치

```bash
npm install
```

### 2. 개발 서버 실행

```bash
npm run dev
```

브라우저에서 자동으로 `http://localhost:3000`이 열립니다.

### 3. 프로덕션 빌드

```bash
npm run build
```

빌드된 파일은 `dist` 폴더에 생성됩니다.

### 4. 프로덕션 미리보기

```bash
npm run preview
```

## 프로젝트 구조

```
battery-ui/
├── index.html                  # 메인 HTML 파일
├── main.js                     # Vue 앱 진입점
├── App.vue                     # 루트 컴포넌트
├── AdminBatteryDashboard.vue   # 메인 대시보드 컴포넌트
├── StatusBadge.vue             # 상태 배지 컴포넌트
├── style.css                   # Tailwind CSS 설정
├── vite.config.js              # Vite 설정
├── tailwind.config.js          # Tailwind 설정
├── postcss.config.js           # PostCSS 설정
└── package.json                # 프로젝트 설정
```

## 컴포넌트 설명

### AdminBatteryDashboard.vue
메인 대시보드 컴포넌트로 다음 기능을 제공합니다:
- 전체 차량 통계 (위험/주의/정상)
- 필터링 기능
- 차량 목록 테이블

### StatusBadge.vue
배터리 상태를 시각적으로 표시하는 배지 컴포넌트

## 라이센스

MIT
