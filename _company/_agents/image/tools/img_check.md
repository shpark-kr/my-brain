# ✅ 이미지 품질 검수

생성된 이미지 폴더의 해상도·빈 화면·깨짐·유사 중복 여부를 자동 검수합니다.

## 연동 패키지
- **패키지**: `connect-ai-image`
- **실행 명령**: `node packages/agents/connect-ai-image/bin/cli.mjs check`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `TARGET_DIR` | 📁 검사할 폴더/이미지 — 이미지 출력 폴더 경로 |
| `EXTRA_ARGS` | ⚙️ 플랫폼 기준 — 예: --for youtube_thumb |
