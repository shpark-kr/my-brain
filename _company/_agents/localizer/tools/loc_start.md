# 🌍 다국어 현지화 시작

한국어 글이나 자막(.srt)을 영어·일본어·스페인어 네이티브 초안·팩트락·보이스시트로 변환합니다.

## 연동 패키지
- **패키지**: `connect-ai-localizer`
- **실행 명령**: `node packages/agents/connect-ai-localizer/bin/cli.mjs start`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `SOURCE_FILE` | 📄 원본 한국어 파일 — .md, .srt 또는 메모 파일 경로 |
| `LANGUAGES` | 🌐 대상 언어 — 예: en,ja,es |
| `JA_LEVEL` | 🇯🇵 일본어 경어체 |
| `ES_LEVEL` | 🇪🇸 스페인어 호칭 |
| `OUT_DIR` | 📁 출력 폴더 — 기본: 결과물/localizer_out |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: --for "en:linkedin,x;ja:note,x" |
