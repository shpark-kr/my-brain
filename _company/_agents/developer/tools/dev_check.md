# 🛡️ 배포 전 보안 점검

라이브 키 노출, .env Git 포함, 열린 DB 보안 규칙, RLS 미적용, 프론트 시크릿 유출을 자동 검사합니다.

## 연동 패키지
- **패키지**: `connect-ai-developer`
- **실행 명령**: `node packages/agents/connect-ai-developer/bin/cli.mjs check`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PROJECT_DIR` | 📁 대상 프로젝트 경로 — 비우면 현재 Connect AI 프로젝트 기준 점검 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 선택 사항 |
