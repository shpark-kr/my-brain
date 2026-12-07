#!/usr/bin/env python3
r"""🖼️ 실물 에디토리얼 이미지·데이터 차트 자동 생성기 — img_card_render.py

ComfyUI나 유료 API 없이도 Pillow + matplotlib + 한글 시스템 폰트(맑은 고딕)로
실제 고해상도 PNG 에셋 4종을 즉시 생성합니다 (아이콘 남발 0, 타이포그래피·데이터 중심):
  1) 01_blog_hero_16x9.png     (1280x720 — 블로그 대표 배너)
  2) 02_data_chart_16x9.png    (1280x720 — 4060 대사율·근육량 변화 2D 데이터 차트)
  3) 03_insta_carousel_4x5.png (1080x1350 — 인스타그램 캐러셀 카드)
  4) 04_x_summary_16x9.png     (1200x675 — X/스레드 와이드 요약 카드)
"""
import datetime
import json
import os
import re
import sys
import textwrap

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "img_card_render.json")
OUT_ROOT = r"C:\Data\Project\connect-ai\결과물\04_디자인_이미지_상품"

FONT_REGULAR_CANDIDATES = [
    r"C:\Windows\Fonts\malgun.ttf",
    r"C:\Windows\Fonts\NanumGothic.ttf",
    r"C:\Windows\Fonts\gulim.ttc",
]
FONT_BOLD_CANDIDATES = [
    r"C:\Windows\Fonts\malgunbd.ttf",
    r"C:\Windows\Fonts\NanumGothicBold.ttf",
    r"C:\Windows\Fonts\malgun.ttf",
]


def find_font(candidates):
    for p in candidates:
        if os.path.isfile(p):
            return p
    return None


FONT_REG = find_font(FONT_REGULAR_CANDIDATES)
FONT_BLD = find_font(FONT_BOLD_CANDIDATES)


def load_font(size, bold=False):
    fp = FONT_BLD if bold else FONT_REG
    if fp:
        try:
            return ImageFont.truetype(fp, size)
        except Exception:
            pass
    return ImageFont.load_default()


def wrap_korean(draw, text, font, max_width):
    lines = []
    for raw_line in text.split("\n"):
        words = raw_line.split(" ")
        cur = ""
        for w in words:
            cand = (cur + " " + w).strip() if cur else w
            bbox = draw.textbbox((0, 0), cand, font=font)
            if bbox[2] - bbox[0] <= max_width or not cur:
                cur = cand
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def render_blog_hero(out_path, eyebrow, title, subtitle, metrics):
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), "#F7F4EE")
    draw = ImageDraw.Draw(img)

    # Subtle architectural grid lines & left accent spine
    draw.rectangle([0, 0, 18, H], fill="#8E412E")
    draw.rectangle([18, 0, W, 8], fill="#1C2533")
    f_eye = load_font(22, bold=True)
    eye_txt = eyebrow[:28]
    eb = draw.textbbox((0, 0), eye_txt, font=f_eye)
    pill_w = max(210, (eb[2] - eb[0]) + 40)
    draw.rectangle([78, 72, 78 + pill_w, 114], fill="#1C2533")
    draw.text((98, 81), eye_txt, font=f_eye, fill="#F7F4EE")

    # Main editorial headline
    f_title = load_font(62, bold=True)
    y = 152
    for line in wrap_korean(draw, title, f_title, W - 180)[:3]:
        draw.text((78, y), line, font=f_title, fill="#161D27")
        y += 84

    # Subtitle
    f_sub = load_font(30, bold=False)
    y += 14
    for line in wrap_korean(draw, subtitle, f_sub, W - 200)[:2]:
        draw.text((78, y), line, font=f_sub, fill="#4B5563")
        y += 44

    # Divider line
    draw.line([(78, 470), (W - 78, 470)], fill="#D8D2C7", width=2)

    # 3 concrete stat cards (typography-first, 0 icons)
    card_w = (W - 78 * 2 - 36) // 3
    for i, (num, label) in enumerate(metrics[:3]):
        x0 = 78 + i * (card_w + 18)
        y0 = 502
        draw.rounded_rectangle([x0, y0, x0 + card_w, y0 + 156], radius=10, fill="#FFFFFF", outline="#DDD6CA", width=2)
        draw.rectangle([x0, y0, x0 + card_w, y0 + 6], fill="#8E412E" if i == 0 else "#1C2533")
        draw.text((x0 + 24, y0 + 26), num, font=load_font(40, bold=True), fill="#8E412E" if i == 0 else "#161D27")
        draw.text((x0 + 24, y0 + 92), label, font=load_font(22, bold=False), fill="#4B5563")

    img.save(out_path, "PNG", optimize=True)


