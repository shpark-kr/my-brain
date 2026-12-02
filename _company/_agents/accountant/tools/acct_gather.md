# 📥 자료 수집 체크

사업자별 홈택스·카드사·은행·메일 수집 체크리스트를 확인하고 inbox 누락 여부를 점검합니다.

## 연동 패키지
- **패키지**: `connect-ai-accountant`
- **실행 명령**: `node packages/agents/connect-ai-accountant/bin/cli.mjs gather`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PERIOD` | 📅 대상 월 (YYYY-MM) — 예: 2026-11 (비우면 초기 질문/안내 출력) |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 기본: --ask (질문 목록 출력) |
