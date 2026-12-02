# 🎬 합성 영상 렌더

원본 인물 픽셀을 100% 보존하면서 모션그래픽이 얹힌 최종 영상(final.mp4/overlay.mov)을 렌더링합니다.

## 연동 패키지
- **패키지**: `connect-ai-video-motion`
- **실행 명령**: `node packages/agents/connect-ai-video-motion/bin/cli.mjs render`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PROJECT_DIR` | 📁 프로젝트 폴더 — 렌더링할 영상 작업 폴더 |
| `EXTRA_ARGS` | ⚙️ 출력 옵션 — 투명 오버레이(.mov) 또는 9:16 숏폼 옵션 |