def render_data_chart(out_path, chart_title, chart_subtitle):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib import font_manager

        if FONT_REG:
            font_manager.fontManager.addfont(FONT_REG)
            prop = font_manager.FontProperties(fname=FONT_REG)
            plt.rcParams["font.family"] = prop.get_name()
        plt.rcParams["axes.unicode_minus"] = False

        fig, ax = plt.subplots(figsize=(12.8, 7.2), dpi=100)
        fig.patch.set_facecolor("#FAF8F4")
        ax.set_facecolor("#FFFFFF")

        ages = ["30대", "40대 초반", "40대 후반", "50대 초반", "50대 후반", "60대"]
        x = list(range(len(ages)))
        unmanaged = [100, 95, 89, 82, 75, 68]
        managed = [100, 99, 97, 95, 93, 91]

        ax.plot(x, unmanaged, color="#B23A2B", linewidth=3.5, marker="o", markersize=9, label="비관리군 (탄수화물 위주 · 근력 미실천)")
        ax.plot(x, managed, color="#1D4E56", linewidth=3.5, marker="s", markersize=9, label="관리군 (단백질 1.0~1.2g/kg · 주 3회 근력)")
        ax.fill_between(x, unmanaged, managed, color="#E7DDD0", alpha=0.45)

        for xi, (u, m) in enumerate(zip(unmanaged, managed)):
            ax.annotate(f"{u}%", (xi, u), textcoords="offset points", xytext=(0, -22), ha="center", fontsize=12, fontweight="bold", color="#9A2D20")
            ax.annotate(f"{m}%", (xi, m), textcoords="offset points", xytext=(0, 12), ha="center", fontsize=12, fontweight="bold", color="#1D4E56")

        ax.annotate(
            "60대 기준 대사 효율 격차 +23%p",
            xy=(4.96, 80.5), xytext=(2.85, 84.5),
            fontsize=13, fontweight="bold", color="#161D27",
            bbox=dict(boxstyle="round,pad=0.5", facecolor="#FFF4E6", edgecolor="#C57B3F", lw=1.5),
            arrowprops=dict(arrowstyle="->", color="#8E412E", lw=1.8),
        )

        ax.set_xticks(x)
        ax.set_xticklabels(ages, fontsize=13, color="#242C37")
        ax.set_ylim(58, 108)
        ax.set_ylabel("기초대사 · 근육 활성 지수 (30대=100 기준)", fontsize=12, color="#374151")
        ax.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#94A3B8")
        ax.spines["bottom"].set_color("#94A3B8")
        ax.legend(loc="lower left", frameon=True, facecolor="#FAF8F4", edgecolor="#D6CFC4", fontsize=12)

        fig.suptitle(chart_title, x=0.06, y=0.95, ha="left", fontsize=21, fontweight="bold", color="#161D27")
        ax.set_title(chart_subtitle, loc="left", fontsize=13, color="#4B5563", pad=14)
        fig.text(0.06, 0.025, "기준: 40대 이후 비관리 시 연간 근육량 약 1% 내외 감소 경향을 시각화한 교육용 참고 모델 (온현 웰에이징 연구 노트)", fontsize=10, color="#6B7280")
        plt.tight_layout(rect=[0.04, 0.05, 0.98, 0.90])
        fig.savefig(out_path, dpi=100)
        plt.close(fig)
        return
    except Exception as e:
        print(f"ℹ️ matplotlib fallback to Pillow chart: {e}")

    # Clean Pillow fallback
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), "#FAF8F4")
    draw = ImageDraw.Draw(img)
    draw.text((70, 50), chart_title, font=load_font(40, bold=True), fill="#161D27")
    draw.text((70, 110), chart_subtitle, font=load_font(24), fill="#4B5563")
    draw.rectangle([70, 180, W - 70, 620], fill="#FFFFFF", outline="#D6CFC4", width=2)
    img.save(out_path, "PNG", optimize=True)


def render_insta_card(out_path, series_label, headline, bullets, footer_note):
    W, H = 1080, 1350
    img = Image.new("RGB", (W, H), "#F6F3EC")
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, W, 16], fill="#8E412E")
    draw.text((84, 78), series_label, font=load_font(28, bold=True), fill="#8E412E")
    draw.line([(84, 132), (240, 132)], fill="#8E412E", width=4)

    f_head = load_font(66, bold=True)
    y = 176
    for line in wrap_korean(draw, headline, f_head, W - 168)[:3]:
        draw.text((84, y), line, font=f_head, fill="#161D27")
        y += 92

    # Clean typographic checklist cards
    y = max(y + 44, 520)
    for idx, (b_title, b_desc) in enumerate(bullets[:3], 1):
        draw.rounded_rectangle([84, y, W - 84, y + 188], radius=14, fill="#FFFFFF", outline="#DDD6CA", width=2)
        draw.text((118, y + 28), f"0{idx}", font=load_font(44, bold=True), fill="#8E412E")
        draw.text((204, y + 34), b_title, font=load_font(34, bold=True), fill="#161D27")
        sub_lines = wrap_korean(draw, b_desc, load_font(26), W - 310)[:2]
        sy = y + 92
        for sl in sub_lines:
            draw.text((204, sy), sl, font=load_font(26), fill="#4B5563")
            sy += 38
        y += 216

    # Calm footer bar
    draw.rectangle([0, H - 110, W, H], fill="#1C2533")
    draw.text((84, H - 72), footer_note, font=load_font(26, bold=False), fill="#F3EFE7")
    img.save(out_path, "PNG", optimize=True)


