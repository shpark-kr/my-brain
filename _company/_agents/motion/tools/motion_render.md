# 🎬 모션 영상 렌더

완성된 스토리보드를 16:9 및 9:16(숏폼) 고화질 MP4 모션그래픽 영상으로 렌더링합니다.

## 연동 패키지
- **패키지**: `connect-ai-motion`
- **실행 명령**: `node packages/agents/connect-ai-motion/bin/cli.mjs render`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PROJECT_DIR` | 📁 프로젝트 폴더 — 렌더링할 모션 프로젝트 경로 |
| `EXTRA_ARGS` | 📐 비율 옵션 — 9:16 동시 출력: --short / 1:1 추가: --square |
