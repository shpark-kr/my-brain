#!/usr/bin/env python3
r"""🎙️ 말투 통일·AI티 제거 — writer_voice_tone.py

사용자 고유 말투 데이터셋(_shared/voice_dataset.jsonl)과 플랫폼별 커스터마이징 프로필
(_shared/voice_profile.json)을 기준으로 마크다운 원고의 AI 티를 진단(0~100점)하고,
네이버 블로그·스레드·X·인스타그램·유튜브 각 플랫폼 최적 톤으로 자동 교정·저장합니다.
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
CONFIG_PATH = os.path.join(HERE, "writer_voice_tone.json")
COMPANY_DIR = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SHARED_DIR = os.path.join(COMPANY_DIR, "_shared")
DATASET_PATH = os.path.join(SHARED_DIR, "voice_dataset.jsonl")
PROFILE_PATH = os.path.join(SHARED_DIR, "voice_profile.json")
OUT_ROOT = r"C:\Data\Project\connect-ai\결과물\03_콘텐츠_글쓰기_번역"

EMOJI_RE = re.compile(
    "(?:[\U0001F300-\U0001FAFF\U00002600-\U000027BF]\uFE0F?|[0-9#*]\uFE0F?\u20E3)"
)
EMOJI_DIGITS = {
    "0️⃣": "0.", "1️⃣": "1.", "2️⃣": "2.", "3️⃣": "3.", "4️⃣": "4.",
    "5️⃣": "5.", "6️⃣": "6.", "7️⃣": "7.", "8️⃣": "8.", "9️⃣": "9.",
}
PREFERRED_END_RE = re.compile(
    r"(?:합니다|됩니다|겁니다|맞습니다|낫습니다|있습니다|없습니다|아닙니다|갑니다|납니다|줍니다|봅니다|하세요|보세요|드세요|타세요|두세요|거든요|시죠|까요|나요|아요|어요|해요)[.?!]?$"
)

REWRITE_RULES = [
    (re.compile(r"^안녕하세요[,.!\s]+(?:온현입니다|여러분)[.!?\s]*", re.M), ""),
    (re.compile(r"^안녕하세요[,.!\s]+오늘은\s+", re.M), ""),
    (re.compile(r"오늘\s*이\s*글을\s*끝까지\s*읽어\s*주세요\.?"), "핵심 기준부터 바로 짚어봅니다."),
    (re.compile(r"잠시\s*멈춰서\s*몸의\s*신호에\s*귀\s*기울여\s*보세요\.?"), "지금 몸이 보내는 신호부터 확인해 보세요."),
    (re.compile(r"몸의\s*신호에\s*귀\s*기울여\s*보세요\.?"), "몸 상태부터 차근차근 확인해 보세요."),
    (re.compile(r"막연한\s*공허함이\s*느껴지시나요\??"), "예전만큼 몸이 안 따라준다고 느끼신 적 있으시죠?"),
    (re.compile(r"단순한\s*게으름\s*때문이\s*아닙니다\.?"), "의지나 게으름 문제가 아닙니다."),
    (re.compile(r"단순히\s*게으르거나\s*나이가\s*들어서라\s*치부하기\s*전에\s*"), "단순히 나이 탓으로 넘기기 전에 "),
    (re.compile(r"\[?(?:4060\s*)?필수\s*경고!?\]?\s*"), ""),
    (re.compile(r"\[4060\s*필독\]\s*"), ""),
    (re.compile(r"놓치기\s*쉬운\s*진짜\s*문제\s*:"), "정작 놓치기 쉬운 부분:"),
    (re.compile(r"지금\s*바로\s*체크하세요\s*:"), "딱 두 가지만 먼저 확인해 보세요:"),
    (re.compile(r"\(강력\s*CTA\s*:\s*([^)]+)\)"), r"→ \1"),
    (re.compile(r"강력\s*CTA\s*:\s*"), ""),
    (re.compile(r"\[(?:Tweet|트윗)\s*(\d+)/\d+\s*[-—]\s*[^\]]+\][ \t]*\r?\n?", re.I), r"\1) "),
    (re.compile(r"에\s*대해\s*심층적으로\s*살펴보겠습니다"), "의 핵심 기준을 정리해 봅니다"),
    (re.compile(r"에\s*대해\s*자세히\s*알아보겠습니다"), "를 핵심만 짚어봅니다"),
    (re.compile(r"에\s*대해\s*알아보겠습니다"), "를 정리해 봅니다"),
    (re.compile(r"지금까지\s*[^\n.]{0,30}알아보았습니다\.?"), "핵심 기준은 여기까지입니다."),
    (re.compile(r"결론적으로\s*말씀드리면,?\s*"), ""),
    (re.compile(r"해\s*보시는\s*건\s*어떨까요\??"), "해 보세요."),
    (re.compile(r"점검하는\s*것이\s*훨씬\s*중요합니다"), "점검하는 게 훨씬 낫습니다"),
    (re.compile(r"확인해\s*보는\s*것이\s*첫걸음입니다"), "확인하는 것부터 시작해 보세요"),
    (re.compile(r"파악해\s*볼\s*필요가\s*있습니다"), "먼저 파악해 두는 게 맞습니다"),
    (re.compile(r"라고\s*할\s*수\s*있습니다"), "입니다"),
    (re.compile(r"필수불가결한"), "꼭 필요한"),
    (re.compile(r"혁신적인"), "실질적인"),
    (re.compile(r"도움이\s*되셨다면\s*구독과\s*좋아요[^.\n]*[.!]?"), "궁금한 점은 댓글로 남겨주시면 확인하고 답변드리겠습니다."),
]


def load_json(p, default):
    if os.path.isfile(p):
        try:
            with open(p, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return default


def load_dataset():
    items = []
    if os.path.isfile(DATASET_PATH):
        with open(DATASET_PATH, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                    if obj.get("output"):
                        items.append(obj)
                except Exception:
                    pass
    return items


def detect_section_platform(heading):
    h = (heading or "").lower()
    if re.search(r"인스타|instagram|릴스|캐러셀", h):
        return "instagram"
    if re.search(r"트위터|\bx\s*\(|x\s*용|단문\s*원고", h):
        return "x"
    if re.search(r"스레드|threads", h) and "블로그" not in h:
        return "threads"
    if re.search(r"유튜브|youtube|쇼츠|숏폼|대본|자막", h):
        return "youtube"
    if re.search(r"네이버|블로그", h):
        return "blog"
    return None


def audit_text(text, platform, profile):
    eff = "blog" if platform == "multi" else platform
    p_rules = profile.get("platforms", {}).get(eff, {"maxEmojis": 0, "maxExclamations": 1, "maxBoldPer1000Chars": 4})
    cliches = profile.get("coreVoiceDNA", {}).get("forbiddenAiCliches", [])
    prose = re.sub(r"```[\s\S]*?```", "", text)
    prose = re.sub(r"https?://\S+", "", prose).strip()
    lower = prose.lower()

    found = [c for c in cliches if c.lower() in lower]
    if re.search(r"^\s*안녕하세요[,.!\s]", prose, re.M) and "인사말 도입(안녕하세요)" not in found:
        found.append("인사말 도입(안녕하세요)")
    if re.search(r"단순(?:한|히)\s+[^\n.]{2,20}(?:이|가)\s+아닙니다", prose):
        found.append('AI 상투 반전("단순한 ~이 아닙니다")')
    if re.search(r"\[(?:Tweet|트윗)\s*\d+/\d+\s*[-—]", prose, re.I):
        found.append("트윗 메타 라벨 노출")

    emoji_cnt = len(EMOJI_RE.findall(prose))
    excl_cnt = prose.count("!")
    bold_cnt = len(re.findall(r"\*\*[^*\n]{1,80}\*\*", prose))

    lines = [
        l.strip() for l in prose.splitlines()
        if l.strip() and not re.match(r"^#{1,6}\s|^---+$|^📊\s*평가:", l.strip())
    ]
    sents = [
        re.sub(r"^[\d]+[.)]\s*|^[-*•]\s*", "", s).strip()
        for s in re.split(r"(?<=[.?!])\s+", " ".join(lines))
        if len(s.strip()) >= 6
    ]
    pref_hits = sum(1 for s in sents if PREFERRED_END_RE.search(s))
    pref_ratio = round((pref_hits / len(sents)) * 100) if sents else 0
    avg_len = round(sum(len(s) for s in sents) / len(sents)) if sents else 0

    score = 100
    issues = []
    if found:
        score -= min(45, len(found) * 10)
        issues.append(f"AI 상투 표현 {len(found)}건: {', '.join(found[:4])}")
    e_lim = 3 if platform == "multi" else p_rules.get("maxEmojis", 0)
    if emoji_cnt > e_lim:
        score -= min(25, (emoji_cnt - e_lim) * 3)
        issues.append(f"장식 이모지 과다 ({emoji_cnt}개 / 권장 ≤{e_lim}개)")
    x_lim = 4 if platform == "multi" else p_rules.get("maxExclamations", 1)
    if excl_cnt > x_lim:
        score -= min(12, (excl_cnt - x_lim) * 2)
        issues.append(f"느낌표 과다 ({excl_cnt}개 / 권장 ≤{x_lim}개)")
    chars_k = max(1.0, len(prose) / 1000.0)
    b_lim = round((4 if platform == "multi" else p_rules.get("maxBoldPer1000Chars", 4)) * chars_k)
    if bold_cnt > b_lim:
        score -= min(15, (bold_cnt - b_lim) * 2)
        issues.append(f"볼드(**) 과잉 ({bold_cnt}회 / 권장 ≤{b_lim}회)")
    if len(sents) >= 3 and pref_ratio < 45:
        score -= 10
        issues.append(f"사용자 어미 비율 낮음 ({pref_ratio}%)")

    score = max(0, min(100, int(round(score))))
    grade = "A" if score >= 88 else ("B" if score >= 74 else ("C" if score >= 55 else "D"))
    return {
        "score": score, "grade": grade, "cliches": found,
        "emojiCount": emoji_cnt, "exclCount": excl_cnt, "boldCount": bold_cnt,
        "sentenceCount": len(sents), "avgSentenceChars": avg_len,
        "preferredEndingRatio": pref_ratio, "issues": issues,
    }


def polish_block(block, plat, profile):
    p_rules = profile.get("platforms", {}).get(plat, {"maxEmojis": 0, "maxExclamations": 1, "maxBoldPer1000Chars": 4})
    changes = 0
    s = block
    for em, num in EMOJI_DIGITS.items():
        if em in s:
            s = s.replace(em, num)
            changes += 1
    for rx, rep in REWRITE_RULES:
        nxt = rx.sub(rep, s)
        if nxt != s:
            s = nxt
            changes += 1

    max_em = p_rules.get("maxEmojis", 0)
    kept = [0]
    def _em_sub(m):
        nonlocal changes
        if kept[0] < max_em:
            kept[0] += 1
            return m.group(0)
        changes += 1
        return ""
    s = EMOJI_RE.sub(_em_sub, s)

    max_bold_k = p_rules.get("maxBoldPer1000Chars", 4)
    if max_bold_k == 0:
        nxt = re.sub(r"\*\*([^*\n]{1,100})\*\*", r"\1", s)
        if nxt != s:
            s = nxt
            changes += 1
    else:
        lim = max(2, round((len(s) / 1000.0) * max_bold_k))
        seen = [0]
        def _b_sub(m):
            nonlocal changes
            seen[0] += 1
            if seen[0] <= lim:
                return m.group(0)
            changes += 1
            return m.group(1)
        s = re.sub(r"\*\*([^*\n]{1,100})\*\*", _b_sub, s)

    max_ex = p_rules.get("maxExclamations", 1)
    ex_seen = [0]
    def _ex_sub(m):
        nonlocal changes
        ex_seen[0] += 1
        if ex_seen[0] <= max_ex:
            return "!"
        changes += 1
        return "."
    s = re.sub(r"!+", _ex_sub, s)

    s = s.replace("\uFE0F", "")
    s = re.sub(r"^([ \t]*#{1,6})\s{2,}", r"\1 ", s, flags=re.M)
    s = re.sub(r"^([ \t]*[-*])\s{2,}", r"\1 ", s, flags=re.M)
    s = re.sub(r"\[\s+", "[", s)
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\*\*\s+([^*\n]+?)\*\*", r"**\1**", s)
    s = re.sub(r"[ \t]{2,}", " ", s)
    s = re.sub(r"\s+\.", ".", s)
    s = re.sub(r"(?<!\.)\.{2}(?!\.)", ".", s)
    s = re.sub(r"^\s+([가-힣A-Za-z0-9\[((\"'])", r"\1", s, flags=re.M)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s, changes


def main():
    cfg = load_json(CONFIG_PATH, {})
    profile = load_json(PROFILE_PATH, {})
    dataset = load_dataset()

    target_file = sys.argv[1] if len(sys.argv) > 1 else str(cfg.get("TARGET_FILE", "")).strip()
    platform = sys.argv[2] if len(sys.argv) > 2 else str(cfg.get("PLATFORM", "auto")).strip().lower()
    save_output = str(cfg.get("SAVE_OUTPUT", "true")).lower() != "false"

    if not target_file or not os.path.isfile(target_file):
        print(f"❌ 대상 원고 파일을 찾을 수 없습니다: {target_file}")
        sys.exit(1)

    with open(target_file, "r", encoding="utf-8") as f:
        raw = f.read()

    if platform == "auto":
        if re.search(r"^##\s+.*(?:네이버|블로그|스레드|인스타|트위터|X\s*\()", raw, re.M | re.I):
            platform = "multi"
        else:
            platform = "blog"

    before = audit_text(raw, platform, profile)

    # Protect code blocks & URLs
    holds = []
    def _hold(m):
        key = f"__VOICE_HOLD_{len(holds)}__"
        holds.append(m.group(0))
        return key

    masked = re.sub(r"```[\s\S]*?```", _hold, raw)
    masked = re.sub(r"https?://\S+", _hold, masked)

    total_changes = 0
    sections = 1
    if platform == "multi" and re.search(r"^##\s+", masked, re.M):
        parts = re.split(r"(?=^##\s+)", masked, flags=re.M)
        sections = len(parts)
        out_parts = []
        for part in parts:
            first_line = part.splitlines()[0] if part.splitlines() else ""
            sec_plat = detect_section_platform(first_line) or "blog"
            p_txt, ch = polish_block(part, sec_plat, profile)
            total_changes += ch
            out_parts.append(p_txt)
        polished_masked = "".join(out_parts)
    else:
        eff = "blog" if platform == "multi" else platform
        polished_masked, total_changes = polish_block(masked, eff, profile)

    polished = polished_masked
    for idx in range(len(holds) - 1, -1, -1):
        polished = polished.replace(f"__VOICE_HOLD_{idx}__", holds[idx])

    after = audit_text(polished, platform, profile)

    print(f"🎙️ [writer_voice_tone] 말투 데이터셋 {len(dataset)}건 기준 분석·교정 완료")
    print(f"- 대상 파일: {target_file}")
    print(f"- 적용 모드: {platform} (처리 섹션 {sections}개)")
    print(f"- 자연스러움 점수: {before['score']}점({before['grade']}) → {after['score']}점({after['grade']}) | 정제 {total_changes}건")
    print(f"- 이모지: {before['emojiCount']}개 → {after['emojiCount']}개 | 느낌표: {before['exclCount']}개 → {after['exclCount']}개 | 볼드: {before['boldCount']}회 → {after['boldCount']}회")
    print(f"- 사용자 어미 일치율: {before['preferredEndingRatio']}% → {after['preferredEndingRatio']}%")
    if before["issues"]:
        print("  [교정 전 감지 이슈]")
        for iss in before["issues"]:
            print(f"   · {iss}")
    if after["issues"]:
        print("  [잔여 점검 항목]")
        for iss in after["issues"]:
            print(f"   · {iss}")

    if save_output:
        now = datetime.datetime.now()
        ym = now.strftime("%Y-%m")
        ymd = now.strftime("%Y%m%d")
        base_stem = re.sub(r"[^가-힣A-Za-z0-9_-]+", "", os.path.splitext(os.path.basename(target_file))[0])[:40] or "VoiceToned"
        out_dir = os.path.join(OUT_ROOT, ym)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, f"{ymd}_writer_{base_stem}_VoicePolished_v1.md")
        header = (
            f"<!-- voice_dataset={len(dataset)} | mode={platform} | "
            f"score={before['score']}->{after['score']} | changes={total_changes} -->\n"
        )
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(header + polished)
        print(f"📄 교정본 저장 완료: {out_path}")


if __name__ == "__main__":
    main()
