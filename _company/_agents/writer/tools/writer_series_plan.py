#!/usr/bin/env python3
r"""📚 시리즈 자동 기획·연재맵 생성기 — writer_series_plan.py

단발성 글 대신 기획 단계부터 1개 핵심 주제 → 5편 연관 시리즈 클러스터(제목·검색 키워드·
통념 반전 훅·이전/다음 편 내부링크·플랫폼별 파생안)를 자동 설계해 _shared/series_registry.json에
등록하고 마크다운 시리즈 기획서를 고정 결과물 폴더에 저장합니다.
"""
import datetime
import json
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "writer_series_plan.json")
OUT_ROOT = r"C:\Data\Project\connect-ai\결과물\03_콘텐츠_글쓰기_번역"
BRAIN_SHARED_DIRS = [
    r"C:\Data\Project\connect-ai\.secondbrain\_company\_shared",
    os.path.join(os.path.expanduser("~"), ".connect-ai-brain", "_company", "_shared"),
]


def build_default_series(pillar_topic):
    now = datetime.datetime.now()
    if re.search(r"대사|근육|다이어트|피로|건강", pillar_topic):
        return {
            "id": "series_4060_metabolism_01",
            "title": "4060 신진대사 · 근육 회복 실전 가이드 5부작",
            "pillarTopic": pillar_topic,
            "targetAudience": "40~60대 웰에이징 · 체력 회복 · 나잇살 관리 독자",
            "createdAt": now.isoformat(),
            "episodes": [
                {
                    "ep": 1,
                    "title": "4060 신진대사 효율 저하, 나이 탓이 아니라 기준의 문제입니다 (핵심 3가지)",
                    "keyword": "4060 신진대사 저하 원인",
                    "hook": "적게 먹는데도 피곤하고 살이 안 빠진다면 의지가 아니라 근육과 대사 기준 문제입니다.",
                    "status": "published",
                    "filePath": "20261207_MASTER_HTML_마스터캠페인_v2.html",
                },
                {
                    "ep": 2,
                    "title": "40~50대 근손실 막는 단백질 하루 섭취량, 한 끼에 몰아 먹으면 안 되는 이유",
                    "keyword": "50대 하루 단백질 섭취량",
                    "hook": "몸무게 70kg이라면 하루 70~84g, 세 끼에 25g씩 나눠 먹어야 흡수가 됩니다.",
                    "status": "planned",
                    "filePath": "202612_series02_단백질섭취기준.html",
                },
                {
                    "ep": 3,
                    "title": "50대 걷기·근력 운동, 매일 무리하다 무릎부터 망가집니다 (주 3회 기준)",
                    "keyword": "50대 관절 보호 걷기 근력 주3회",
                    "hook": "만 보 집착 버리고 하루 35분, 근력은 월·수·금 주 3회와 회복일이 핵심입니다.",
                    "status": "planned",
                    "filePath": "202612_series03_관절보호근력걷기.html",
                },
                {
                    "ep": 4,
                    "title": "식단 조절해도 뱃살만 안 빠지는 이유, 수면 부족과 코르티솔의 관계",
                    "keyword": "4050 수면부족 뱃살 코르티솔",
                    "hook": "하루 6시간 이하로 자면 스트레스 호르몬이 치솟아 지방을 복부에 쌓아둡니다.",
                    "status": "planned",
                    "filePath": "202612_series04_수면코르티솔뱃살.html",
                },
                {
                    "ep": 5,
                    "title": "식곤증과 혈당 스파이크 줄이는 식사 순서와 식후 15분 산책 루틴",
                    "keyword": "혈당 스파이크 식사 순서 식후 15분 산책",
                    "hook": "밥부터 뜨지 말고 채소 5분 → 단백질 → 밥 순서와 숨 안 차는 15분 산책이면 충분합니다.",
                    "status": "planned",
                    "filePath": "202612_series05_혈당식사순서산책.html",
                },
            ],
        }

    slug = re.sub(r"[^가-힣A-Za-z0-9]+", "_", pillar_topic).strip("_")[:24] or "custom"
    return {
        "id": f"series_{slug}_{now.strftime('%Y%m')}",
        "title": f"4060 {pillar_topic} 실전 가이드 5부작",
        "pillarTopic": pillar_topic,
        "targetAudience": "40~60대 웰에이징 · AI 실전 독자",
        "createdAt": now.isoformat(),
        "episodes": [
            {"ep": 1, "title": f"{pillar_topic}, 흔히 놓치는 핵심 기준 3가지", "keyword": f"4060 {pillar_topic} 기준", "hook": "통념과 달리 핵심 숫자 3가지만 짚으면 절반은 해결됩니다.", "status": "planned"},
            {"ep": 2, "title": f"{pillar_topic} 시작할 때 피해야 할 실수 3가지", "keyword": f"{pillar_topic} 주의사항", "hook": "열심히 해도 효과가 없다면 순서가 거꾸로일 가능성이 큽니다.", "status": "planned"},
            {"ep": 3, "title": f"하루 10분 {pillar_topic} 현실 루틴표", "keyword": f"{pillar_topic} 루틴", "hook": "거창한 계획보다 매일 지킬 수 있는 최소 단위가 답입니다.", "status": "planned"},
            {"ep": 4, "title": f"{pillar_topic} 도구 · 영양 · 환경 고르는 기준", "keyword": f"{pillar_topic} 선택 기준", "hook": "광고 문구 말고 성분표와 실사용 기준 2가지만 보세요.", "status": "planned"},
            {"ep": 5, "title": f"2주 점검표: {pillar_topic} 변화 확인과 다음 단계", "keyword": f"{pillar_topic} 자가점검", "hook": "2주 뒤 몸의 변화를 숫자로 확인하고 루틴을 고정합니다.", "status": "planned"},
        ],
    }


