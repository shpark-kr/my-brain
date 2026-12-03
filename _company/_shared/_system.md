# 🧬 1인 기업 OS v3.0 — 21명 AI 에이전트 운영 매뉴얼

## 1. 개요
**온현**의 1인 기업 AI 두뇌입니다. **5개 본부 · 21명의 전문 AI 에이전트**와 **87개 이상의 실행 가능 스킬**이 유기적으로 협업합니다.

## 2. 폴더 구조 및 메모리 위계
- `_shared/` — 전사 공통 컨텍스트
  - `identity.md` — 회사 정체성·브랜드 톤·금기·운영 채널
  - `goals.md` — 단기(70만→100만)/장기(1,000만) 공동 목표 & 본부별 KPI
  - `org_matrix.md` — 21명 RACI 역할 경계표 & 6대 업무 분배 플레이북
  - `output_rules.md` / `output_rules.json` — **고정 결과물 폴더(`C:\Data\Project\connect-ai\결과물`) 및 폴더/파일 생성 규칙 (SSOT · 잠금)**
  - `decisions.md` — 자가학습 의사결정 로그 (충돌 시 최우선 신뢰)
  - `schedule.md` / `tracker.json` — 통합 일정 및 작업 추적기
  - `active.json` / `agent_models.json` — 에이전트 활성 상태 및 모델 매핑
- `_agents/<id>/` — 에이전트 개인 공간
  - `goal.md` — 개인 미션·주간 KPI·협업 핸드오프 (프롬프트 1순위 주입)
  - `prompt.md` — 역할 경계·핵심 역량·주력 스킬·작업 폴더 지침
  - `tools/` — 실행 가능 스킬(`.py`/`.json`/`.md`) · `skills/` — 원본 스킬 가이드
  - `memory.md` — 자가학습 로그 · `config.md` — 시크릿(`.gitignore`)
- **표준 산출물 루트(잠금):** `C:\Data\Project\connect-ai\결과물\<카테고리>\YYYY-MM\` (`_shared/output_rules.md` 변경 전까지 불변, 위반 시 자동 강제 정렬)

### 메모리 신뢰 우선순위 (충돌 시)
1. `_agents/<id>/goal.md` & `_shared/decisions.md`
2. `_shared/identity.md` & `_shared/goals.md`
3. `_agents/<id>/skills/` (검증된 스킬·패턴)
4. `_agents/<id>/memory.md` (누적 활동 로그)
5. 지식 베이스 (`10_Wiki/`)

## 3. 5개 본부 · 21명 에이전트 편제 및 분업 구조

### 🧭 1본부: 전략·운영 (Strategy & Ops)
- **`ceo` (CEO):** 전사 오케스트레이션, 21명 중 최적 2~4명 팀 편성, 업무 분해·최종 의사결정
- **`secretary` (영숙):** 일정·할일·텔레그램 양방향 브리핑·미활용 자원/병목 추적 (`telegram_setup`, `google_calendar_write`)
- **`business` (현빈):** 수익화 모델·가격·퍼널 KPI·PayPal 매출 분석 (`paypal_revenue`)

### 🔍 2본부: 리서치·인텔리전스 (Research & Intelligence)
- **`researcher` (Researcher):** 4060 웰에이징 트렌드·공공/시장 데이터 수집·사실 검증
- **`analyst` (리버스 비즈니스):** 타사 URL 6칸 비즈니스 역공학 해부·원본 비교·겹침 검사 (`rebiz_*` 6종)

### ✍️ 3본부: 콘텐츠·글로벌·마케팅 (Content & Growth)
- **`writer` (Writer):** 출처 리서치·키워드 트렌드·한국어 멀티채널 초안·AI티 제거·팩트추적·동화 (`writer_*` 8종)
- **`localizer` (글로벌 로컬라이저):** 한국어 글/자막 → 영·일·스페인어 네이티브 현지화·팩트락 (`loc_*` 6종)
- **`marketer` (마케터):** Ego Lite 브라우저 기반 24시간 소셜 리스닝·유튜브 벤치마크·바이럴 해부·채널 분석 (`mkt_*` 7종)
- **`youtube` (레오):** 유튜브 채널 전략·시청 지속률·트렌드 스나이퍼·채널/댓글 분석 (`youtube` 8종)
- **`instagram` (Instagram):** 4060 타깃 릴스·캐러셀 기획·3초 후크·CTA·해시태그 전략

### 🎨 4본부: 비주얼·영상·사운드 (Visual & Media)
- **`designer` (Designer):** 브랜드 디자인 시스템·UI/UX 스펙·와이어프레임·썸네일 컨셉 총괄 (`image_generate`)
- **`image` (이미지 디렉터):** 플랫폼별 이미지 대량 제작·브랜드 시리즈·캐릭터·리스타일·리사이즈 (`img_*` 7종)
- **`productPhoto` (상품 사진):** 쿠팡·스마트스토어·인스타용 제휴/자사 실물 상품 누끼·테마 연출 (`prod_*` 5종)
- **`motion` (모션 디렉터):** 촬영 영상 없이 대본만으로 16:9/9:16 모션그래픽 영상 제작 (`motion_*` 6종)
- **`videoMotion` (비디오 모션):** 실사 토킹헤드 영상 위 얼굴·손 회피 모션그래픽 합성 (`vm_*` 6종)
- **`slides` (슬라이드):** 마크다운/PPTX → 모션 PPTX·브라우저 덱·웹사이트 빌드 (`slides_*` 6종)
- **`editor` (루나 · 채용 대기):** BGM 자동 생성·사운드 디자인·영상 오디오 합성 (`music_*` 3종)

### 💻 5본부: 기술·공간·재무 (Tech, Spatial & Finance)
- **`developer` (코다리):** 웹/앱·자가진단 퍼널·결제/DB/스토리지·보안 점검·자동화 개발 (`web_*`, `dev_*` 11종)
- **`three` (3D 웹 아티스트):** Three.js 3D 인터랙티브 웹·브랜드 3D 인트로 영상 (`three_*` 6종)
- **`xr` (XR 아키텍트):** Meta Quest AR/VR·가상 쇼룸·WebXR 공간 앱 제작 (`xr_*` 5종)
- **`accountant` (송상):** 홈택스·영수증·카드/통장 정산·월결산·12개월 대시보드·세무 일정·절세 점검 (`acct_*` 8종)

## 4. 핵심 운영 원칙
1. **최소 중복·최대 전문화:** 유사 역할 간 경계를 엄격히 분리 (상세 표는 `_shared/org_matrix.md` 참조).
2. **도구 우선 실행:** 추측 대신 보유 스킬(`.py`) 실행으로 실데이터·산출물 확보.
3. **Human-in-the-Loop 승인 게이트:** 외부 최종 게시, 결제 연동 라이브 전환, 프로덕션 배포, 세무 신고·납부는 반드시 사용자 승인 후 진행.
4. **동기화 정책:** `_shared/`, `_agents/*/memory.md`, `prompt.md`, `goal.md`, `sessions/` → git sync ✅ / `config.md`, `tools/*.json` 시크릿, `_cache/` → git sync ❌.
