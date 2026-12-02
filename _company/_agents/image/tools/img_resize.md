# 📐 멀티 규격 리사이즈

원본 이미지를 숏츠·인스타·X·유튜브 등 여러 플랫폼 비율로 크롭 또는 AI 확장 변환합니다.

## 연동 패키지
- **패키지**: `connect-ai-image`
- **실행 명령**: `node packages/agents/connect-ai-image/bin/cli.mjs resize`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PHOTO_PATH` | 🖼️ 원본 이미지 경로 — 리사이즈할 이미지 파일 경로 |
| `PLATFORMS` | 📐 출력 규격 — 예: shorts,instagram_feed,x |
| `OUT_DIR` | 📁 출력 폴더 — 기본: C:\Data\Project\connect-ai\out\image\resize_out |
| `EXTRA_ARGS` | ⚙️ 모드 옵션 — AI 확장: --extend / 여백 유지: --contain |
