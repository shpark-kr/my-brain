# 📡 Quest HTTPS 서버

Meta Quest 헤드셋이 Wi-Fi로 즉시 접속할 수 있는 로컬 HTTPS 서버를 실행합니다.

## 연동 패키지
- **패키지**: `connect-ai-xr`
- **실행 명령**: `node packages/agents/connect-ai-xr/bin/cli.mjs serve`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PROJECT_DIR` | 📁 XR 앱 폴더 — 실행할 WebXR 프로젝트 경로 |
| `PORT` | 🔌 HTTP 포트 — 기본: 8080 (HTTPS는 8443 자동 오픈) |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: --local 또는 --no-https |
