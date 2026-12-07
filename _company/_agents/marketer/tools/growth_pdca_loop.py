#!/usr/bin/env python3
r"""📈 유입·클릭수(CTR) & 동일 주제 통합 HTML 허브 PDCA 감시·빌드 루프 — growth_pdca_loop.py

3가지 모드를 지원합니다:
  1) 단일 파일 감사: python growth_pdca_loop.py <파일경로>
     - 8대 지표(제목 CTR, 실물 이미지, 아이콘/AI티, 타이포, 실물 서비스, 시리즈, SEO, 단일 통합 HTML 허브) 100점 채점
  2) 전사 주제별 분산 산출물 자동 감시: python growth_pdca_loop.py --scan-all
     - 결과물/01_~07_/YYYY-MM/ 전체를 스캔해 같은 주제의 산출물이 분산 .md로만 있고
       단일 통합 HTML 허브(_HUB_ / MASTER_HTML_)가 없으면 HUB-TOPIC-<주제> P0 위반으로 탐지·백로그 등록
  3) 동일 주제 자동 통합 HTML 허브 빌드: python growth_pdca_loop.py --build-hub <주제명>
     - 같은 주제로 흩어진 모든 플랫폼별 산출물(.md)을 탭 전환이 가능한 하나의 통합 HTML 파일로 자동 생성
"""
import datetime
import html as html_lib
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
OUTPUT_ROOT = r"C:\Data\Project\connect-ai\결과물"
REPORT_OUT_ROOT = os.path.join(OUTPUT_ROOT, "01_전략_리서치")
HUB_OUT_ROOT = os.path.join(OUTPUT_ROOT, "03_콘텐츠_글쓰기_번역")
BRAIN_SHARED_DIRS = [
    r"C:\Data\Project\connect-ai\.secondbrain\_company\_shared",
    os.path.join(os.path.expanduser("~"), ".connect-ai-brain", "_company", "_shared"),
]
EMOJI_RE = re.compile("(?:[\U0001F300-\U0001FAFF\U00002600-\U000027BF]\uFE0F?|[0-9#*]\uFE0F?\u20E3)")

SCAN_CATEGORIES = [
    "01_전략_리서치",
    "03_콘텐츠_글쓰기_번역",
    "04_디자인_이미지_상품",
    "05_영상_모션_사운드",
    "06_발표_슬라이드",
    "07_개발_웹_3D_XR",
]

TOPIC_CLUSTERS = [
    ("신진대사", re.compile(r"신진대사|대사건강|대사|metabolism", re.I)),
    ("관절", re.compile(r"관절|무릎|joint|healthshowroom|쇼룸", re.I)),
    ("다이어트", re.compile(r"다이어트|체중|뱃살|diet", re.I)),
    ("단백질", re.compile(r"단백질|근손실|protein", re.I)),
    ("피부", re.compile(r"피부|보습|skin", re.I)),
    ("수면", re.compile(r"수면|코르티솔|마그네슘|sleep", re.I)),
    ("AI", re.compile(r"\bai\b|에이전트|자동화", re.I)),
]


def load_live_services():
    p = os.path.join(BRAIN_SHARED_DIRS[0], "live_services.json")
    if os.path.isfile(p):
        try:
            with open(p, "r", encoding="utf-8") as f:
                return json.load(f).get("services", [])
        except Exception:
            pass
    return []


def detect_topic(filepath, text=""):
    name = os.path.basename(filepath)
    sample = f"{name} {text[:800]}"
    for slug, rx in TOPIC_CLUSTERS:
        if rx.search(sample):
            return slug
    return "기타"


def detect_platform_label(filepath, text=""):
    s = f"{os.path.basename(filepath)} {text[:300]}".lower()
    if "xr" in s or "showroom" in s or "쇼룸" in s:
        return "WebXR · 3D 공간"
    if "slides" in s or "슬라이드" in s or "스토리보드" in s:
        return "발표 슬라이드 · 스토리보드"
    if "naver" in s or "blog" in s or "블로그" in s:
        return "네이버 블로그"
    if "tweet" in s or "x_" in s or "트위터" in s:
        return "X (트위터)"
    if "insta" in s or "인스타" in s or "릴스" in s:
        return "인스타그램"
    if "image_prompts" in s or "이미지" in s or "design" in s:
        return "비주얼 · 이미지 기획"
    if "youtube" in s or "유튜브" in s or "쇼츠" in s:
        return "유튜브 · 쇼츠"
    if "readme" in s or "master_plan" in s or "트렌드" in s or "리서치" in s:
        return "전략 · 리서치 개요"
    return "연관 산출물"


