#!/usr/bin/env python3
"""🛡️ 보안·키·환경 통합진단 — dev_audit.py (dev_doctor + dev_keys + dev_check + dev_github 통합)
한 번의 실행으로 개발환경, .env 키 상태, 배포 전 보안 취약점, GitHub 브랜치/원격 상태를 종합 진단합니다.
"""
import json, os, shutil, subprocess, sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "dev_audit.json")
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

def run_sub(node, cli, args, cwd):
    env = os.environ.copy()
    env["FORCE_COLOR"] = "0"
    env["NO_COLOR"] = "1"
    r = subprocess.run([node, cli] + args, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = ((r.stdout or "") + "\n" + (r.stderr or "")).strip()
    return r.returncode, out

def main():
    node = shutil.which("node")
    cli = find_cli()
    if not node or not cli:
        print("❌ Node.js 또는 connect-ai-developer CLI를 찾을 수 없습니다.")
        sys.exit(1)

    cfg = load_cfg()
    proj_dir = str(cfg.get("PROJECT_DIR", r"C:\Data\Project\connect-ai\결과물\07_개발_웹_3D_XR\developer\my-shop") or "").strip()
    git_dir = str(cfg.get("GIT_DIR", r"C:\Data\Project\connect-ai") or "").strip()
    scope = str(cfg.get("SCOPE", "all") or "all").strip()

    if not os.path.isdir(proj_dir):
        proj_dir = r"C:\Data\Project\connect-ai"
    if not os.path.isdir(git_dir):
        git_dir = proj_dir

    steps = []
    if scope in ("all", "check"):
        steps.append(("1. 배포 전 보안 점검 (check)", ["check"], proj_dir))
    if scope in ("all", "keys"):
        steps.append(("2. 환경변수·결제 키 점검 (keys)", ["keys"], proj_dir))
    if scope in ("all", "github"):
        steps.append(("3. GitHub 저장소·브랜치 상태 (github status)", ["github", "status"], git_dir))
    if scope in ("all", "doctor"):
        steps.append(("4. 개발 도구 환경 진단 (doctor)", ["doctor"], proj_dir))

    any_fail = False
    for title, args, cwd in steps:
        code, out = run_sub(node, cli, args, cwd)
        badge = "✅ PASS" if code == 0 else f"⚠️ EXIT {code}"
        if code != 0:
            any_fail = True
        print(f"\n━━━ {title} [{badge}] ━━━")
        print(out[:1800])

    print("\n🏁 통합 진단 완료." + (" (주의 항목 위 로그 확인)" if any_fail else " (전 항목 정상)"))
    sys.exit(0)

if __name__ == "__main__":
    main()
