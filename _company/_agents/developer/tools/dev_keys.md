# 🔑 환경변수·키 점검

프로젝트의 .env 키 설정 상태(테스트/라이브 구분 및 누락 키)를 안전하게 점검합니다.

## 연동 패키지
- **패키지**: `connect-ai-developer`
- **실행 명령**: `node packages/agents/connect-ai-developer/bin/cli.mjs keys`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PROJECT_DIR` | 📁 대상 프로젝트 경로 — 비우면 현재 프로젝트 기준 점검 |
