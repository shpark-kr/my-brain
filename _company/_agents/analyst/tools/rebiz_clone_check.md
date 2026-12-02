# 🛡️ 겹침·표절 검사

생성한 내 버전 사이트가 원본 사이트의 텍스트·디자인과 과도하게 겹치지 않는지 독창성을 검사합니다.

## 연동 패키지
- **패키지**: `reversebusiness`
- **실행 명령**: `node packages/agents/reversebusiness/bin/rebiz.mjs clone-check`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `MY_SITE_DIR` | 📁 내 버전 폴더 — 검사할 내 사이트 폴더 경로 |
| `SOURCE_JSON` | 📄 원본 source.json — 해부 시 수집된 원본 source.json 경로 |
