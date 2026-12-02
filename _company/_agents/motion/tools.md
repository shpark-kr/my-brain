# motion — 도구 매니페스트

> 자율성 레벨: 2 (자동 실행)

## 📦 connect-ai-motion 통합 스킬

### `motion_doctor` (🩺 모션 환경 진단)
Remotion, FFmpeg, Chrome 등 모션그래픽 영상 렌더링 환경 준비 상태를 진단합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-motion`

### `motion_catalog` (📚 83종 씬 카탈로그)
차트·다이어그램·3D·디바이스 프레임 등 83종의 모션그래픽 씬 및 트랜지션 목록을 조회합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-motion`

### `motion_new` (🆕 모션 프로젝트)
촬영 영상 없이 대본만으로 모션그래픽 영상을 제작할 새 프로젝트 폴더를 생성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-motion`

### `motion_draft` (📝 스토리보드 초안)
대본 파일(.md/.txt/.srt)을 분석하여 씬별 스토리보드 초안을 자동 구성합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-motion`

### `motion_check` (✅ 리듬·품질 검수)
3초 리듬 규칙, 디자인 중복, 텍스트 카드 연속 배치, 대본 외 문구 여부를 자동 검수합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-motion`

### `motion_render` (🎬 모션 영상 렌더)
완성된 스토리보드를 16:9 및 9:16(숏폼) 고화질 MP4 모션그래픽 영상으로 렌더링합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-motion`

