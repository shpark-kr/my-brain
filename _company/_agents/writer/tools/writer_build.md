# 🖼️ 글·이미지 빌드

작성된 post.md를 카드 이미지·품질 검수·preview.html·복사용 텍스트(post.txt)로 빌드합니다.

## 연동 패키지
- **패키지**: `connect-ai-writer`
- **실행 명령**: `node packages/agents/connect-ai-writer/bin/cli.mjs build`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `RUN_DIR` | 📁 실행 폴더 (선택) — 비우면 가장 최근 작성 폴더 자동 선택 |
| `THEME` | 🎨 테마 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: --no-pictures |
