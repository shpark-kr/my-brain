# ✨ 네이티브 문체 다듬기

영어·일본어·스페인어 글에서 기계 번역 티를 찾아내고 수정 후 사실 보존을 검증합니다.

## 연동 패키지
- **패키지**: `connect-ai-localizer`
- **실행 명령**: `node packages/agents/connect-ai-localizer/bin/cli.mjs humanize`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `TARGET_FILE` | 📄 검사할 파일 — 현지화된 초안 파일 경로 |
| `LANG` | 🌐 언어 |
| `EXTRA_ARGS` | ⚙️ 수정본 비교 (--after) — 예: --after rewrite.md |
