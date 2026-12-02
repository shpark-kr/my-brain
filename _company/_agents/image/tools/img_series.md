# 🖼️ 브랜드 시리즈

하나의 스타일 시트로 톤앤매너가 통일된 여러 장의 브랜드 이미지 시리즈를 제작합니다.

## 연동 패키지
- **패키지**: `connect-ai-image`
- **실행 명령**: `node packages/agents/connect-ai-image/bin/cli.mjs series`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `ITEMS_FILE` | 📄 항목 리스트 파일 — 한 줄당 1개 장면이 적힌 .txt 파일 경로 |
| `STYLE` | 🖌️ 스타일 이름 — 예: gold-hour-cafe, connect-ai-lab |
| `PLATFORMS` | 📐 대상 규격 — 예: instagram_feed,threads |
| `ENGINE` | ⚙️ 생성 엔진 |
| `OUT_DIR` | 📁 출력 폴더 — 기본: C:\Data\Project\connect-ai\out\image\series_out |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: --anchor --no-open |
