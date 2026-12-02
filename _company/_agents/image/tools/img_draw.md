# 🎨 플랫폼 맞춤 그림

한 문장으로 네이버블로그·스레드·인스타·유튜브 썸네일 등 모든 플랫폼 규격 이미지를 생성합니다.

## 연동 패키지
- **패키지**: `connect-ai-image`
- **실행 명령**: `node packages/agents/connect-ai-image/bin/cli.mjs draw`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `PROMPT` | 🎨 그릴 내용 — 예: 따뜻한 아침 햇살이 비치는 미니멀 카페 테이블 |
| `PLATFORMS` | 📐 플랫폼 규격 — naver_blog,threads,instagram_feed,x,linkedin,youtube_thumb,shorts |
| `STYLE` | 🖌️ 스타일 프리셋 — 기본: connect-ai-lab |
| `ENGINE` | ⚙️ 생성 엔진 |
| `OUT_DIR` | 📁 출력 폴더 — 기본: C:\Data\Project\connect-ai\out\image\draw_out |
| `COUNT` | 🔢 생성 장수 — 기본: 1 |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — 기본: --no-open |
