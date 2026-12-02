# 🧑‍🎨 일관 캐릭터 시트

가상 캐릭터의 레퍼런스 시트를 먼저 만든 뒤 동일 외모로 여러 장면을 생성합니다.

## 연동 패키지
- **패키지**: `connect-ai-image`
- **실행 명령**: `node packages/agents/connect-ai-image/bin/cli.mjs character`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `CHAR_SPEC` | 📄 캐릭터 정의(.json) — 캐릭터 설정 JSON 파일 경로 |
| `SCENES` | 🎬 장면 목록 — 세미콜론(;)으로 구분. 예: 카페 문 열기; 라떼아트 붓기 |
| `PLATFORMS` | 📐 플랫폼 규격 — 기본: instagram_feed |
