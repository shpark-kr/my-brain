# videoMotion — 도구 매니페스트

> 자율성 레벨: 2 (자동 실행)

## 📦 connect-ai-video-motion 통합 스킬

### `vm_doctor` (🩺 영상편집 환경 진단)
Remotion, FFmpeg, 얼굴·신체·손 감지 모델 및 자막 분석 환경을 진단합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-video-motion`

### `vm_catalog` (📚 80종 그래픽 목록)
화자 주변 빈 공간에 배치할 수 있는 80종의 모션그래픽·Lottie·바디 인식 그래픽을 조회합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-video-motion`

### `vm_analyze` (🔍 화자·자막 분석)
토킹헤드 영상 프로젝트(input/ 안에 mp4 배치)에서 발화 타임스탬프와 얼굴·몸·손 영역을 측정하여 안전 여백을 계산합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-video-motion`

### `vm_plan` (🗺️ 그래픽 배치 기획)
분석된 대사와 빈 공간 데이터를 바탕으로 어떤 그래픽을 언제 어디에 띄울지 자동 기획합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-video-motion`

### `vm_check` (✅ 겹침·안전 검수)
배치된 모션그래픽이 화자의 얼굴이나 손을 가리지 않는지 프레임 단위로 검증합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-video-motion`

### `vm_render` (🎬 합성 영상 렌더)
원본 인물 픽셀을 100% 보존하면서 모션그래픽이 얹힌 최종 영상(final.mp4/overlay.mov)을 렌더링합니다.

- `enabled`: true
- `source`: `packages/agents/connect-ai-video-motion`

