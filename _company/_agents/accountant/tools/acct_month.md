# 📊 월별 결산 마감

비용표(xlsx)·확인할 것·빠진 자료·세무사 전달용 월별 결산 보고서를 생성합니다.

## 연동 패키지
- **패키지**: `connect-ai-accountant`
- **실행 명령**: `node packages/agents/connect-ai-accountant/bin/cli.mjs month`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `WORKSPACE_DIR` | 📁 세무 워크스페이스 — accountant.json이 위치한 폴더 |
| `PERIOD` | 📅 마감 월 (YYYY-MM) — 예: 2026-11 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: --open |
