# 🛠️ 스택·결제 설계

판매 유형·고객 지역·예산·호스팅 조건에 맞는 결제사·DB·스토리지 조합을 추천하고 프로젝트를 설계합니다.

## 연동 패키지
- **패키지**: `connect-ai-developer`
- **실행 명령**: `node packages/agents/connect-ai-developer/bin/cli.mjs setup`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `SELL_TYPE` | 💳 판매 유형 |
| `BUYERS` | 🌏 구매자 지역 |
| `BUDGET` | 💰 인프라 예산 |
| `RUNS_ON` | ☁️ 호스팅 환경 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: my-service --pay toss,polar |
