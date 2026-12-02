# ✍️ 멀티플랫폼 초안

영상·자막(.srt)·메모 파일 하나로 스레드·네이버블로그·X·링크드인·인스타 초안과 브리프를 생성합니다.

## 연동 패키지
- **패키지**: `connect-ai-writer`
- **실행 명령**: `node packages/agents/connect-ai-writer/bin/cli.mjs start`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `SOURCE_PATH` | 📄 원본 소스 (파일/URL) — 자막(.srt), 마크다운(.md), 텍스트(.txt) 또는 유튜브 URL |
| `PLATFORMS` | 📱 대상 플랫폼 — threads,naver,x,linkedin,instagram,tistory,brunch 또는 all |
| `TITLE` | 📝 글 제목 (선택) — 비우면 소스에서 자동 추출 |
| `OUT_DIR` | 📁 출력 폴더 — 기본: writer_output |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 예: --voice voice.md |
