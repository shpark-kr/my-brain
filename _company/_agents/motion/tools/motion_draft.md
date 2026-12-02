# 📝 스토리보드 초안

대본 파일(.md/.txt/.srt)을 분석하여 씬별 스토리보드 초안을 자동 구성합니다.

## 연동 패키지
- **패키지**: `connect-ai-motion`
- **실행 명령**: `node packages/agents/connect-ai-motion/bin/cli.mjs draft`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PROJECT_DIR` | 📁 모션 프로젝트 폴더 — new로 생성한 폴더 경로 |
| `SCRIPT_FILE` | 📄 대본 파일 — .md, .txt 또는 .srt 대본 경로 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 선택 사항 |