def is_meta_report_file(filename):
    fn = filename.lower()
    return any(k in fn for k in [
        "growthpdca", "일일산출물정리인덱스", "releaseqagate", "master_index",
        "시리즈기획맵", "voicepolished", "images_manifest",
    ])


def is_hub_html(filename):
    fn = filename.lower()
    return fn.endswith(".html") and ("_hub_" in fn or "master_html_" in fn)


def audit_content_for_growth(target_path):
    with open(target_path, "r", encoding="utf-8") as f:
        raw = f.read()
    base_dir = os.path.dirname(os.path.abspath(target_path))
    fname = os.path.basename(target_path)
    is_html = fname.lower().endswith(".html")

    visible = re.sub(r"<style[\s\S]*?</style>", " ", raw, flags=re.I)
    visible = re.sub(r"<script[\s\S]*?</script>", " ", visible, flags=re.I)
    text_only = re.sub(r"<[^>]+>", " ", visible) if is_html else visible
    text_only = re.sub(r"\s+", " ", text_only).strip()

    breakdown = {}
    findings = []

    # 1. 제목 CTR 훅 & 숫자 구체성 (10점)
    title_m = re.search(r"<title>([^<]+)</title>", raw, re.I) or re.search(r"^#\s+(.+)$", raw, re.M)
    title = title_m.group(1).strip() if title_m else ""
    s1 = 10
    if not re.search(r"\d+", title):
        s1 -= 4
        findings.append(("CTR-01", "P1", "제목 CTR", "제목에 구체적 숫자/타깃 기준이 부족함", "제목에 연령(4060)·기준 개수(3가지)·구체 수치 포함", "writer"))
    if re.search(r"필독!|필수\s*경고|충격", title) or EMOJI_RE.search(title):
        s1 -= 5
        findings.append(("CTR-02", "P0", "제목 CTR", "제목에 AI/스팸 느낌의 과장 배지 또는 이모지 포함", "제목 이모지·'필독!' 제거 후 통념 반전 + 숫자 문구로 교정", "writer"))
    breakdown["1_제목_CTR_훅"] = max(0, s1)

    # 2. 실물 이미지 존재율 & Placeholder 0건 (15점)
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
    s2 = 15
    if placeholders > 0 or broken_imgs > 0:
        s2 -= min(15, (placeholders + broken_imgs) * 5)
        findings.append(("IMG-01", "P0", "실물 이미지", f"플레이스홀더({placeholders}건) 또는 깨진 이미지({broken_imgs}건) 존재", "image 에이전트 img_card_render.py 실행 후 실물 PNG 경로 연결", "image"))
    elif valid_imgs == 0:
        s2 -= 10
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
        findings.append(("TONE-02", "P1", "HTML 품질", f"HTML 본문에 마크다운 **볼드** 기호 {raw_md_bold_in_html}건 노출", "HTML 태그(<strong>)로 변환 및 과잉 볼드 절제", "writer"))
    if ai_phrases > 0:
        s3 -= min(6, ai_phrases * 2)
        findings.append(("TONE-03", "P0", "말투 통일", f"AI 상투 표현 {ai_phrases}건 잔존", "writer_voice_tone.py 및 voice_dataset.jsonl 기준 말투 교정", "writer"))
    breakdown["3_아이콘최소화_AI티제거"] = max(0, s3)

    # 4. 타이포그래피 · 4060 가독성 구조 (10점)
    s4 = 10
    if is_html:
        has_vp = bool(re.search(r"""name=["']viewport["']""", raw, re.I))
        has_lh = bool(re.search(r"line-height\s*:\s*1\.[6789]", raw, re.I))
        has_font17 = bool(re.search(r"font-size\s*:\s*(?:1[789]|2\d)px", raw, re.I))
        if not has_vp:
            s4 -= 4
            findings.append(("UX-01", "P1", "가독성", "모바일 viewport 메타 누락", "반응형 viewport 및 4060 모바일 패딩 적용", "designer"))
        if not has_lh or not has_font17:
            s4 -= 4
            findings.append(("UX-02", "P1", "타이포그래피", "4060 권장 본문 폰트(17~18px) 또는 행간(1.75+) 미명시", "본문 17~18px · 행간 1.75~1.85 적용", "designer"))
    else:
        s4 -= 5
    breakdown["4_타이포_4060가독성"] = max(0, s4)

    # 5. 실물 서비스 검증 & 가짜 CTA 0건 (15점)
    fake_ctas = len(re.findall(r"""href=["']#CTA_LINK["']|href=["']#["']""", raw, re.I))
    live_svcs = load_live_services()
    hrefs = re.findall(r"""href=["']([^"']+)["']""", raw, re.I)
    verified_service_links = 0
    for h in hrefs:
        if h.startswith(("#", "mailto:", "javascript:", "http://", "https://")):
            continue
        cand = os.path.normpath(os.path.join(base_dir, h))
        if os.path.isfile(cand) and any(os.path.normcase(os.path.abspath(s.get("filePath", ""))) == os.path.normcase(os.path.abspath(cand)) for s in live_svcs):
            verified_service_links += 1
    s5 = 15
    if fake_ctas > 0:
        s5 -= 15
        findings.append(("SVC-01", "P0", "가짜 CTA 차단", f"동작하지 않는 가짜 CTA 링크({fake_ctas}건) 발견", "가짜 CTA 즉시 제거 → dev_service_builder.py로 실물 서비스 선구축 후 검증 경로 연결", "developer"))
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
            findings.append(("SEO-01", "P1", "검색 유입(SEO)", "<meta name=\"description\"> 누락", "핵심 키워드 + 숫자 기준 포함 120자 내외 meta description 추가", "marketer"))
        if not re.search(r"<h1[^>]*>", raw, re.I) or not re.search(r"<h2[^>]*>", raw, re.I):
            s7 -= 5
            findings.append(("SEO-02", "P2", "검색 구조", "H1/H2 시맨틱 계층 불완전", "단일 H1 + 번호형 H2 구조 정비", "writer"))
    else:
        s7 -= 5
    breakdown["7_SEO_메타구조"] = max(0, s7)

    # 8. [신규] 동일 주제 단일 통합 HTML 허브 준수 (15점)
    s8 = 15
    if not is_html:
        s8 = 0
        findings.append(("HUB-01", "P0", "통합 HTML 허브", f"{fname}이 분산 마크다운(.md) 상태이며 단일 통합 HTML 형태가 아님", "동일 주제 전 플랫폼 산출물을 하나의 통합 HTML(YYYYMMDD_HUB_<주제>_통합뷰_v1.html)로 통합", "marketer"))
    else:
        plat_signals = sum(1 for rx in [
            re.compile(r"네이버|블로그", re.I),
            re.compile(r"인스타|instagram|캐러셀|릴스", re.I),
            re.compile(r"스레드|threads|트위터|\bx\b", re.I),
            re.compile(r"유튜브|쇼츠|슬라이드|스토리보드|webxr|\bxr\b|3d|자가점검|자가진단", re.I),
        ] if rx.search(text_only))
        if plat_signals < 2:
            s8 -= 8
            findings.append(("HUB-02", "P1", "통합 HTML 허브", f"{fname}에 2개 이상 플랫폼 산출물이 통합되어 있지 않음(감지 {plat_signals}개)", "같은 주제의 블로그·SNS·슬라이드·XR 산출물을 하나의 HTML 탭/섹션에 통합", "marketer"))
        if not re.search(r"<section|<nav|tab-btn|platform-block", raw, re.I):
            s8 -= 4
            findings.append(("HUB-03", "P2", "통합 HTML 구조", "플랫폼별 섹션/탭 전환 구조가 명확하지 않음", "상단 탭 또는 플랫폼별 <section> 네비게이션 추가", "designer"))
    breakdown["8_단일_통합HTML_허브"] = max(0, s8)

    total = sum(breakdown.values())
    grade = "A" if total >= 88 else ("B" if total >= 74 else ("C" if total >= 55 else "D"))
    return {
        "file": target_path,
        "topic": detect_topic(target_path, text_only),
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
            "isHtml": is_html,
        },
        "findings": findings,
    }


