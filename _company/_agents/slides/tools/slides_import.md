# 📥 기존 PPTX 분석

기존 파워포인트(.pptx) 파일에서 텍스트·이미지·발표자 노트를 추출해 마크다운으로 변환합니다.

## 연동 패키지
- **패키지**: `connect-ai-slides-web`
- **실행 명령**: `node packages/agents/connect-ai-slides-web/bin/cli.mjs import`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PPTX_PATH` | 📑 원본 PPTX 경로 — 변환할 기존 .pptx 파일 경로 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: --out talk.md |
