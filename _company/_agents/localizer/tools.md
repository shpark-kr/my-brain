# localizer — 도구 매니페스트

> 자율성 레벨: 2 (자동 실행)

## 📦 connect-ai-localizer 통합 스킬

### `loc_start` (🌍 다국어 현지화 시작)
한국어 글이나 자막(.srt)을 영어·일본어·스페인어 네이티브 초안·팩트락·보이스시트로 변환합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-localizer`

### `loc_voice` (🎙️ 다국어 톤 시트)
사용자의 한국어 말투(자막·기존 글)에서 영어·일본어·스페인어 고유 보이스 시트를 추출합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-localizer`

### `loc_check` (✅ 팩트락·번역투 검수)
숫자·고유명사·인용구 보존 여부, 플랫폼 글자 수, 언어별 AI 번역투와 경어체를 전수 검수합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-localizer`

### `loc_humanize` (✨ 네이티브 문체 다듬기)
영어·일본어·스페인어 글에서 기계 번역 티를 찾아내고 수정 후 사실 보존을 검증합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-localizer`

### `loc_preview` (👀 다국어 비교 프리뷰)
한국어 원문과 각 언어별 현지화 결과물을 나란히 비교하는 HTML 및 복사용 텍스트를 생성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-localizer`

### `loc_platforms` (📐 해외 플랫폼 규격)
X·LinkedIn·Substack·Medium·note·Zenn 등 국가별 플랫폼 글자 수 및 규정을 조회합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-localizer`

