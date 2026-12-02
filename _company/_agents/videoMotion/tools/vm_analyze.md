# 🔍 화자·자막 분석

토킹헤드 영상 프로젝트(input/ 안에 mp4 배치)에서 발화 타임스탬프와 얼굴·몸·손 영역을 측정하여 안전 여백을 계산합니다.

## 연동 패키지
- **패키지**: `connect-ai-video-motion`
- **실행 명령**: `node packages/agents/connect-ai-video-motion/bin/cli.mjs analyze`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PROJECT_DIR` | 📁 영상 프로젝트 폴더 — input/ 안에 분석할 .mp4가 들어있는 폴더 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 선택 사항 |