def save_registry(series_obj):
    for sdir in BRAIN_SHARED_DIRS:
        if not os.path.isdir(sdir):
            continue
        reg_path = os.path.join(sdir, "series_registry.json")
        data = {"updatedAt": "", "series": []}
        if os.path.isfile(reg_path):
            try:
                with open(reg_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
            except Exception:
                pass
        others = [s for s in data.get("series", []) if s.get("id") != series_obj["id"]]
        data["updatedAt"] = datetime.datetime.now().isoformat()
        data["series"] = [series_obj] + others
        with open(reg_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


def main():
    cfg = {}
    if os.path.isfile(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
        except Exception:
            pass
    pillar = sys.argv[1] if len(sys.argv) > 1 else str(cfg.get("PILLAR_TOPIC", "4060 신진대사 및 근육 건강")).strip()
    series = build_default_series(pillar)
    save_registry(series)

    now = datetime.datetime.now()
    ym = now.strftime("%Y-%m")
    ymd = now.strftime("%Y%m%d")
    out_dir = os.path.join(OUT_ROOT, ym)
    os.makedirs(out_dir, exist_ok=True)
    md_path = os.path.join(out_dir, f"{ymd}_writer_시리즈기획맵_{series['id']}_v1.md")

    lines = [
        f"# {series['title']}",
        f"",
        f"- **시리즈 ID:** `{series['id']}`",
        f"- **핵심 주제:** {series['pillarTopic']}",
        f"- **타깃 독자:** {series['targetAudience']}",
        f"- **연재 전략:** 단발 발행 금지 — 매 편 상·하단에 5부작 전체 목차와 이전/다음 편 내부링크를 배치해 페이지 체류시간과 재방문 클릭률을 극대화합니다.",
        f"",
        f"## 연재 에피소드 클러스터 (5부작)",
        f"",
        f"| 회차 | 상태 | 제목 (통념 반전 + 숫자 기준) | 핵심 검색 키워드 | 도입 훅 |",
        f"|---:|---|---|---|---|",
    ]
    for e in series["episodes"]:
        lines.append(f"| {e['ep']}편 | {e['status']} | {e['title']} | {e['keyword']} | {e['hook']} |")

    lines.extend([
        "",
        "## 플랫폼별 시리즈 파생 규칙",
        "- **네이버 블로그:** 5편 완결 장문 시리즈 + 각 편 말미에 다음 편 링크 및 검증 완료 실물 도구 연결",
        "- **인스타그램:** 각 편당 4:5 타이포 카드 1세트(3~5장) + 저장 유도 + 다음 편 예고",
        "- **X / 스레드:** 각 편의 핵심 숫자 기준 1개씩 압축 발행 후 본문 시리즈로 유입 유도",
    ])

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"📚 [writer_series_plan] 5부작 시리즈 기획 및 레지스트리 등록 완료")
    print(f"  ✅ 시리즈 ID : {series['id']} ({len(series['episodes'])}편)")
    print(f"  📄 기획서    : {md_path}")
    print(f"  🗂️ 레지스트리: _shared/series_registry.json 동기화 완료")


if __name__ == "__main__":
    main()
