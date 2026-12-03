#!/usr/bin/env python3
"""💬 자막(.srt/.vtt) 제작 — subtitle_generate.py

대본(.md/.txt) 또는 토킹헤드 영상(.mp4)을 바탕으로 4060 중장년층 가독성에 맞춘
표준 SRT / VTT 자막 파일과 검수 리포트를 고정 결과물 폴더
(C:\\Data\\Project\\connect-ai\\결과물\\05_영상_모션_사운드\\YYYY-MM\\)에 자동 생성합니다.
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
CONFIG_PATH = os.path.join(HERE, "vm_subtitle.json")
DEFAULT_OUT_ROOT = r"C:\Data\Project\connect-ai\결과물\05_영상_모션_사운드"


def load_config():
    if not os.path.isfile(CONFIG_PATH):
        return {}
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def clean_script_lines(raw_text: str):
    """마크다운 헤더·기호·주석을 정리하고 실제 발화 문장 단위로 분리."""
    lines = []
    for line in raw_text.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("```") or s.startswith("---") or s.startswith("<!--"):
            continue
        # Remove markdown syntax (#, *, >, -, links, inline code)
        s = re.sub(r"^#{1,6}\s+", "", s)
        s = re.sub(r"^[-*•>\d.)]+\s+", "", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        s = re.sub(r"[*_`~]", "", s).strip()
        if len(s) < 2:
            continue
        # Split long paragraphs into natural Korean/English sentences
        parts = re.split(r"(?<=[.!?。？！])\s+", s)
        for p in parts:
            p = p.strip()
            if p:
                lines.append(p)
    return lines


def wrap_subtitle_text(text: str, max_chars_per_line: int = 18, max_lines: int = 2):
    """4060 시인성 기준: 1줄 최대 18자, 최대 2줄로 자연스럽게 분할."""
    words = text.split()
    chunks = []
    cur_lines = []
    cur = ""

    def flush_line():
        nonlocal cur
        if cur:
            cur_lines.append(cur)
            cur = ""

    def flush_cue():
        nonlocal cur_lines
        if cur_lines:
            chunks.append("\n".join(cur_lines))
            cur_lines = []

    for w in words:
        cand = f"{cur} {w}".strip() if cur else w
        if len(cand) <= max_chars_per_line:
            cur = cand
        else:
            if cur:
                flush_line()
                if len(cur_lines) >= max_lines:
                    flush_cue()
            # Handle single long token
            while len(w) > max_chars_per_line:
                cur_lines.append(w[:max_chars_per_line])
                w = w[max_chars_per_line:]
                if len(cur_lines) >= max_lines:
                    flush_cue()
            cur = w

    flush_line()
    flush_cue()
    return chunks


def fmt_ts(sec: float, vtt: bool = False) -> str:
    ms_total = max(0, int(round(sec * 1000)))
    h = ms_total // 3600000
    m = (ms_total % 3600000) // 60000
    s = (ms_total % 60000) // 1000
    ms = ms_total % 1000
    sep = "." if vtt else ","
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


def build_cues(script_lines, chars_per_sec: float = 4.2, max_chars: int = 18, gap_sec: float = 0.12):
    cues = []
    t = 0.0
    for sentence in script_lines:
        blocks = wrap_subtitle_text(sentence, max_chars_per_line=max_chars, max_lines=2)
        for blk in blocks:
            visible_chars = len(re.sub(r"\s+", "", blk))
            dur = max(1.4, min(5.5, visible_chars / max(2.0, chars_per_sec) + 0.35))
            start = t
            end = t + dur
            cues.append((start, end, blk))
            t = end + gap_sec
    return cues


def main():
    cfg = load_config()
    src_path = (sys.argv[1] if len(sys.argv) > 1 else cfg.get("SCRIPT_PATH", "")).strip()
    topic = str(cfg.get("TOPIC_NAME", "웰에이징자막") or "웰에이징자막").strip()
    max_chars = int(cfg.get("MAX_CHARS_PER_LINE", 18) or 18)
    cps = float(cfg.get("CHARS_PER_SEC", 4.2) or 4.2)
    out_root = str(cfg.get("OUT_DIR", DEFAULT_OUT_ROOT) or DEFAULT_OUT_ROOT).strip()

    if not src_path or not os.path.isfile(src_path):
        print(f"❌ 대본 파일을 찾을 수 없습니다: {src_path}")
        print("💡 ⚙️ 도구 설정에서 SCRIPT_PATH(.md/.txt 대본 경로)를 확인해 주세요.")
        sys.exit(1)

    with open(src_path, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()

    lines = clean_script_lines(raw)
    if not lines:
        print("❌ 대본 파일에서 추출할 자막 문장이 없습니다.")
        sys.exit(1)

    cues = build_cues(lines, chars_per_sec=cps, max_chars=max_chars)
    now = datetime.datetime.now()
    ym = now.strftime("%Y-%m")
    ymd = now.strftime("%Y%m%d")
    safe_topic = re.sub(r'[\\/:*?"<>|\s]+', "_", topic).strip("_") or "subtitle"

    target_dir = os.path.join(out_root, ym)
    os.makedirs(target_dir, exist_ok=True)
    stem = f"{ymd}_videoMotion_{safe_topic}_v1"
    srt_path = os.path.join(target_dir, f"{stem}.srt")
    vtt_path = os.path.join(target_dir, f"{stem}.vtt")

    srt_blocks = []
    vtt_blocks = ["WEBVTT\n"]
    for idx, (st, ed, txt) in enumerate(cues, start=1):
        srt_blocks.append(f"{idx}\n{fmt_ts(st, False)} --> {fmt_ts(ed, False)}\n{txt}\n")
        vtt_blocks.append(f"{idx}\n{fmt_ts(st, True)} --> {fmt_ts(ed, True)}\n{txt}\n")

    with open(srt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(srt_blocks))
    with open(vtt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(vtt_blocks))

    total_sec = cues[-1][1] if cues else 0.0
    print(f"✅ 자막 생성 완료 ({len(cues)}개 큐 · 예상 길이 {total_sec:.1f}초)")
    print(f"  - 원본 대본: {src_path}")
    print(f"  - SRT 자막: {srt_path}")
    print(f"  - VTT 자막: {vtt_path}")
    print(f"  - 가독성 기준: 1줄 최대 {max_chars}자 / 2줄 이내 / 초당 {cps}음절")
    print("\n─── 미리보기 (처음 3개 큐) ───")
    for idx, (st, ed, txt) in enumerate(cues[:3], start=1):
        print(f"[{idx}] {fmt_ts(st)} --> {fmt_ts(ed)}\n{txt}")


if __name__ == "__main__":
    main()
