# 🔒 결과물 폴더 고정 및 생성 규칙 (SSOT v1.0)

> **규칙 잠금 상태:** `LOCKED` — 사용자의 명시적 규칙 변경 지시가 있기 전까지 모든 21명 에이전트는 아래 규칙을 예외 없이 준수합니다. (위반 경로 요청 시 시스템이 자동 강제 정렬합니다.)

## 1. 고정 결과물 루트 (변경 불가)
- **고정 경로:** `C:\Data\Project\connect-ai\결과물`
- **금지:** 프로젝트 루트(`research_output/`, `writer_output/`, `ActionItems/`, `Trend_Report/`, `mockups/` 등) 및 외부 워크스페이스에 임의 산출물 폴더 생성 금지.

## 2. 폴더 생성 규칙 (8개 고정 카테고리)
`결과물\` 최상위에는 아래 **8개 번호 폴더 외 임의 폴더 생성 금지**:
1. `01_전략_리서치\` — `ceo`, `secretary`, `researcher`, `analyst`
2. `02_재무_매출_세무\` — `business`, `accountant`
3. `03_콘텐츠_글쓰기_번역\` — `writer`, `localizer`, `marketer`, `instagram`
4. `04_디자인_이미지_상품\` — `designer`, `image`, `productPhoto`
5. `05_영상_모션_사운드\` — `youtube`, `motion`, `videoMotion`, `editor`
6. `06_발표_슬라이드\` — `slides`
7. `07_개발_웹_3D_XR\` — `developer`, `three`, `xr`
8. `99_아카이브\` — 완료·구버전 보관

- **월별 하위 폴더(필수):** 모든 신규 산출물은 `결과물\<카테고리>\YYYY-MM\` 내부에 생성.
- **복합 프로젝트 폴더(2개 이상 파일 세트):** `결과물\<카테고리>\YYYY-MM\YYYYMMDD_<에이전트ID>_<주제슬러그>\` (최대 3단계, 초과 중첩 금지).

## 3. 파일 생성 규칙
- **표준 파일명:** `YYYYMMDD_<에이전트ID>_<주제명>_v<버전>.<확장자>`
  - 예: `20261203_researcher_4060관절트렌드_v1.md`
  - 예: `20261203_writer_웰에이징블로그초안_v1.md`
- **문자·버전 규칙:** 공백은 `_` 사용, 특수문자 금지, `final_final`/`진짜최종`/`temp` 금지. 수정 시 `_v1` → `_v2` 순차 증가.
- **규칙 변경 절차:** 오직 사용자가 규칙 변경을 지시하여 `_shared/output_rules.json`과 `output_rules.md`를 갱신할 때만 변경됩니다.
