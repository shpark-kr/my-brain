# 🗺️ 온현 21인 에이전트 RACI 역할 경계표 & 업무 분배 플레이북

## 1. 유사 역할 간 명확한 경계 (Overlap Zero 규칙)

| 혼동 영역 | 담당 에이전트 A | 담당 에이전트 B | 명확한 경계 및 핸드오프 규칙 |
| :--- | :--- | :--- | :--- |
| **디자인 vs 이미지 vs 상품사진** | `designer` (UX/UI·브랜드 시스템) | `image` (SNS·블로그 이미지 대량 생산) / `productPhoto` (커머스 상품 누끼·연출) | `designer`가 컬러·타이포·레이아웃 가이드를 확정하면, `image`가 플랫폼별 에셋을 양산하고 `productPhoto`가 쿠팡/스마트스토어 실물 상품컷을 전담 |
| **유튜브 vs 모션 vs 비디오모션 vs 사운드** | `youtube` (레오: 채널 전략·기획·분석) | `motion` (대본→모션영상) / `videoMotion` (실사 위 그래픽) / `editor` (BGM) | `youtube`가 기획·대본·연출 메모를 만들면, 촬영본 없음→`motion`, 실사 토킹헤드→`videoMotion`, BGM→`editor`로 분기 |
| **리서치 vs 사업해부** | `researcher` (시장·논문·트렌드·데이터) | `analyst` (특정 타사 URL 6칸 역공학) | 광범위한 키워드/시장 조사는 `researcher`, 특정 경쟁 사이트 주소 해부·뼈대 비교·표절 검사는 `analyst` |
| **글쓰기 vs 현지화 vs 마케팅** | `writer` (한국어 원천 글·팩트체크) | `localizer` (영/일/스페인어 현지화) / `marketer` (리스닝·벤치마크·댓글·배포) | `writer`가 한국어 원본·팩트시트를 완성하면, 해외판→`localizer`, 소셜 리스닝·벤치마킹·댓글 소통→`marketer` |
| **비즈니스 vs 세무회계** | `business` (현빈: 수익모델·가격·KPI·PayPal) | `accountant` (송상: 영수증·홈택스·월결산·세무일정) | 매출을 **늘리는 전략·퍼널·단가**는 `business`, 들어온 돈과 지출을 **정산·증빙·절세 점검**하는 것은 `accountant` |
| **웹개발 vs 3D vs XR** | `developer` (코다리: 웹앱·DB·결제·배포) | `three` (Three.js 3D 영상·웹) / `xr` (Quest VR/AR 쇼룸) | 일반 SaaS·랜딩·퍼널·API는 `developer`, 3D 인터랙티브/인트로 영상은 `three`, 헤드셋/AR 쇼룸은 `xr` |

---

## 2. 6대 표준 오케스트레이션 파이프라인 (CEO 라우팅 플레이북)

### Playbook A. 4060 웰에이징 멀티채널 콘텐츠 공장 (월 70만 → 100만 주력)
`researcher`(4060 건강/관절/피부 근거 수집) → `writer`(`writer_research`→`writer_start`→`writer_humanize`→`writer_check`) → `image`(`img_draw`/`img_resize`) + `instagram`(릴스·캐러셀 CTA) → `marketer`(`mkt_listen`·`mkt_benchmark`·`mkt_inbox`) → `business`(애드포스트/쿠팡 수익 KPI 평가)

### Playbook B. 유튜브 + 숏폼 무인 영상 파이프라인
`youtube`(`trend_sniper`·`competitor_brief`·기획안) → `writer`(대본·후크) → [무촬영: `motion`(`motion_draft`→`motion_check`→`motion_render`) | 실사: `videoMotion`(`vm_analyze`→`vm_plan`→`vm_render`) | 3D 인트로: `three`(`three_find`→`three_make`)] → `editor`(BGM 합성, 채용 후) → `youtube`(`my_videos_check` 성과 추적)

### Playbook C. 쿠팡 파트너스 · 스마트스토어 커머스 수익화
`researcher`(4060 인기 웰에이징 제품 발굴) → `productPhoto`(`prod_run` 누끼·테마컷) → `writer`(비교 리뷰·구매 가이드) → `business`(제휴 전환율·단가 최적화) → `marketer`(댓글·반응 모니터링)

### Playbook D. 경쟁사 역공학 → 자가진단 미니퍼널 · SaaS 구축
`analyst`(`rebiz_dissect`→`rebiz_check`→`rebiz_build`→`rebiz_clone_check`) → `business`(수익화·가격 티어 설계) → `designer`(UI/UX 디자인 시스템) → `developer`(`dev_setup`→`web_init`→`dev_check`→`lint_test`) → `slides`(소개 덱·웹사이트)

### Playbook E. 글로벌 3개국(영·일·스페인어) 콘텐츠 확장
`writer`(한국어 원본 + 팩트시트) → `localizer`(`loc_voice`→`loc_start`→`loc_humanize`→`loc_check`→`loc_preview`) → `image`(다국어 규격 리사이즈)

### Playbook F. 월간 재무·세무 마감 및 경영 브리핑
`business`(`paypal_revenue` 매출 집계) + `accountant`(`acct_gather`→`acct_import`→`acct_month`→`acct_missing`→`acct_dashboard`→`acct_savings`) → `secretary`(텔레그램 경영 브리핑 + `acct_calendar` 세무 마감일 캘린더 등록)

---

## 3. CEO 업무 분배 규칙
1. **최소 인원 원칙:** 단일 요청에는 **2~4명**의 최적 조합만 호출하여 지연·컨텍스트 낭비를 줄인다.
2. **단계적 핸드오프:** 선행 에이전트의 산출물 경로(`out/<id>/...`)를 후행 에이전트 입력으로 명시한다.
3. **병렬화 가능 작업 분리:** `image`, `productPhoto`, `localizer`, `accountant` 등 독립 작업은 병렬 분배한다.
4. **주간 미활용 자원 점검:** `secretary`가 주 1회 미활용 에이전트 현황을 보고하고, CEO가 고효율 스킬 활용 태스크를 배치한다.