def scan_all_topics(ym=None):
    if not ym:
        ym = datetime.datetime.now().strftime("%Y-%m")
    clusters = {}
    for cat in SCAN_CATEGORIES:
        d = os.path.join(OUTPUT_ROOT, cat, ym)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            fp = os.path.join(d, fn)
            if not os.path.isfile(fp):
                continue
            ext = os.path.splitext(fn)[1].lower()
            if ext not in (".md", ".html"):
                continue
            if is_meta_report_file(fn):
                continue
            try:
                with open(fp, "r", encoding="utf-8") as f:
                    head = f.read(1500)
            except Exception:
                head = ""
            topic = detect_topic(fp, head)
            entry = clusters.setdefault(topic, {"topic": topic, "hubs": [], "scattered": [], "otherHtml": []})
            if is_hub_html(fn):
                entry["hubs"].append(fp)
            elif ext == ".html":
                entry["otherHtml"].append(fp)
            else:
                entry["scattered"].append(fp)

    topic_findings = []
    topic_summaries = []
    for topic, info in sorted(clusters.items()):
        if topic == "기타":
            continue
        has_hub = len(info["hubs"]) > 0
        hub_score = None
        if has_hub:
            latest_hub = sorted(info["hubs"])[-1]
            aud = audit_content_for_growth(latest_hub)
            hub_score = aud["totalScore"]
            topic_findings.extend(aud["findings"])
        elif len(info["scattered"]) >= 1:
            fid = f"HUB-TOPIC-{topic}"
            names = ", ".join(os.path.basename(x) for x in info["scattered"][:4])
            topic_findings.append((
                fid, "P0", "통합 HTML 허브 누락",
                f"'{topic}' 주제의 산출물 {len(info['scattered'])}건({names})이 분산 .md로만 존재하며 통합 HTML 허브가 없음",
                f"python growth_pdca_loop.py --build-hub {topic} 실행해 하나의 통합 HTML 허브로 병합",
                "marketer",
            ))
        topic_summaries.append({
            "topic": topic,
            "hubCount": len(info["hubs"]),
            "scatteredCount": len(info["scattered"]),
            "otherHtmlCount": len(info["otherHtml"]),
            "hubScore": hub_score,
            "status": "PASS (통합 HTML 보유)" if has_hub else f"VIOLATION (분산 .md {len(info['scattered'])}건 미통합)",
            "hubFiles": [os.path.basename(x) for x in info["hubs"]],
            "scatteredFiles": info["scattered"],
        })
    return topic_summaries, topic_findings


