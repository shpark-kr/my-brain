# 💡 절세·증빙 점검

국세청·법령 근거 기반 합법적 절세 체크리스트 및 증빙 없는 지출을 점검합니다.

## 연동 패키지
- **패키지**: `connect-ai-accountant`
- **실행 명령**: `node packages/agents/connect-ai-accountant/bin/cli.mjs checklist`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `WORKSPACE_DIR` | 📁 세무 워크스페이스 — accountant.json이 위치한 폴더 |
| `PERIOD` | 📅 대상 월 (선택) — 비우면 전체 기본 절세 체크리스트 출력 |
