# ✍️ Writer — 도구 매니페스트

_Writer 에이전트가 어떤 도구를 어디까지 자율적으로 쓸 수 있는지 정의합니다._
_매번 시스템 프롬프트로 주입되며, 텔레그램에서 `/tools`로 현재 상태 확인 가능._

---

## 자율도 레벨

AUTONOMY_LEVEL: 2

| 값 | 의미 |
|---|---|
| 0 | Off — 도구 전체 비활성 (이 에이전트는 채팅만) |
| 1 | Read-only — 읽기·분석·보고만, 외부에 쓰기 X |
| 2 | Draft — 초안 작성 후 사용자 승인 게이트 통과해야 실행 ⭐ 권장 기본값 |
| 3 | Auto — 화이트리스트 안에서 사용자 승인 없이 실행 |

> 위 `AUTONOMY_LEVEL` 줄의 숫자(0~3)를 직접 바꾸면 다음 호출부터 적용됩니다.

---

## 사용 가능한 도구

_⚠️ 이 에이전트의 도구는 모두 로드맵 단계입니다. 현재 LLM 추론만 가능하고, 외부 API 호출이나 파일 생성은 아직 동작하지 않습니다._

## 로드맵 (예정)

### `tone_learner` _(예정)_
사용자 과거 글 학습 → 톤 복제

- 아직 구현되지 않은 도구입니다. 로드맵에 있으며 향후 버전에서 추가 예정.

### `multi_platform_adapt` _(예정)_
하나의 스크립트 → YouTube/IG/블로그 자동 변환

- 아직 구현되지 않은 도구입니다. 로드맵에 있으며 향후 버전에서 추가 예정.

### `hook_library` _(예정)_
후크·CTA 라이브러리 운영

- 아직 구현되지 않은 도구입니다. 로드맵에 있으며 향후 버전에서 추가 예정.


---

## 안전 규칙 (모든 레벨 공통, 절대 우회 X)

- **삭제·배포·발송**(rm, deploy --prod, send, publish) 류는 자율도와 무관하게 **항상 승인 게이트**.
- 외부 API 호출 전 `config.md`의 토큰 존재 여부 확인.
- 모든 외부 행동은 `_agents/writer/activity.log`에 한 줄 기록 (감사용).
- 승인 대기 액션은 `approvals/pending/` 에 저장 → 텔레그램 `/approvals` 로 조회.

---

_레벨을 어떻게 골라야 할지 모르겠다면 `2 (Draft)`가 안전한 시작점입니다._

---

## 📦 connect-ai-writer 통합 스킬

### `writer_research` (🔎 출처·팩트 리서치)
주제에 대한 최신 출처와 날짜가 담긴 팩트시트(Fact Sheet)를 자동 리서치합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-writer`

### `writer_trends` (📈 키워드 트렌드)
구글 트렌드·검색 자동완성·위키백과 조회수 기반으로 지금 사람들이 찾는 키워드를 분석합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-writer`

### `writer_start` (✍️ 멀티플랫폼 초안)
영상·자막(.srt)·메모 파일 하나로 스레드·네이버블로그·X·링크드인·인스타 초안과 브리프를 생성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-writer`

### `writer_build` (🖼️ 글·이미지 빌드)
작성된 post.md를 카드 이미지·품질 검수·preview.html·복사용 텍스트(post.txt)로 빌드합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-writer`

### `writer_plan` (🎯 제목·후크 기획)
독자 클릭을 끌어내는 제목과 첫 문장(후크) 후보를 기획하고 점수를 매깁니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-writer`

### `writer_humanize` (✨ 번역투·AI티 제거)
한국어 번역투 및 AI 작성 티가 나는 표현을 탐지하고 사실 보존 여부를 검증합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-writer`

### `writer_check` (✅ 팩트·수치 추적)
글 속 모든 숫자·인용문·증감 표현이 원본 소스와 정확히 일치하는지 역추적 검수합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-writer`

### `writer_story` (📖 동화·그림책 제작)
연령과 주제에 맞춰 코드 일러스트가 포함된 인쇄용 동화책(HTML/PDF)을 제작합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-writer`

