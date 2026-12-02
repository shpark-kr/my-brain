# 📈 12개월 분석 보드

12개월 추이·카테고리·구독 지출·부가세 현황·증빙 누락을 시각화한 대시보드를 생성합니다.

## 연동 패키지
- **패키지**: `connect-ai-accountant`
- **실행 명령**: `node packages/agents/connect-ai-accountant/bin/cli.mjs dashboard`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `WORKSPACE_DIR` | 📁 세무 워크스페이스 — accountant.json이 위치한 폴더 |
| `PERIOD` | 📅 기준 월 (YYYY-MM) — 예: 2026-11 (비우면 최신 월) |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 기본: --open |
