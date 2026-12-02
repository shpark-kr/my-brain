# 🔍 빠진 자료 점검

결제 내역과 매칭되지 않은 누락 영수증·세금계산서 목록과 발급 경로를 추출합니다.

## 연동 패키지
- **패키지**: `connect-ai-accountant`
- **실행 명령**: `node packages/agents/connect-ai-accountant/bin/cli.mjs missing`

## 설정 항목
| 필드 | 설명 |
|---|---|
| `WORKSPACE_DIR` | 📁 세무 워크스페이스 — accountant.json이 위치한 폴더 |
| `PERIOD` | 📅 대상 월 (YYYY-MM) — 예: 2026-11 |
