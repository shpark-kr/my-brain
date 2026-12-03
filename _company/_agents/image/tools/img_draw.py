#!/usr/bin/env python3
"""🎨 플랫폼 맞춤 그림 — connect-ai-image CLI Bridge
Connect AI 에이전트(image) 스킬 실행기.
설정 파일(img_draw.json)의 파라미터를 읽어 Node.js 패키지 CLI를 실행합니다.
"""
import json
import os
import shlex
import shutil
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL_NAME = "img_draw"
PKG_NAME = "connect-ai-image"
BIN_REL = "bin/cli.mjs"
SUBCMD = json.loads("[\"draw\"]")
ARGS_SPEC = json.loads("[{\"type\":\"pos\",\"key\":\"PROMPT\",\"required\":true},{\"type\":\"opt\",\"flag\":\"--for\",\"key\":\"PLATFORMS\"},{\"type\":\"opt\",\"flag\":\"--style\",\"key\":\"STYLE\"},{\"type\":\"opt\",\"flag\":\"--engine\",\"key\":\"ENGINE\"},{\"type\":\"opt\",\"flag\":\"--out\",\"key\":\"OUT_DIR\"},{\"type\":\"opt\",\"flag\":\"--n\",\"key\":\"COUNT\"},{\"type\":\"extra\",\"key\":\"EXTRA_ARGS\"}]")
CWD_FROM_KEY = None
CONFIG_PATH = os.path.join(HERE, f"{TOOL_NAME}.json")

PROJECT_ROOT_CANDIDATES = [
    os.path.abspath(os.path.join(HERE, "..", "..", "..", "..")),
    r"D:\\Data\\Project\\connect-ai",
]

PKG_BASE_CANDIDATES = [
    os.path.join(r"D:\\Data\\Project\\connect-ai\\packages\\agents", PKG_NAME),
    os.path.join(r"D:\\Data\\Project\\connect-ai-One\\packages\\agents", PKG_NAME),
]


def find_project_root():
    for c in PROJECT_ROOT_CANDIDATES:
        if os.path.isdir(os.path.join(c, "packages", "agents")):
            return c
    return r"D:\\Data\\Project\\connect-ai"


def find_bin_path():
    for base in PKG_BASE_CANDIDATES:
        p = os.path.join(base, *BIN_REL.split("/"))
        if os.path.isfile(p):
            return base, p
    return None, None


def load_config():
    if not os.path.isfile(CONFIG_PATH):
        return {}
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception as e:
        print(f"⚠️ 설정 파일 읽기 실패 ({CONFIG_PATH}): {e}")
        return {}


def main():
    node_exe = shutil.which("node")
    if not node_exe:
        print("❌ Node.js가 PATH에 없습니다. Node.js(v20+)를 설치해 주세요.")
        sys.exit(1)

    pkg_dir, bin_path = find_bin_path()
    if not bin_path:
        print(f"❌ 패키지 CLI를 찾을 수 없습니다: {PKG_NAME}/{BIN_REL}")
        sys.exit(1)

    cfg = load_config()
    project_root = find_project_root()

    # Pass-through CLI args if invoked directly with arguments
    if len(sys.argv) > 1:
        cli_args = list(SUBCMD) + sys.argv[1:]
    else:
        cli_args = list(SUBCMD)
        missing_required = []
        for item in ARGS_SPEC:
            t = item.get("type")
            key = item.get("key", "")
            val = cfg.get(key, item.get("defaultVal", ""))
            val_str = str(val).strip() if val is not None else ""

            if item.get("required") and not val_str:
                missing_required.append(key)
                continue

            if t == "pos":
                if val_str:
                    cli_args.append(val_str)
            elif t == "opt":
                flag = item.get("flag", "")
                if item.get("isBool"):
                    if val_str.lower() in ("true", "1", "yes"):
                        cli_args.append(flag)
                elif val_str:
                    cli_args.extend([flag, val_str])
            elif t == "extra":
                if val_str:
                    try:
                        cli_args.extend(shlex.split(val_str))
                    except Exception:
                        cli_args.extend(val_str.split())

        if missing_required:
            print(f"ℹ️ [{TOOL_NAME}] 실행에 필요한 필수 설정값이 비어 있습니다: {', '.join(missing_required)}")
            print("💡 대시보드 스킬 카드에서 '⚙️ 설정'을 눌러 값을 입력하고 저장한 뒤 다시 실행해 주세요.")
            print("\n─── 패키지 CLI 도움말 ───")
            r = subprocess.run(
                [node_exe, bin_path, "--help"],
                cwd=pkg_dir,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            print((r.stdout or "") + (r.stderr or ""))
            sys.exit(0)

    run_cwd = project_root
    if CWD_FROM_KEY:
        raw_cwd = str(cfg.get(CWD_FROM_KEY, "") or "").strip()
        if raw_cwd:
            cand = raw_cwd if os.path.isabs(raw_cwd) else os.path.join(project_root, raw_cwd)
            if os.path.isdir(cand):
                run_cwd = cand
    else:
        ws_root = str(cfg.get("_workspaceRoot", "") or "").strip()
        if ws_root and os.path.isdir(ws_root):
            run_cwd = ws_root

    cmd = [node_exe, bin_path] + cli_args
    env = os.environ.copy()
    env["FORCE_COLOR"] = "0"
    env["NO_COLOR"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    if PKG_NAME == "connect-ai-marketer":
        env["CONNECT_AI_MARKETER_HOME"] = "C:/Data/Project/connect-ai/결과물/03_콘텐츠_글쓰기_번역/marketer"
        env["CONNECT_AI_BROWSER"] = "ego"

    print(f"▶ {PKG_NAME}: {' '.join(cli_args) if cli_args else '(default)'}")
    proc = subprocess.run(
        cmd,
        cwd=run_cwd,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    if out:
        print(out)
    if err:
        if "ERR_MODULE_NOT_FOUND" in err:
            print("\n⚠️ 해당 패키지의 npm 의존성 설치가 필요합니다:")
            print(f"   cd \"{pkg_dir}\" && npm install")
        print(err, file=sys.stderr)

    sys.exit(proc.returncode)


if __name__ == "__main__":
    main()