def md_to_simple_html(md_text):
    out = []
    in_ul = False
    in_code = False
    for raw_line in md_text.splitlines():
        line = raw_line.rstrip()
        if line.strip().startswith("```"):
            if not in_code:
                if in_ul:
                    out.append("</ul>")
                    in_ul = False
                out.append("<pre><code>")
                in_code = True
            else:
                out.append("</code></pre>")
                in_code = False
            continue
        if in_code:
            out.append(html_lib.escape(line))
            continue
        clean = EMOJI_RE.sub("", line).replace("\uFE0F", "").strip()
        if not clean:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            continue
        if re.match(r"^---+$", clean):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            out.append("<hr>")
            continue
        m_h = re.match(r"^(#{1,4})\s+(.+)$", clean)
        if m_h:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            lvl = min(4, len(m_h.group(1)) + 1)
            body = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", html_lib.escape(m_h.group(2)))
            out.append(f"<h{lvl}>{body}</h{lvl}>")
            continue
        m_li = re.match(r"^(?:[-*]|\d+[.)])\s+(.+)$", clean)
        if m_li:
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            body = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", html_lib.escape(m_li.group(1)))
            out.append(f"<li>{body}</li>")
            continue
        if in_ul:
            out.append("</ul>")
            in_ul = False
        body = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", html_lib.escape(clean))
        out.append(f"<p>{body}</p>")
    if in_ul:
        out.append("</ul>")
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def build_topic_hub_html(topic_query, ym=None, date_filter=None, max_items=8):
    if not ym:
        ym = datetime.datetime.now().strftime("%Y-%m")
    summaries, _ = scan_all_topics(ym)
    target = next((s for s in summaries if s["topic"] == topic_query or topic_query in s["topic"]), None)
    if not target or not target["scatteredFiles"]:
        print(f"❌ '{topic_query}' 주제에 통합할 분산 산출물이 없습니다.")
        sys.exit(1)

    picked = list(target["scatteredFiles"])
    if date_filter:
        dated = [f for f in picked if date_filter in os.path.basename(f)]
        if dated:
            picked = dated
    picked.sort(key=lambda f: os.path.getmtime(f), reverse=True)
    picked = picked[:max_items]
    target = dict(target, scatteredFiles=picked)

    now = datetime.datetime.now()
    ymd = now.strftime("%Y%m%d")
    out_dir = os.path.join(HUB_OUT_ROOT, ym)
    os.makedirs(out_dir, exist_ok=True)
    slug = re.sub(r"[^가-힣A-Za-z0-9_-]+", "", target["topic"]) or "topic"
    out_file = os.path.join(out_dir, f"{ymd}_HUB_4060{slug}_통합뷰_v1.html")

    # Also locate any real PNG images in 04_디자인_이미지_상품/YYYY-MM if present
    img_dir_cand = os.path.join(OUTPUT_ROOT, "04_디자인_이미지_상품", ym, f"{ymd}_image_4060_metabolism_series01")
    hero_img_rel = ""
    if os.path.isfile(os.path.join(img_dir_cand, "01_blog_hero_16x9.png")):
        hero_img_rel = f"../../04_디자인_이미지_상품/{ym}/{ymd}_image_4060_metabolism_series01/01_blog_hero_16x9.png"

    live_svcs = load_live_services()
    live_svc = live_svcs[0] if live_svcs else None

    tabs_html = ['<button class="tab-btn active" data-tab="all" type="button">전체 한눈에 보기</button>']
    sections_html = []
    for idx, fp in enumerate(target["scatteredFiles"], 1):
        with open(fp, "r", encoding="utf-8") as f:
            txt = f.read()
        plat_label = detect_platform_label(fp, txt)
        tab_id = f"sec-{idx}"
        tabs_html.append(f'<button class="tab-btn" data-tab="{tab_id}" type="button">{idx}. {html_lib.escape(plat_label)}</button>')
        rel_src = os.path.relpath(fp, out_dir).replace("\\", "/")
        sections_html.append(f"""
    <section class="platform-block" id="{tab_id}" data-section="{tab_id}">
        <span class="section-tag">CHANNEL 0{idx} · {html_lib.escape(plat_label)}</span>
        <h2>{idx}. {html_lib.escape(plat_label)} ({html_lib.escape(os.path.basename(fp))})</h2>
        <div class="source-note">원본 연동 파일: <a href="{html_lib.escape(rel_src)}">{html_lib.escape(os.path.basename(fp))}</a></div>
        <div class="content-body">
            {md_to_simple_html(txt)}
        </div>
    </section>""")

    svc_block = ""
    if live_svc and live_svc.get("relativeFromContentMonthDir"):
        svc_block = f"""
    <div class="live-service-box">
        <div class="section-tag">VERIFIED LIVE SERVICE</div>
        <h3>연동 실물 도구: {html_lib.escape(live_svc.get('title', ''))}</h3>
        <p>검증 완료된 로컬 인터랙티브 도구로 바로 이동할 수 있습니다.</p>
        <a class="service-btn" href="{html_lib.escape(live_svc['relativeFromContentMonthDir'])}">{html_lib.escape(live_svc.get('ctaLabel', '실물 도구 열기'))}</a>
    </div>"""

    hero_block = ""
    if hero_img_rel:
        hero_block = f"""
    <figure>
        <img src="{hero_img_rel}" alt="온현 4060 {html_lib.escape(target['topic'])} 통합 허브 대표 배너">
        <figcaption>온현 4060 {html_lib.escape(target['topic'])} 실전 가이드 통합 에셋</figcaption>
    </figure>"""

    full_html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="4060 {html_lib.escape(target['topic'])} 주제의 모든 플랫폼 산출물({len(target['scatteredFiles'])}종)을 하나의 HTML 화면에서 탭 전환으로 통합 조회합니다.">
    <title>4060 {html_lib.escape(target['topic'])} 통합 허브 — 전 플랫폼 산출물 {len(target['scatteredFiles'])}종 한눈에 보기 (온현)</title>
    <style>
        @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');
        :root {{ --bg:#F6F3EC; --surface:#FFFFFF; --ink:#161D27; --muted:#525E6E; --line:#E2DBD0; --accent:#8E412E; --teal:#1D4E56; --soft:#FAF8F4; }}
        * {{ box-sizing: border-box; }}
        body {{ margin:0; padding:32px 18px 80px; background:var(--bg); color:var(--ink); font-family:'Pretendard','Malgun Gothic',sans-serif; font-size:18px; line-height:1.8; word-break:keep-all; }}
        .container {{ max-width:880px; margin:0 auto; background:var(--surface); border:1px solid var(--line); border-radius:12px; padding:48px 44px; }}
        @media (max-width:640px) {{ body {{ font-size:17px; padding:16px 10px 48px; }} .container {{ padding:26px 18px; }} }}
        .eyebrow {{ display:inline-block; background:var(--ink); color:#F6F3EC; font-size:12px; font-weight:700; letter-spacing:0.08em; padding:5px 12px; border-radius:3px; margin-bottom:16px; }}
        h1 {{ font-size:clamp(25px,4vw,34px); font-weight:800; line-height:1.32; margin:0 0 14px; letter-spacing:-0.02em; }}
        .lead {{ color:var(--muted); margin:0 0 24px; padding-bottom:20px; border-bottom:1px solid var(--line); }}
        .tab-bar {{ display:flex; flex-wrap:wrap; gap:8px; margin:22px 0 30px; padding:12px; background:var(--soft); border:1px solid var(--line); border-radius:8px; position:sticky; top:10px; z-index:10; }}
        .tab-btn {{ border:1px solid var(--line); background:#FFFFFF; color:var(--ink); padding:9px 14px; border-radius:6px; font-size:15px; font-weight:700; cursor:pointer; }}
        .tab-btn.active {{ background:var(--ink); color:#FFFFFF; border-color:var(--ink); }}
        .series-box {{ background:var(--soft); border:1px solid var(--line); border-radius:10px; padding:20px 24px; margin:24px 0; font-size:16px; }}
        .platform-block {{ margin:36px 0; padding:28px; border:1px solid var(--line); border-radius:10px; background:#FFFFFF; }}
        .platform-block.hidden {{ display:none; }}
        .section-tag {{ display:inline-block; font-size:12px; font-weight:700; letter-spacing:0.06em; color:var(--accent); margin-bottom:6px; }}
        h2 {{ font-size:22px; font-weight:800; margin:0 0 12px; padding-bottom:10px; border-bottom:2px solid var(--ink); }}
        h3 {{ font-size:19px; font-weight:700; color:var(--accent); margin:24px 0 10px; }}
        .source-note {{ font-size:14px; color:var(--muted); margin-bottom:18px; }}
        .source-note a {{ color:var(--teal); font-weight:600; }}
        figure {{ margin:24px 0; }}
        figure img {{ width:100%; height:auto; border-radius:8px; border:1px solid var(--line); display:block; }}
        figcaption {{ font-size:14px; color:var(--muted); margin-top:8px; }}
        pre {{ background:#161D27; color:#E2E8F0; padding:16px; border-radius:8px; overflow-x:auto; font-size:14px; line-height:1.55; }}
        .live-service-box {{ margin-top:36px; padding:24px; background:#F2F6F6; border:1px solid #C6D8DA; border-radius:10px; }}
        .service-btn {{ display:inline-block; margin-top:10px; padding:12px 22px; background:var(--teal); color:#FFFFFF !important; text-decoration:none; font-weight:700; border-radius:6px; font-size:16px; }}
    </style>
</head>
<body>
<article class="container">
    <span class="eyebrow">ONHYUN UNIFIED TOPIC HUB · {len(target['scatteredFiles'])} CHANNELS</span>
    <h1>4060 {html_lib.escape(target['topic'])} 통합 허브: 전 플랫폼 산출물 {len(target['scatteredFiles'])}종</h1>
    <p class="lead">플랫폼과 포맷(발표 슬라이드·스토리보드·WebXR·블로그·SNS)이 달라도 같은 주제로 제작된 모든 산출물을 이 단일 HTML 파일에서 탭 전환으로 한눈에 검토하고 활용할 수 있습니다.</p>

    <nav class="tab-bar" aria-label="플랫폼별 산출물 탭">
        {''.join(tabs_html)}
    </nav>

    <div class="series-box">
        <strong>시리즈 연재 연결:</strong> 본 허브는 온현 4060 웰에이징 5부작 시리즈의 <strong>{html_lib.escape(target['topic'])}</strong> 트랙을 통합한 마스터 뷰입니다. 이전 편(1편 신진대사 3가지 기준) 및 다음 편(단백질·수면·식사 순서)과 함께 연계 관리됩니다.
    </div>

    {hero_block}
    {''.join(sections_html)}
    {svc_block}
</article>
<script>
(function () {{
    var btns = document.querySelectorAll('.tab-btn');
    var secs = document.querySelectorAll('.platform-block');
    btns.forEach(function (btn) {{
        btn.addEventListener('click', function () {{
            var target = btn.getAttribute('data-tab');
            btns.forEach(function (b) {{ b.classList.remove('active'); }});
            btn.classList.add('active');
            secs.forEach(function (s) {{
                if (target === 'all' || s.getAttribute('data-section') === target) {{
                    s.classList.remove('hidden');
                }} else {{
                    s.classList.add('hidden');
                }}
            }});
        }});
    }});
}})();
</script>
</body>
</html>
"""
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"🧩 [build-hub] '{target['topic']}' 주제 통합 HTML 허브 생성 완료 ({len(target['scatteredFiles'])}개 산출물 병합)")
    print(f"  📄 통합 파일: {out_file}")
    return out_file


def update_backlog(audit_label, total_score, grade, findings, topic_summaries=None):
    now = datetime.datetime.now().isoformat()
    found_ids = {f[0] for f in findings}
    standing_items = [
        ("GROW-01", "P1", "제목 A/B 테스트", "네이버·스레드·X 클릭률(CTR) 향상을 위한 제목 2안 비교 점검 미실행", "매 편 발행 후 48시간 뒤 CTR/조회수 비교해 상위 훅 패턴을 voice_profile.json에 반영", "marketer"),
        ("GROW-02", "P1", "시리즈 후속편 발행", "5부작 시리즈 중 미작성 편 순차 제작 필요", "2편(단백질) → 3편(관절 걷기·근력) → 4편(수면) → 5편(식사 순서) 순차 제작 및 통합 HTML 연결", "writer"),
        ("GROW-03", "P2", "유입 서비스 확장", "후속 시리즈별 전용 실물 도구(단백질 계산기, 걷기 플래너) 추가 여지", "후속편 작성 전 dev_service_builder.py로 실물 도구 선구축 후 연결", "developer"),
    ]

    latest_data = {}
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
        for k, it in by_id.items():
            if not k.startswith("GROW-") and k not in found_ids and it.get("status") != "resolved":
                it["status"] = "resolved"
                it["updatedAt"] = now

        for fid, prio, cat, issue, action, owner in findings:
            by_id[fid] = {
                "id": fid, "priority": prio, "category": cat,
                "issue": issue, "action": action, "owner": owner,
                "status": "open", "updatedAt": now,
            }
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
            "file": audit_label,
            "score": total_score,
            "grade": grade,
            "openIssues": len(findings),
        })
        data["updatedAt"] = now
        data["history"] = history[-30:]
        data["items"] = list(by_id.values())
        if topic_summaries is not None:
            data["topicHubAudit"] = [
                {k: v for k, v in ts.items() if k != "scatteredFiles"}
                for ts in topic_summaries
            ]
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        latest_data = data
    return latest_data


def write_report(title_label, total_score, grade, breakdown, findings, backlog, topic_summaries=None):
    now = datetime.datetime.now()
    ym = now.strftime("%Y-%m")
    ymd = now.strftime("%Y%m%d")
    out_dir = os.path.join(REPORT_OUT_ROOT, ym)
    os.makedirs(out_dir, exist_ok=True)
    report_path = os.path.join(out_dir, f"{ymd}_marketer_GrowthPDCA_Backlog_v1.md")

    lines = [
        f"# 유입 · 클릭수(CTR) & 통합 HTML 허브 PDCA 리포트 ({now.strftime('%Y-%m-%d %H:%M')})",
        "",
        f"- **최신 감사 대상:** `{title_label}`",
        f"- **종합 점수:** **{total_score}점 / 100점 ({grade}등급)**",
        f"- **핵심 감시 규칙:** 8대 지표 (제목 CTR · 실물 이미지 · 아이콘 최소화 · 타이포 · 실물 서비스 · 시리즈 · SEO · **동일 주제 단일 통합 HTML 허브**)",
        "",
    ]

    if breakdown:
        lines.extend(["## 1. 8대 항목별 채점", "| 항목 | 점수 |", "|---|---:|"])
        for k, v in breakdown.items():
            lines.append(f"| {k} | {v}점 |")
        lines.append("")

    if topic_summaries:
        lines.extend(["## 2. 주제별 단일 통합 HTML 허브 전수 감시 현황", "| 주제 | 통합 HTML | 분산 .md | 허브 점수 | 판정 |", "|---|---:|---:|---:|---|"])
        for ts in topic_summaries:
            sc = f"{ts['hubScore']}점" if ts["hubScore"] is not None else "-"
            lines.append(f"| {ts['topic']} | {ts['hubCount']}건 | {ts['scatteredCount']}건 | {sc} | {ts['status']} |")
        lines.append("")

    lines.extend(["## 3. 회차별 PDCA 점수 추이", "| 시각 | 대상 | 점수 | 등급 | 미해결 결함 |", "|---|---|---:|---|---:|"])
    for h in backlog.get("history", [])[-10:]:
        lines.append(f"| {h['at'][:16]} | {h['file']} | {h['score']}점 | {h['grade']} | {h['openIssues']}건 |")

    lines.extend(["", "## 4. 지속 개선 백로그 (Active & Resolved)", "| ID | 우선순위 | 상태 | 영역 | 부족한 점 / 과제 | 실행 개선안 | 담당 |", "|---|---|---|---|---|---|---|"])
    for it in backlog.get("items", []):
        lines.append(f"| {it['id']} | {it['priority']} | {it['status']} | {it['category']} | {it['issue']} | {it['action']} | {it['owner']} |")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return report_path


def main():
    cfg = {}
    if os.path.isfile(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
        except Exception:
            pass

    args = sys.argv[1:]
    mode = str(cfg.get("MODE", "scan_all")).strip()

    if "--build-hub" in args:
        idx = args.index("--build-hub")
        topic_q = args[idx + 1] if idx + 1 < len(args) else "관절"
        date_f = None
        if "--date" in args:
            d_idx = args.index("--date")
            if d_idx + 1 < len(args):
                date_f = args[d_idx + 1]
        built = build_topic_hub_html(topic_q, date_filter=date_f)
        res = audit_content_for_growth(built)
        summaries, scan_findings = scan_all_topics()
        backlog = update_backlog(os.path.basename(built), res["totalScore"], res["grade"], scan_findings, summaries)
        rp = write_report(os.path.basename(built), res["totalScore"], res["grade"], res["breakdown"], scan_findings, backlog, summaries)
        print(f"📈 [growth_pdca_loop] 신규 통합 허브 채점: {res['totalScore']}점({res['grade']}) | 리포트: {rp}")
        return

    if "--scan-all" in args or (not args and mode == "scan_all"):
        summaries, scan_findings = scan_all_topics()
        total_topics = len(summaries)
        passed_topics = sum(1 for s in summaries if s["hubCount"] > 0)
        avg_hub_score = round(sum(s["hubScore"] for s in summaries if s["hubScore"] is not None) / max(1, passed_topics)) if passed_topics else 0
        overall = round((passed_topics / max(1, total_topics)) * 50 + (avg_hub_score * 0.5)) if total_topics else 100
        grade = "A" if overall >= 88 else ("B" if overall >= 74 else ("C" if overall >= 55 else "D"))
        backlog = update_backlog("--scan-all (전사 주제 허브 감시)", overall, grade, scan_findings, summaries)
        rp = write_report("--scan-all (전사 주제 통합 HTML 감시)", overall, grade, None, scan_findings, backlog, summaries)
        print(f"📈 [growth_pdca_loop --scan-all] 전사 주제 감시 완료: {overall}점({grade}) | 통합 준수 {passed_topics}/{total_topics}개 주제")
        for ts in summaries:
            print(f"  · [{ts['topic']}] 통합HTML={ts['hubCount']} | 분산.md={ts['scatteredCount']} | {ts['status']}")
        print(f"  · 탐지된 미해결 결함: {len(scan_findings)}건 | 리포트: {rp}")
        return

    target = args[0] if args else str(cfg.get("TARGET_FILE", "")).strip()
    if not target or not os.path.isfile(target):
        print(f"❌ 감사할 파일을 찾을 수 없습니다: {target}")
        sys.exit(1)

    res = audit_content_for_growth(target)
    summaries, _ = scan_all_topics()
    backlog = update_backlog(os.path.basename(target), res["totalScore"], res["grade"], res["findings"], summaries)
    rp = write_report(target, res["totalScore"], res["grade"], res["breakdown"], res["findings"], backlog, summaries)
    print(f"📈 [growth_pdca_loop] {os.path.basename(target)} → {res['totalScore']}점({res['grade']})")
    for k, v in res["breakdown"].items():
        print(f"  · {k}: {v}점")
    print(f"  · 신규/잔여 결함: {len(res['findings'])}건 | PDCA 리포트: {rp}")


if __name__ == "__main__":
    main()
