#!/usr/bin/env python3
"""🛠️ 스택·결제·DB 설계 — dev_architect.py (dev_setup + dev_compare 통합)
판매 유형·예산·호스팅 조건별 맞춤 아키텍처 추천 및 22종 DB / 8종 스토리지 / 결제사 비교 카드를 조회합니다.
"""
import json, os, shlex, shutil, subprocess, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "dev_architect.json")
CLI_CANDIDATES = [
    r"C:\Data\Project\connect-ai\packages\agents\connect-ai-developer\bin\cli.mjs",
    r"D:\Data\Project\connect-ai-One\packages\agents\connect-ai-developer\bin\cli.mjs",
]

def load_cfg():
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def find_cli():
    for c in CLI_CANDIDATES:
        if os.path.isfile(c):
            return c
    return None

def main():
    node = shutil.which("node")
    cli = find_cli()
    if not node or not cli:
        print("❌ Node.js 또는 connect-ai-developer CLI를 찾을 수 없습니다.")
        sys.exit(1)

    cfg = load_cfg()
    mode = str(cfg.get("MODE", "setup") or "setup").strip()
    extra = str(cfg.get("EXTRA_ARGS", "") or "").strip()

    if len(sys.argv) > 1:
        args = sys.argv[1:]
    elif mode == "compare_payments":
        args = ["compare", "payments"]
    elif mode == "compare_storage":
        args = ["compare", "storage", "--all"]
    else:
        args = ["setup"]
        for flag, key in [("--sell", "SELL_TYPE"), ("--buyers", "BUYERS"), ("--budget", "BUDGET"), ("--runs", "RUNS_ON")]:
            v = str(cfg.get(key, "") or "").strip()
            if v:
                args.extend([flag, v])

    if extra:
        try:
            args.extend(shlex.split(extra))
        except Exception:
            args.extend(extra.split())

    env = os.environ.copy()
    env["FORCE_COLOR"] = "0"
    env["NO_COLOR"] = "1"
    print(f"▶ dev_architect ({mode}): {' '.join(args)}")
    r = subprocess.run([node, cli] + args, cwd=r"C:\Data\Project\connect-ai\결과물\07_개발_웹_3D_XR\developer", env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.stdout:
        print(r.stdout.strip())
    if r.stderr:
        print(r.stderr.strip(), file=sys.stderr)
    sys.exit(r.returncode)

if __name__ == "__main__":
    main()
