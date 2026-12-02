# 📸 플랫폼 상품사진 제작

폰 사진의 실제 라벨 픽셀을 보존하면서 쿠팡·스마트스토어·인스타·유튜브용 상품 사진을 일괄 생성합니다.

## 연동 패키지
- **패키지**: `connect-ai-product-photo`
- **실행 명령**: `node packages/agents/connect-ai-product-photo/bin/cli.mjs run`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `WORK_DIR` | 📁 상품 작업 폴더 — input/ 안에 폰 사진이 들어있는 폴더 |
| `PLATFORMS` | 🛍️ 대상 플랫폼 — coupang,smartstore,instagram,youtube,tiktok 또는 all |
| `ENGINE` | ⚙️ 생성 엔진 |
| `THEMES` | 🎨 배경 테마 — 예: stone,silk 또는 all |
| `EXTRA_ARGS` | ⚙️ 추가 옵션 — Gemini 사용 시 --paid-ok 추가 |
