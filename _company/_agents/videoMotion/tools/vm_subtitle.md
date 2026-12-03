# 💬 자막(.srt/.vtt) 제작

대본(.md/.txt)을 4060 중장년층 가독성 기준(1줄 18자·2줄 이내·자연스러운 읽기 호흡)에 맞춰 표준 SRT 및 VTT 자막 파일로 자동 생성합니다.

## 활용 파이프라인
- `writer` / `youtube` 대본 → `videoMotion` (`vm_subtitle`) SRT/VTT 생성 → `motion` / `videoMotion` 영상 삽입 또는 `localizer` 다국어 자막 확장
- **저장 위치:** `C:\Data\Project\connect-ai\결과물\05_영상_모션_사운드\YYYY-MM\YYYYMMDD_videoMotion_<주제명>_v1.srt`
