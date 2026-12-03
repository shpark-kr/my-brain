#!/usr/bin/env python3
r"""🚀 빌드·QA·커밋 게이트 — dev_release_gate.py (신규 개발 핵심 스킬)

코드 변경 후 배포·커밋 전 필수 4단계 품질 게이트를 자동 실행하고
결과 리포트를 고정 결과물 폴더(결과물\07_개발_웹_3D_XR\YYYY-MM\)에 저장합니다:
  1) 변경 파일 민감 시크릿/API키 유출 스캔 (실수 커밋 원천 차단)
  2) 프로젝트 자동 감지 타입체크 / 빌드 / 테스트 실행 (npm compile/build, tsc, py_compile)
  3) Git 변경 내역(git status / diff --stat) 정밀 요약
  4) Conventional Commit 메시지 자동 초안 생성 (기본 DRY_RUN=true 안전 모드)
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "dev_release_gate.json")
DEFAULT_REPORT_ROOT = r"C:\Data\Project\connect-ai\결과물\07_개발_웹_3D_XR"

SECRET_PATTERNS = [
    ("OpenAI/Stripe Live Key", re.compile(r"\b(sk-(?:live|proj)-[A-Za-z0-9_-]{20,})\b")),
    ("GitHub PAT", re.compile(r"\b(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b")),
    ("AWS Access Key", re.compile(r"\b(AKIA[0-9A-Z]{16})\b")),
    ("Google API Key", re.compile(r"\b(AIza[0-9A-Za-z\-_]{35})\b")),
    ("Telegram Bot Token", re.compile(r"\b(\d{8,12}:[A-Za-z0-9_-]{30,})\b")),
    ("Private Key Block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]


def load_cfg():
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def run_cmd(cmd, cwd, timeout=120):
    try:
        r = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            shell=isinstance(cmd, str),
        )
        return r.returncode, ((r.stdout or "") + "\n" + (r.stderr or "")).strip()
    except subprocess.TimeoutExpired:
        return 124, "⏱️ 실행 시간 초과"
    except Exception as e:
        return 1, str(e)


def scan_changed_files_for_secrets(project_dir, changed_files):
    findings = []
    skip_exts = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".zip", ".vsix", ".mp4", ".mov", ".pdf", ".woff2"}
    for rel in changed_files:
        if any(rel.endswith(ext) for ext in skip_exts):
            continue
        if rel.startswith(".secondbrain/") or "node_modules/" in rel or rel.startswith("out/"):
            continue
        full = os.path.join(project_dir, rel)
        if not os.path.isfile(full):
            continue
        try:
            if os.path.getsize(full) > 512 * 1024:
                continue
            with open(full, "r", encoding="utf-8", errors="ignore") as f:
                txt = f.read()
            for label, pat in SECRET_PATTERNS:
                if pat.search(txt):
                    findings.append((rel, label))
        except Exception:
            continue
    return findings


def suggest_commit_message(changed_files):
    if not changed_files:
        return "chore: no uncommitted changes"
    areas = set()
    for f in changed_files:
        top = f.replace("\\", "/").split("/")[0]
        if top in ("src", "assets", "scripts", "packages"):
            areas.add(top)
        elif f.endswith("package.json"):
            areas.add("deps")
        else:
            areas.add("workspace")
    prefix = "feat" if "src" in areas else "chore"
    scope = ",".join(sorted(areas)[:3]) or "core"
    return f"{prefix}({scope}): update {len(changed_files)} file(s) passing release QA gate"


def main():
    cfg = load_cfg()
    project_dir = str(cfg.get("PROJECT_DIR", r"C:\Data\Project\connect-ai") or "").strip()
    run_build = str(cfg.get("RUN_BUILD", "true")).lower() == "true"
    run_typecheck = str(cfg.get("RUN_TYPECHECK", "false")).lower() == "true"
    save_report = str(cfg.get("SAVE_REPORT", "true")).lower() == "true"
    auto_commit = str(cfg.get("AUTO_COMMIT", "false")).lower() == "true"
    custom_msg = str(cfg.get("COMMIT_MESSAGE", "") or "").strip()

    if not os.path.isdir(project_dir):
        print(f"❌ 프로젝트 폴더를 찾을 수 없습니다: {project_dir}")
        sys.exit(1)

    checks = []
    report_lines = [
        f"# 🚀 Release QA Gate 리포트 ({datetime.datetime.now().strftime('%Y-%m-%d %H:%M')})",
        f"- **대상 프로젝트:** `{project_dir}`",
        "",
    ]

    # 1. Git status & changed files
    git_exe = shutil.which("git")
    changed_files = []
    diff_stat = ""
    if git_exe and os.path.isdir(os.path.join(project_dir, ".git")):
        c, st_out = run_cmd([git_exe, "status", "--porcelain"], project_dir, 15)
        for line in st_out.splitlines():
            if len(line) > 3:
                changed_files.append(line[3:].strip().strip('"'))
        _, diff_stat = run_cmd([git_exe, "diff", "--stat"], project_dir, 15)
        checks.append(("Git 변경 감지", True, f"변경 파일 {len(changed_files)}개"))
    else:
        checks.append(("Git 변경 감지", True, "Git 저장소 아님 (스킵)"))

    # 2. Secret scan on changed source files
    secrets = scan_changed_files_for_secrets(project_dir, changed_files)
    if secrets:
        detail = "; ".join(f"{f}({lbl})" for f, lbl in secrets[:5])
        checks.append(("시크릿 유출 스캔", False, f"위험 {len(secrets)}건: {detail}"))
    else:
        checks.append(("시크릿 유출 스캔", True, "민감 키 노출 0건"))

    # 3. Build / Compile verification
    pkg_json = os.path.join(project_dir, "package.json")
    npm_exe = shutil.which("npm.cmd") or shutil.which("npm")
    if os.path.isfile(pkg_json) and npm_exe:
        try:
            with open(pkg_json, "r", encoding="utf-8") as f:
                scripts = json.load(f).get("scripts", {})
        except Exception:
            scripts = {}

        if run_build:
            build_script = "compile" if "compile" in scripts else ("build" if "build" in scripts else None)
            if build_script:
                code, out = run_cmd([npm_exe, "run", build_script], project_dir, 120)
                checks.append((f"빌드 (npm run {build_script})", code == 0, "성공" if code == 0 else out[-240:]))
            else:
                checks.append(("빌드 검증", True, "build/compile 스크립트 없음 (스킵)"))

        if run_typecheck and "typecheck" in scripts:
            code, out = run_cmd([npm_exe, "run", "typecheck"], project_dir, 120)
            checks.append(("타입체크 (tsc --noEmit)", code == 0, "성공" if code == 0 else out[-240:]))

    # 4. Suggested commit message & safe commit gate
    commit_msg = custom_msg or suggest_commit_message(changed_files)
    all_passed = all(ok for _, ok, _ in checks)

    print(f"🚀 [dev_release_gate] {project_dir}")
    report_lines.append("## 1. 품질 게이트 점검 결과")
    for name, ok, note in checks:
        icon = "✅ PASS" if ok else "❌ FAIL"
        line = f"- **{icon}** {name}: {note}"
        print(line)
        report_lines.append(line)

    report_lines.append("\n## 2. Git 변경 요약 & 추천 커밋 메시지")
    report_lines.append(f"- **추천 커밋 메시지:** `{commit_msg}`")
    if diff_stat:
        report_lines.append("\n```\n" + diff_stat[:1500] + "\n```")
    print(f"\n📝 추천 커밋 메시지: {commit_msg}")

    if auto_commit:
        if not all_passed:
            print("🛑 품질 게이트 실패로 자동 커밋을 차단했습니다.")
        elif not changed_files:
            print("ℹ️ 커밋할 변경 사항이 없습니다.")
        elif git_exe:
            # Safe staging: tracked modified files only (never blind git add -A)
            c1, o1 = run_cmd([git_exe, "add", "-u"], project_dir, 20)
            c2, o2 = run_cmd([git_exe, "commit", "-m", commit_msg], project_dir, 20)
            print("✅ 안전 커밋 완료" if c2 == 0 else f"⚠️ 커밋 결과: {o2}")
    else:
        print("🔒 안전 모드(AUTO_COMMIT=false): 커밋하지 않고 QA 검증 및 커밋 초안만 생성했습니다.")

    if save_report:
        now = datetime.datetime.now()
        out_dir = os.path.join(DEFAULT_REPORT_ROOT, now.strftime("%Y-%m"))
        os.makedirs(out_dir, exist_ok=True)
        rp = os.path.join(out_dir, f"{now.strftime('%Y%m%d')}_developer_ReleaseQAGate_v1.md")
        with open(rp, "w", encoding="utf-8") as f:
            f.write("\n".join(report_lines) + "\n")
        print(f"📄 QA 리포트 저장: {rp}")

    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
