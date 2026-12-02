# ✨ 번역투·AI티 제거

한국어 번역투 및 AI 작성 티가 나는 표현을 탐지하고 사실 보존 여부를 검증합니다.

## 연동 패키지
- **패키지**: `connect-ai-writer`
- **실행 명령**: `node packages/agents/connect-ai-writer/bin/cli.mjs humanize`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `TARGET_FILE` | 📄 검사할 글 파일 — 검사할 .md 또는 .txt 파일 경로 |
| `EXTRA_ARGS` | ⚙️ 수정본 비교 (--after) — 예: --after rewritten.md |
