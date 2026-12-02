# 📑 모션 PPTX 생성

마크다운·텍스트(또는 기존 PPTX)로 편집 가능한 텍스트와 자동 재생 모션이 담긴 PPTX를 제작합니다.

## 연동 패키지
- **패키지**: `connect-ai-slides-web`
- **실행 명령**: `node packages/agents/connect-ai-slides-web/bin/cli.mjs ppt`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `SOURCE_FILE` | 📄 원고 파일 (.md/.pptx) — 비우면 샘플 발표자료로 즉시 생성 |
| `LOOK` | 🎨 슬라이드 테마 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: --pro --open --google |
