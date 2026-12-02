# accountant — 도구 매니페스트

> 자율성 레벨: 2 (자동 실행)

## 📦 connect-ai-accountant 통합 스킬

### `acct_init` (🗂️ 세무 워크스페이스)
개인사업자·법인 세무 마감 워크스페이스(accountant.json + inbox/)를 초기화합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-accountant`

### `acct_gather` (📥 자료 수집 체크)
사업자별 홈택스·카드사·은행·메일 수집 체크리스트를 확인하고 inbox 누락 여부를 점검합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-accountant`

### `acct_import` (📄 영수증·내역 임포트)
inbox/ 폴더에 담긴 카드·은행 엑셀, 홈택스 내역, PDF, 영수증 사진을 일괄 파싱합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-accountant`

### `acct_month` (📊 월별 결산 마감)
비용표(xlsx)·확인할 것·빠진 자료·세무사 전달용 월별 결산 보고서를 생성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-accountant`

### `acct_dashboard` (📈 12개월 분석 보드)
12개월 추이·카테고리·구독 지출·부가세 현황·증빙 누락을 시각화한 대시보드를 생성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-accountant`

### `acct_missing` (🔍 빠진 자료 점검)
결제 내역과 매칭되지 않은 누락 영수증·세금계산서 목록과 발급 경로를 추출합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-accountant`

### `acct_calendar` (📅 세무 일정 캘린더)
부가세·종합소득세·법인세 신고 마감일과 캘린더(.ics) 일정을 생성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-accountant`

### `acct_savings` (💡 절세·증빙 점검)
국세청·법령 근거 기반 합법적 절세 체크리스트 및 증빙 없는 지출을 점검합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-accountant`

