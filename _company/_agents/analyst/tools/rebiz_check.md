# ✅ 해부 리포트 검수

생성된 6칸 사업 해부 리포트(report.json)의 근거·구조 무결성을 검증합니다.

## 연동 패키지
- **패키지**: `reversebusiness`
- **실행 명령**: `node packages/agents/reversebusiness/bin/rebiz.mjs check`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `REPORT_JSON` | 📄 report.json 경로 — 해부 결과 report.json 경로 |
| `EXTRA_ARGS` | ⚙️ 옵션 — 해부만 검수: --dissect-only |
