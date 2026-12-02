# 📄 영수증·내역 임포트

inbox/ 폴더에 담긴 카드·은행 엑셀, 홈택스 내역, PDF, 영수증 사진을 일괄 파싱합니다.

## 연동 패키지
- **패키지**: `connect-ai-accountant`
- **실행 명령**: `node packages/agents/connect-ai-accountant/bin/cli.mjs import`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `WORKSPACE_DIR` | 📁 세무 워크스페이스 — inbox/ 폴더가 들어있는 세무 작업 폴더 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 선택 사항 |
