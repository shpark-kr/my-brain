# ✨ 사진 스타일 변환

원본 사진의 구도를 유지하면서 페이퍼컷·수채화·3D 등 다른 화풍으로 변환합니다.

## 연동 패키지
- **패키지**: `connect-ai-image`
- **실행 명령**: `node packages/agents/connect-ai-image/bin/cli.mjs restyle`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PHOTO_PATH` | 🖼️ 원본 이미지 경로 — 변환할 사진(.jpg/.png) 경로 |
| `STYLE` | 🎨 변환 스타일 — 예: paper-cut, watercolor, editorial |
| `ENGINE` | ⚙️ 생성 엔진 |
| `OUT_DIR` | 📁 출력 폴더 — 기본: C:\Data\Project\connect-ai\out\image\restyle_out |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 기본: --no-open |
