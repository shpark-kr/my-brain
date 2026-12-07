#!/usr/bin/env python3
r"""📈 유입·클릭수(CTR) PDCA 지속 개선 감사 루프 — growth_pdca_loop.py

대상 HTML/마크다운 콘텐츠를 7대 클릭·유입 지표(100점 만점)로 자동 분석·검토하고,
부족한 점을 _shared/growth_backlog.json에 지속 관리 목록으로 등록/갱신하며,
회차별 개선 추이(Before → After)와 PDCA 액션 리포트를 저장합니다.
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
CONFIG_PATH = os.path.join(HERE, "growth_pdca_loop.json")
OUT_ROOT = r"C:\Data\Project\connect-ai\결과물\01_전략_리서치"
BRAIN_SHARED_DIRS = [
    r"C:\Data\Project\connect-ai\.secondbrain\_company\_shared",
    os.path.join(os.path.expanduser("~"), ".connect-ai-brain", "_company", "_shared"),
]
EMOJI_RE = re.compile("(?:[\U0001F300-\U0001FAFF\U00002600-\U000027BF]\uFE0F?|[0-9#*]\uFE0F?\u20E3)")


def load_live_services():
    p = os.path.join(BRAIN_SHARED_DIRS[0], "live_services.json")
    if os.path.isfile(p):
        try:
            with open(p, "r", encoding="utf-8") as f:
                return json.load(f).get("services", [])
        except Exception:
            pass
    return []


def audit_content_for_growth(target_path):
    with open(target_path, "r", encoding="utf-8") as f:
        raw = f.read()
    base_dir = os.path.dirname(os.path.abspath(target_path))
    is_html = target_path.lower().endswith(".html")

    # Strip <style> and <script> for text analysis
    visible = re.sub(r"<style[\s\S]*?</style>", " ", raw, flags=re.I)
    visible = re.sub(r"<script[\s\S]*?</script>", " ", visible, flags=re.I)
    text_only = re.sub(r"<[^>]+>", " ", visible) if is_html else visible
    text_only = re.sub(r"\s+", " ", text_only).strip()

    breakdown = {}
    findings = []

    # 1. 제목 CTR 훅 & 숫자 구체성 (15점)
    title_m = re.search(r"<title>([^<]+)</title>", raw, re.I) or re.search(r"^#\s+(.+)$", raw, re.M)
    title = title_m.group(1).strip() if title_m else ""
    s1 = 15
    if not re.search(r"\d+", title):
        s1 -= 5
        findings.append(("CTR-01", "P1", "제목 CTR", "제목에 구체적 숫자/타깃 기준이 부족함", "제목에 연령(4060)·기준 개수(3가지)·구체 수치 포함", "writer"))
    if re.search(r"필독!|필수\s*경고|충격", title) or EMOJI_RE.search(title):
        s1 -= 6
        findings.append(("CTR-02", "P0", "제목 CTR", "제목에 AI/스팸 느낌의 과장 배지 또는 이모지 포함", "제목 이모지·'필독!' 제거 후 통념 반전 + 숫자 문구로 교정", "writer"))
    breakdown["1_제목_CTR_훅"] = max(0, s1)

    # 2. 실물 이미지 존재율 & Placeholder 0건 (20점)
    placeholders = len(re.findall(r"""\[Image\s*Placeholder|class=["']image-placeholder["']""", raw, re.I))
    img_srcs = re.findall(r"""<img[^>]+src=["']([^"']+)["']""", raw, re.I)
    valid_imgs = 0
    broken_imgs = 0
    for src in img_srcs:
        if src.startswith(("http://", "https://", "data:image/")):
            valid_imgs += 1
        elif src.startswith("["):
            broken_imgs += 1
        else:
            cand = os.path.normpath(os.path.join(base_dir, src))
            if os.path.isfile(cand) and os.path.getsize(cand) > 1000:
                valid_imgs += 1
            else:
                broken_imgs += 1
    s2 = 20
    if placeholders > 0 or broken_imgs > 0:
        s2 -= min(20, (placeholders + broken_imgs) * 6)
        findings.append(("IMG-01", "P0", "실물 이미지", f"플레이스홀더({placeholders}건) 또는 깨진 이미지({broken_imgs}건) 존재", "image 에이전트 img_card_render.py 실행 후 실물 PNG 경로 연결", "image"))
    elif valid_imgs == 0:
        s2 -= 14
        findings.append(("IMG-02", "P0", "실물 이미지", "본문에 시각 에셋(배너/차트/카드) 0건", "최소 2~4종 실물 PNG(대표 배너+데이터 차트+SNS 카드) 삽입", "image"))
    breakdown["2_실물_이미지_무결성"] = max(0, s2)

    # 3. 아이콘 최소화 & AI티 제거율 (15점)
    emojis = EMOJI_RE.findall(text_only)
    raw_md_bold_in_html = len(re.findall(r"\*\*[^*<]{2,60}\*\*", visible)) if is_html else 0
    ai_phrases = len(re.findall(r"안녕하세요,\s*온현입니다|귀\s*기울여|막연한\s*공허함|지금\s*바로\s*체크하세요|필수\s*경고", text_only))
    s3 = 15
    if len(emojis) > 2:
        s3 -= min(8, len(emojis) - 2)
        findings.append(("TONE-01", "P0", "아이콘·AI티", f"장식 아이콘/이모지 과다({len(emojis)}개)로 AI 작성 티 노출", "장식 아이콘 전면 제거(≤2개), 타이포그래피·여백·컬러 위계로 대체", "designer"))
    if raw_md_bold_in_html > 0:
        s3 -= 4
        findings.append(("TONE-02", "P1", "HTML 품질", f"HTML 본문에 마크다운 **볼드** 기호 {raw_md_bold_in_html}건 그대로 노출", "HTML 태그(<strong>)로 변환 및 과잉 볼드 절제", "writer"))
    if ai_phrases > 0:
        s3 -= min(6, ai_phrases * 2)
        findings.append(("TONE-03", "P0", "말투 통일", f"AI 상투 표현 {ai_phrases}건 잔존", "writer_voice_tone.py 및 voice_dataset.jsonl 기준 말투 교정", "writer"))
    breakdown["3_아이콘최소화_AI티제거"] = max(0, s3)

    # 4. 타이포그래피 · 4060 가독성 구조 (15점)
    s4 = 15
    if is_html:
        has_vp = bool(re.search(r"""name=["']viewport["']""", raw, re.I))
        has_lh = bool(re.search(r"line-height\s*:\s*1\.[6789]", raw, re.I))
        has_font17 = bool(re.search(r"font-size\s*:\s*(?:1[789]|2\d)px", raw, re.I))
        if not has_vp:
            s4 -= 5
            findings.append(("UX-01", "P1", "가독성", "모바일 viewport 메타 누락", "반응형 viewport 및 4060 모바일 패딩 적용", "designer"))
        if not has_lh or not has_font17:
            s4 -= 5
            findings.append(("UX-02", "P1", "타이포그래피", "4060 권장 본문 폰트 크기(17~18px) 또는 행간(1.75+) 미명시", "본문 17~18px · 행간 1.75~1.85 · 명확한 헤딩 웨이트 대비 적용", "designer"))
    breakdown["4_타이포_4060가독성"] = max(0, s4)

    # 5. 실물 서비스 검증 & 가짜 CTA 0건 (15점)
    fake_ctas = len(re.findall(r"""href=["']#CTA_LINK["']|href=["']#["']""", raw, re.I))
    live_svcs = load_live_services()
    hrefs = re.findall(r"""href=["']([^"']+)["']""", raw, re.I)
    verified_service_links = 0
    for h in hrefs:
        if h.startswith(("#", "mailto:", "javascript:")):
            continue
        if h.startswith(("http://", "https://")):
            continue
        cand = os.path.normpath(os.path.join(base_dir, h))
        if os.path.isfile(cand) and any(os.path.normcase(os.path.abspath(s.get("filePath", ""))) == os.path.normcase(os.path.abspath(cand)) for s in live_svcs):
            verified_service_links += 1
    s5 = 15
    if fake_ctas > 0:
        s5 -= 15
        findings.append(("SVC-01", "P0", "가짜 CTA 차단", f"동작하지 않는 가짜 CTA 링크({fake_ctas}건: #CTA_LINK 등) 발견", "가짜 CTA 즉시 제거 → developer(dev_service_builder.py)로 실물 서비스 선구축 후 검증된 경로만 연결", "developer"))
    elif re.search(r"무료\s*진단|자가\s*진단|자가\s*점검", text_only) and verified_service_links == 0:
        s5 -= 10
        findings.append(("SVC-02", "P0", "실물 서비스 연동", "진단/점검 문구가 있으나 검증된 실물 서비스 링크가 연결되지 않음", "_shared/live_services.json 등록 실물 서비스 연결 또는 실천 마무리로 대체", "developer"))
    breakdown["5_실물서비스_가짜CTA차단"] = max(0, s5)

    # 6. 시리즈 클러스터 & 내부링크 체류 구조 (10점)
    has_series = bool(re.search(r"시리즈|5부작|다음\s*편|이전\s*편|1편.*2편", text_only))
    s6 = 10 if has_series else 0
    if not has_series:
        findings.append(("SER-01", "P1", "시리즈 연재", "단발성 고립 문서(시리즈 목차·이전/다음 편 연결 없음)", "writer_series_plan.py로 5부작 시리즈 목차·다음 편 예고 링크 삽입", "writer"))
    breakdown["6_시리즈_내부링크"] = s6

    # 7. SEO 메타 · 검색 유입 구조 (10점)
    s7 = 10
    if is_html:
        if not re.search(r"""name=["']description["']""", raw, re.I):
            s7 -= 5
            findings.append(("SEO-01", "P1", "검색 유입(SEO)", "<meta name=\"description\"> 누락으로 검색 결과 스니펫 클릭률 손실", "핵심 키워드 + 숫자 기준 포함 120자 내외 meta description 추가", "marketer"))
        if not re.search(r"<h1[^>]*>", raw, re.I) or not re.search(r"<h2[^>]*>", raw, re.I):
            s7 -= 5
            findings.append(("SEO-02", "P2", "검색 구조", "H1/H2 시맨틱 계층 불완전", "단일 H1 + 번호형 H2 구조 정비", "writer"))
    breakdown["7_SEO_메타구조"] = max(0, s7)

    total = sum(breakdown.values())
    grade = "A" if total >= 88 else ("B" if total >= 74 else ("C" if total >= 55 else "D"))
    return {
        "file": target_path,
        "totalScore": total,
        "grade": grade,
        "breakdown": breakdown,
        "stats": {
            "validImages": valid_imgs,
            "placeholders": placeholders,
            "brokenImages": broken_imgs,
            "emojiCount": len(emojis),
            "fakeCtaCount": fake_ctas,
            "verifiedServiceLinks": verified_service_links,
        },
        "findings": findings,
    }


def update_backlog(audit_res):
    now = datetime.datetime.now().isoformat()
    found_ids = {f[0] for f in audit_res["findings"]}

    # Continuous ongoing PDCA items that should always exist as standing improvement tasks
    standing_items = [
        ("GROW-01", "P1", "제목 A/B 테스트", "네이버·스레드·X 클릭률(CTR) 향상을 위한 제목 2안 비교 점검 미실행", "매 편 발행 후 48시간 뒤 CTR/조회수 비교해 상위 훅 패턴을 voice_profile.json에 반영", "marketer"),
        ("GROW-02", "P1", "시리즈 후속편 발행", "5부작 시리즈 중 2~5편 미작성 상태", "2편(단백질 섭취량) → 3편(50대 걷기·근력) → 4편(수면·코르티솔) → 5편(식사 순서) 순차 제작 및 상호 내부링크 연결", "writer"),
        ("GROW-03", "P2", "유입 서비스 확장", "후속 시리즈별 전용 실물 도구(단백질 분배 계산기, 걷기 루틴 플래너) 추가 여지", "후속편 작성 전 dev_service_builder.py로 실물 도구 선구축 후 연결", "developer"),
    ]

    for sdir in BRAIN_SHARED_DIRS:
        if not os.path.isdir(sdir):
            continue
        p = os.path.join(sdir, "growth_backlog.json")
        data = {"updatedAt": "", "history": [], "items": []}
        if os.path.isfile(p):
            try:
                with open(p, "r", encoding="utf-8") as f:
                    data = json.load(f)
            except Exception:
                pass

        by_id = {it["id"]: it for it in data.get("items", []) if isinstance(it, dict) and it.get("id")}

        # Mark previously open audit items as resolved if no longer detected
        for k, it in by_id.items():
            if not k.startswith("GROW-") and k not in found_ids and it.get("status") != "resolved":
                it["status"] = "resolved"
                it["updatedAt"] = now

        # Upsert current findings as open
        for fid, prio, cat, issue, action, owner in audit_res["findings"]:
            by_id[fid] = {
                "id": fid, "priority": prio, "category": cat,
                "issue": issue, "action": action, "owner": owner,
                "status": "open", "updatedAt": now,
            }

        # Ensure standing continuous PDCA items exist
        for sid, prio, cat, issue, action, owner in standing_items:
            if sid not in by_id:
                by_id[sid] = {
                    "id": sid, "priority": prio, "category": cat,
                    "issue": issue, "action": action, "owner": owner,
                    "status": "open", "updatedAt": now,
                }

        history = data.get("history", [])
        history.append({
            "at": now,
            "file": os.path.basename(audit_res["file"]),
            "score": audit_res["totalScore"],
            "grade": audit_res["grade"],
            "openIssues": len(audit_res["findings"]),
        })
        data["updatedAt"] = now
        data["history"] = history[-20:]
        data["items"] = list(by_id.values())
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    return data


def main():
    cfg = {}
    if os.path.isfile(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
        except Exception:
            pass

    target = sys.argv[1] if len(sys.argv) > 1 else str(cfg.get("TARGET_FILE", "")).strip()
    if not target or not os.path.isfile(target):
        print(f"❌ 감사할 파일을 찾을 수 없습니다: {target}")
        sys.exit(1)

    res = audit_content_for_growth(target)
    backlog = update_backlog(res)

    now = datetime.datetime.now()
    ym = now.strftime("%Y-%m")
    ymd = now.strftime("%Y%m%d")
    out_dir = os.path.join(OUT_ROOT, ym)
    os.makedirs(out_dir, exist_ok=True)
    report_path = os.path.join(out_dir, f"{ymd}_marketer_GrowthPDCA_Backlog_v1.md")

    lines = [
        f"# 유입 · 클릭수(CTR) PDCA 지속 개선 리포트 ({now.strftime('%Y-%m-%d %H:%M')})",
        "",
        f"- **최신 감사 대상:** `{target}`",
        f"- **종합 유입·품질 점수:** **{res['totalScore']}점 / 100점 ({res['grade']}등급)**",
        f"- **핵심 지표:** 실물 이미지 {res['stats']['validImages']}장 · 플레이스홀더 {res['stats']['placeholders']}건 · 이모지 {res['stats']['emojiCount']}개 · 가짜 CTA {res['stats']['fakeCtaCount']}건 · 검증 서비스 링크 {res['stats']['verifiedServiceLinks']}건",
        "",
        "## 1. 7대 유입·CTR 항목별 채점",
        "| 항목 | 점수 |",
        "|---|---:|",
    ]
    for k, v in res["breakdown"].items():
        lines.append(f"| {k} | {v}점 |")

    lines.extend(["", "## 2. 회차별 PDCA 점수 추이 (분석 → 검토 → 적용 → 재분석)", "| 시각 | 대상 파일 | 점수 | 등급 | 미해결 결함 |", "|---|---|---:|---|---:|"])
    for h in backlog.get("history", [])[-8:]:
        lines.append(f"| {h['at'][:16]} | {h['file']} | {h['score']}점 | {h['grade']} | {h['openIssues']}건 |")

    lines.extend(["", "## 3. 지속 개선 백로그 (Active & Resolved)", "| ID | 우선순위 | 상태 | 영역 | 부족한 점 / 과제 | 실행 개선안 | 담당 |", "|---|---|---|---|---|---|---|"])
    for it in backlog.get("items", []):
        lines.append(f"| {it['id']} | {it['priority']} | {it['status']} | {it['category']} | {it['issue']} | {it['action']} | {it['owner']} |")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"📈 [growth_pdca_loop] {os.path.basename(target)} → {res['totalScore']}점({res['grade']})")
    for k, v in res["breakdown"].items():
        print(f"  · {k}: {v}점")
    print(f"  · 신규/잔여 결함: {len(res['findings'])}건 | PDCA 리포트: {report_path}")


if __name__ == "__main__":
    main()