def render_x_card(out_path, eyebrow, headline, points):
    W, H = 1200, 675
    img = Image.new("RGB", (W, H), "#161E29")
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, 14, H], fill="#D48C56")
    draw.text((76, 58), eyebrow, font=load_font(24, bold=True), fill="#D48C56")

    f_h = load_font(52, bold=True)
    y = 114
    for line in wrap_korean(draw, headline, f_h, W - 152)[:2]:
        draw.text((76, y), line, font=f_h, fill="#F8FAFC")
        y += 72

    draw.line([(76, y + 18), (W - 76, y + 18)], fill="#2D3A4B", width=2)
    y += 48

    for idx, pt in enumerate(points[:3], 1):
        draw.text((76, y), f"0{idx}", font=load_font(30, bold=True), fill="#D48C56")
        draw.text((140, y), pt, font=load_font(30, bold=False), fill="#E2E8F0")
        y += 66

    draw.text((76, H - 64), "온현 4060 웰에이징 실전 노트  |  타이포그래피 요약 카드", font=load_font(20), fill="#94A3B8")
    img.save(out_path, "PNG", optimize=True)


def main():
    cfg = {}
    if os.path.isfile(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
        except Exception:
            pass

    topic = sys.argv[1] if len(sys.argv) > 1 else str(cfg.get("TOPIC", "4060 신진대사 효율 저하와 근육 관리")).strip()
    slug = sys.argv[2] if len(sys.argv) > 2 else str(cfg.get("SLUG", "4060_metabolism_series01")).strip()
    slug = re.sub(r"[^가-힣A-Za-z0-9_-]+", "_", slug).strip("_") or "editorial_pack"

    now = datetime.datetime.now()
    ym = now.strftime("%Y-%m")
    ymd = now.strftime("%Y%m%d")
    out_dir = os.path.join(OUT_ROOT, ym, f"{ymd}_image_{slug}")
    os.makedirs(out_dir, exist_ok=True)

    f_hero = os.path.join(out_dir, "01_blog_hero_16x9.png")
    f_chart = os.path.join(out_dir, "02_data_chart_16x9.png")
    f_insta = os.path.join(out_dir, "03_insta_carousel_4x5.png")
    f_x = os.path.join(out_dir, "04_x_summary_16x9.png")

    render_blog_hero(
        f_hero,
        eyebrow="ONHYUN SERIES 01 / 05",
        title=f"{topic},\n나이 탓이 아니라 기준의 문제입니다",
        subtitle="40대 이후 매년 줄어드는 근육과 기초대사 효율을 지키는 3가지 현실 기준",
        metrics=[
            ("1.0~1.2g/kg", "체중당 하루 단백질 기준"),
            ("주 3회 · 30분", "관절 부담 없는 근력 루틴"),
            ("식후 15분", "혈당 스파이크 완화 걷기"),
        ],
    )
    render_data_chart(
        f_chart,
        chart_title="연령대별 기초대사 · 근육 활성 지수 비교 (관리군 vs 비관리군)",
        chart_subtitle="40대 이후 식단과 근력 기준을 지켰을 때의 대사 효율 유지 추이",
    )
    render_insta_card(
        f_insta,
        series_label="온현 4060 대사 회복 시리즈 1편",
        headline="적게 먹는데도 피곤하고\n살이 안 빠지는 진짜 이유",
        bullets=[
            ("체중당 단백질 1~1.2g", "한 끼에 몰아 먹지 말고 세 끼 25g씩 나눠 드세요."),
            ("주 3회 하체 · 코어 근력", "매일 무리하면 관절 염증만 쌓입니다. 회복일이 필수입니다."),
            ("식후 15분 가벼운 산책", "숨 차지 않는 속도로 걸어도 혈당 급상승이 확 줄어듭니다."),
        ],
        footer_note="온현 실전 가이드  |  필요할 때 꺼내 보시게 저장해 두세요",
    )
    render_x_card(
        f_x,
        eyebrow="4060 METABOLISM CHECKLIST",
        headline="나잇살과 만성 피로, 의지 문제가 아니라 대사 기준입니다",
        points=[
            "단백질: 체중 1kg당 1.0~1.2g (끼니별 25g 분배)",
            "근력운동: 매일 말고 월·수·금 주 3회 + 충분한 회복",
            "혈당관리: 채소→단백질→밥 순서 + 식후 15분 걷기",
        ],
    )

    manifest = {
        "topic": topic,
        "slug": slug,
        "createdAt": now.isoformat(),
        "outDir": out_dir,
        "files": {
            "blog_hero": f_hero,
            "data_chart": f_chart,
            "insta_carousel": f_insta,
            "x_summary": f_x,
        },
    }
    manifest_path = os.path.join(out_dir, "images_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"🖼️ [img_card_render] 실물 PNG 4종 생성 완료 ({out_dir})")
    for k, fp in manifest["files"].items():
        sz = os.path.getsize(fp) if os.path.isfile(fp) else 0
        print(f"  ✅ {k:15s} -> {fp} ({sz:,} bytes)")
    print(f"  📄 manifest        -> {manifest_path}")


if __name__ == "__main__":
    main()
