# 🎙️ 다국어 톤 시트

사용자의 한국어 말투(자막·기존 글)에서 영어·일본어·스페인어 고유 보이스 시트를 추출합니다.

## 연동 패키지
- **패키지**: `connect-ai-localizer`
- **실행 명령**: `node packages/agents/connect-ai-localizer/bin/cli.mjs voice`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `TRANSCRIPT_FILE` | 📄 한국어 대본/보이스 파일 — 내 말투가 담긴 .srt 또는 voice.md 경로 |
| `LANGUAGES` | 🌐 대상 언어 — 기본: en,ja,es |
| `OUT_DIR` | 📁 출력 폴더 — 기본: 결과물/localizer_voice |
