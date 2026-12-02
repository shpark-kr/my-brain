# productPhoto — 도구 매니페스트

> 자율성 레벨: 2 (자동 실행)

## 📦 connect-ai-product-photo 통합 스킬

### `prod_doctor` (🩺 상품사진 환경 진단)
누끼 처리, ComfyUI 및 Gemini 상품 이미지 생성 엔진 준비 상태를 진단합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-product-photo`

### `prod_init` (🗂️ 상품 폴더 초기화)
원본 폰 사진을 넣을 input/ 폴더와 platforms.json·themes.json 설정을 생성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-product-photo`

### `prod_run` (📸 플랫폼 상품사진 제작)
폰 사진의 실제 라벨 픽셀을 보존하면서 쿠팡·스마트스토어·인스타·유튜브용 상품 사진을 일괄 생성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-product-photo`

### `prod_platforms` (📐 쇼핑몰 규격 목록)
쿠팡·네이버 스마트스토어·인스타그램·유튜브·틱톡 상품 이미지 규격 프리셋을 조회합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-product-photo`

### `prod_themes` (🎨 배경 테마 목록)
상품 연출에 사용할 수 있는 스톤·실크·우드 등 배경 테마 목록을 조회합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-product-photo`

