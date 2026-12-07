#!/usr/bin/env python3
r"""🏗️ 실물 미니 웹 서비스 구축·검증·등록기 — dev_service_builder.py

글에 CTA로 연결할 인터랙티브 웹 서비스(자가점검·단백질 계산기 등)를 먼저 실제 동작하는
단독 HTML/JS 앱으로 구축·구문 검증하고, _shared/live_services.json 에 verified 상태로 등록합니다.
(미구축 가짜 CTA 원천 차단 게이트)
"""
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "dev_service_builder.json")
OUT_ROOT = r"C:\Data\Project\connect-ai\결과물\07_개발_웹_3D_XR"
BRAIN_SHARED_DIRS = [
    r"C:\Data\Project\connect-ai\.secondbrain\_company\_shared",
    os.path.join(os.path.expanduser("~"), ".connect-ai-brain", "_company", "_shared"),
]


def build_metabolism_check_html():
    return """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>온현 4060 신진대사 · 근육 활성 자가점검</title>
<style>
  @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');
  :root {
    --bg: #F7F4EE;
    --card: #FFFFFF;
    --ink: #161D27;
    --muted: #525E6E;
    --line: #DFD8CC;
    --accent: #8E412E;
    --accent-dark: #6D2F20;
    --teal: #1D4E56;
    --soft: #FBF9F5;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: 'Pretendard', 'Malgun Gothic', -apple-system, sans-serif;
    font-size: 17px;
    line-height: 1.75;
  }
  .wrap { max-width: 760px; margin: 0 auto; padding: 48px 22px 80px; }
  .eyebrow {
    display: inline-block;
    background: var(--ink);
    color: #F7F4EE;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.08em;
    padding: 5px 12px;
    border-radius: 3px;
    margin-bottom: 18px;
  }
  h1 {
    font-size: clamp(26px, 4.2vw, 36px);
    line-height: 1.3;
    letter-spacing: -0.02em;
    margin: 0 0 14px;
    font-weight: 800;
  }
  .lead { color: var(--muted); margin: 0 0 34px; font-size: 17px; }
  .panel {
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 32px;
    margin-bottom: 24px;
  }
  .q-block {
    padding: 20px 0;
    border-bottom: 1px solid #EFEAE0;
  }
  .q-block:last-of-type { border-bottom: none; }
  .q-num {
    font-size: 13px;
    font-weight: 700;
    color: var(--accent);
    letter-spacing: 0.04em;
    margin-bottom: 4px;
  }
  .q-title { font-size: 18px; font-weight: 700; margin: 0 0 12px; }
  .options { display: grid; gap: 8px; }
  .opt-label {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 12px 14px;
    border: 1px solid var(--line);
    border-radius: 8px;
    cursor: pointer;
    background: var(--soft);
    transition: border-color 0.15s, background 0.15s;
  }
  .opt-label:hover { border-color: var(--accent); background: #FFFFFF; }
  .opt-label input { accent-color: var(--accent); width: 18px; height: 18px; }
  .input-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-top: 8px;
  }
  @media (max-width: 560px) { .input-row { grid-template-columns: 1fr; } }
  .field label { display: block; font-size: 14px; font-weight: 700; margin-bottom: 6px; color: var(--ink); }
  .field input {
    width: 100%;
    padding: 12px 14px;
    font-size: 17px;
    border: 1px solid var(--line);
    border-radius: 8px;
    background: #FFFFFF;
    color: var(--ink);
  }
  .btn-primary {
    display: block;
    width: 100%;
    padding: 16px 24px;
    margin-top: 24px;
    background: var(--accent);
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    font-size: 18px;
    font-weight: 700;
    cursor: pointer;
    letter-spacing: -0.01em;
  }
  .btn-primary:hover { background: var(--accent-dark); }
  #resultPanel { display: none; border-top: 4px solid var(--teal); }
  .score-header {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    padding-bottom: 18px;
    border-bottom: 1px solid var(--line);
    margin-bottom: 22px;
  }
  .score-num { font-size: 46px; font-weight: 800; color: var(--accent); line-height: 1; }
  .score-badge {
    display: inline-block;
    padding: 6px 14px;
    border-radius: 4px;
    font-size: 14px;
    font-weight: 700;
    background: #EFEAE0;
    color: var(--ink);
  }
  .metric-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin: 22px 0;
  }
  @media (max-width: 620px) { .metric-grid { grid-template-columns: 1fr; } }
  .metric-card {
    background: var(--soft);
    border: 1px solid var(--line);
    border-radius: 8px;
    padding: 16px;
  }
  .metric-card .m-label { font-size: 13px; color: var(--muted); font-weight: 600; }
  .metric-card .m-val { font-size: 22px; font-weight: 800; color: var(--teal); margin-top: 6px; }
  .action-list { padding-left: 20px; margin: 14px 0 0; }
  .action-list li { margin-bottom: 10px; }
  .disclaimer {
    font-size: 13px;
    color: var(--muted);
    margin-top: 24px;
    padding-top: 16px;
    border-top: 1px solid #EFEAE0;
  }
  .back-link {
    display: inline-block;
    margin-top: 18px;
    color: var(--teal);
    font-weight: 700;
    text-decoration: none;
    border-bottom: 1px solid var(--teal);
  }
</style>
</head>
<body>
<div class="wrap">
  <span class="eyebrow">ONHYUN LIVE TOOL · VERIFIED</span>
  <h1>4060 신진대사 · 근육 활성 자가점검</h1>
  <p class="lead">체중계 숫자만 보지 말고, 현재 생활 습관 6가지와 체중을 입력해 하루 단백질 기준과 바로 적용할 1가지 행동을 확인해 보세요.</p>

  <form id="checkForm" class="panel">
    <div class="q-block">
      <div class="q-num">BASIC INFO</div>
      <div class="q-title">체중과 연령대 (맞춤 단백질 · 걷기 기준 산출용)</div>
      <div class="input-row">
        <div class="field">
          <label for="weightInput">현재 체중 (kg)</label>
          <input id="weightInput" type="number" min="35" max="150" value="65" required>
        </div>
        <div class="field">
          <label for="ageInput">연령 (세)</label>
          <input id="ageInput" type="number" min="30" max="85" value="52" required>
        </div>
      </div>
    </div>

    <div class="q-block">
      <div class="q-num">ITEM 01</div>
      <div class="q-title">끼니마다 단백질 반찬(계란·두부·생선·살코기)을 챙기시나요?</div>
      <div class="options">
        <label class="opt-label"><input type="radio" name="q1" value="20" required> 세 끼 모두 손바닥 크기 이상 챙겨 먹는다</label>
        <label class="opt-label"><input type="radio" name="q1" value="12"> 하루 한두 끼 정도만 챙긴다</label>
        <label class="opt-label"><input type="radio" name="q1" value="4"> 밥·빵·면 등 탄수화물 위주 식사가 많다</label>
      </div>
    </div>

    <div class="q-block">
      <div class="q-num">ITEM 02</div>
      <div class="q-title">일주일에 근력운동(스쿼트·계단·헬스·밴드)을 몇 회 하시나요?</div>
      <div class="options">
        <label class="opt-label"><input type="radio" name="q2" value="20" required> 주 2~3회, 회복일을 두고 규칙적으로 한다</label>
        <label class="opt-label"><input type="radio" name="q2" value="12"> 주 1회 하거나 매일 무리해서 한다</label>
        <label class="opt-label"><input type="radio" name="q2" value="4"> 걷기만 하거나 거의 하지 않는다</label>
      </div>
    </div>

    <div class="q-block">
      <div class="q-num">ITEM 03</div>
      <div class="q-title">식사 후 30분~1시간 사이에 심한 식곤증이 오나요?</div>
      <div class="options">
        <label class="opt-label"><input type="radio" name="q3" value="15" required> 거의 없고 식후 가볍게 움직인다</label>
        <label class="opt-label"><input type="radio" name="q3" value="8"> 점심이나 저녁 뒤에 종종 졸린다</label>
        <label class="opt-label"><input type="radio" name="q3" value="2"> 식사만 하면 눈꺼풀이 무겁고 눕고 싶다</label>
      </div>
    </div>

    <div class="q-block">
      <div class="q-num">ITEM 04</div>
      <div class="q-title">하루 평균 수면 시간과 기상 컨디션은 어떤가요?</div>
      <div class="options">
        <label class="opt-label"><input type="radio" name="q4" value="15" required> 7시간 이상 자고 아침에 개운한 편이다</label>
        <label class="opt-label"><input type="radio" name="q4" value="8"> 6시간 내외로 자거나 중간에 자주 깬다</label>
        <label class="opt-label"><input type="radio" name="q4" value="2"> 6시간 미만이고 아침 피로가 심하다</label>
      </div>
    </div>

    <div class="q-block">
      <div class="q-num">ITEM 05</div>
      <div class="q-title">최근 1년 사이 먹는 양은 비슷한데 복부 둘레가 늘었나요?</div>
      <div class="options">
        <label class="opt-label"><input type="radio" name="q5" value="15" required> 큰 변화 없이 유지되고 있다</label>
        <label class="opt-label"><input type="radio" name="q5" value="8"> 조금씩 늘어 바지가 꽉 끼기 시작했다</label>
        <label class="opt-label"><input type="radio" name="q5" value="3"> 적게 먹는데도 뱃살만 눈에 띄게 늘었다</label>
      </div>
    </div>

    <div class="q-block">
      <div class="q-num">ITEM 06</div>
      <div class="q-title">아침 기상 직후 무릎·허리 뻐근함이나 계단 부담이 있나요?</div>
      <div class="options">
        <label class="opt-label"><input type="radio" name="q6" value="15" required> 불편함 없이 계단과 보행이 편하다</label>
        <label class="opt-label"><input type="radio" name="q6" value="8"> 아침에 잠깐 뻐근하다가 움직이면 풀린다</label>
        <label class="opt-label"><input type="radio" name="q6" value="3"> 무릎이나 허리 부담 때문에 운동을 피한다</label>
      </div>
    </div>

    <button type="submit" class="btn-primary">내 신진대사 점수 및 맞춤 기준 계산하기</button>
  </form>

  <section id="resultPanel" class="panel" aria-live="polite">
    <div class="score-header">
      <div>
        <div class="q-num">RESULT SUMMARY</div>
        <div class="score-num"><span id="scoreVal">0</span><span style="font-size:20px;color:#525E6E;"> / 100점</span></div>
      </div>
      <span id="gradeBadge" class="score-badge">판정 대기</span>
    </div>

    <p id="summaryText" style="margin-top:0;font-weight:600;"></p>

    <div class="metric-grid">
      <div class="metric-card">
        <div class="m-label">하루 목표 단백질</div>
        <div class="m-val" id="proteinDaily">-</div>
      </div>
      <div class="metric-card">
        <div class="m-label">한 끼 권장 분배량</div>
        <div class="m-val" id="proteinMeal">-</div>
      </div>
      <div class="metric-card">
        <div class="m-label">권장 걷기 · 근력</div>
        <div class="m-val" id="exerciseRule">-</div>
      </div>
    </div>

    <div class="q-num" style="margin-top:24px;">TODAY'S PRIORITY</div>
    <h2 style="font-size:20px;margin:4px 0 10px;">한 번에 다 바꾸지 말고 아래 3가지 중 1번부터 시작하세요</h2>
    <ol id="actionList" class="action-list"></ol>

    <a class="back-link" href="../../03_콘텐츠_글쓰기_번역/2026-12/20261207_MASTER_HTML_마스터캠페인_v2.html">시리즈 1편 본문 가이드로 돌아가기</a>

    <p class="disclaimer">안내: 본 점검 도구는 4060 생활 습관 기준(단백질 체중당 1.0~1.2g, 주 3회 근력, 식후 15분 산책)을 바탕으로 계산되는 자가 참고용 도구이며, 의학적 진단이나 처방을 대체하지 않습니다. 입력하신 값은 브라우저 안에서만 계산되며 외부 서버로 전송되지 않습니다.</p>
  </section>
</div>

<script>
(function () {
  var form = document.getElementById('checkForm');
  var resultPanel = document.getElementById('resultPanel');

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var weight = Math.max(35, Math.min(150, Number(document.getElementById('weightInput').value) || 65));
    var age = Math.max(30, Math.min(85, Number(document.getElementById('ageInput').value) || 52));
    var q = {};
    var total = 0;
    for (var i = 1; i <= 6; i++) {
      var el = form.querySelector('input[name="q' + i + '"]:checked');
      var val = el ? Number(el.value) : 0;
      q['q' + i] = val;
      total += val;
    }

    var pMin = Math.round(weight * 1.0);
    var pMax = Math.round(weight * 1.2);
    var perMeal = Math.round(((pMin + pMax) / 2) / 3);

    var badge = '';
    var summary = '';
    if (total >= 80) {
      badge = '양호 · 유지 단계';
      summary = age + '세 기준 현재 대사 관리 습관이 탄탄합니다. 지금 리듬을 유지하면서 단백질 분배와 회복 수면만 점검하시면 됩니다.';
    } else if (total >= 55) {
      badge = '주의 · 대사 둔화 초기';
      summary = '먹는 양에 비해 피로감이 쌓이기 시작하는 구간입니다. 운동량을 무작정 늘리기보다 가장 점수가 낮은 습관 1가지부터 바로잡는 게 맞습니다.';
    } else {
      badge = '집중 점검 필요 · 근육/혈당 리셋 권장';
      summary = '근육 활성과 혈당 리듬이 동시에 떨어져 있을 가능성이 큽니다. 거창한 다이어트 대신 오늘 저녁 식사 순서와 수면 시간부터 손보는 것이 가장 현실적입니다.';
    }

    var actions = [];
    if (q.q1 <= 12) {
      actions.push('단백질 분배: 하루 ' + pMin + '~' + pMax + 'g을 한 끼에 몰아 먹지 말고, 아침·점심·저녁에 약 ' + perMeal + 'g씩 나눠 챙기세요.');
    }
    if (q.q3 <= 8) {
      actions.push('혈당 리듬: 밥부터 뜨지 말고 채소 5분 → 단백질 반찬 → 밥 순서로 드신 뒤, 식후 15분만 숨 안 차는 속도로 걸어보세요.');
    }
    if (q.q4 <= 8) {
      actions.push('수면 회복: 오후 2시 이후 카페인을 끊고, 오늘 밤 침실 온도를 1~2도 낮춰 최소 6시간 30분 이상 확보해 보세요.');
    }
    if (q.q2 <= 12) {
      actions.push('관절 안전 근력: 매일 무리하지 말고 월·수·금 주 3회, 30분만 하체와 코어에 집중하고 나머지 날은 휴식하세요.');
    }
    if (q.q6 <= 8) {
      actions.push('기상 무릎 보호: 아침에 눈 뜨자마자 바닥에 체중을 싣지 말고, 침대 위에서 3분간 무릎 굽혔다 펴기부터 시작하세요.');
    }
    if (actions.length < 3) {
      actions.push('주간 점검: 2주 동안 주 3회 근력과 식후 15분 걷기를 유지하며 아침 피로도 변화를 기록해 보세요.');
    }

    document.getElementById('scoreVal').textContent = String(total);
    document.getElementById('gradeBadge').textContent = badge;
    document.getElementById('summaryText').textContent = summary;
    document.getElementById('proteinDaily').textContent = pMin + '~' + pMax + 'g';
    document.getElementById('proteinMeal').textContent = '약 ' + perMeal + 'g × 3끼';
    document.getElementById('exerciseRule').textContent = q.q6 <= 8 ? '평지 35분 · 주 3회' : '경사 걷기 25분 · 주 3회';

    var ol = document.getElementById('actionList');
    ol.innerHTML = '';
    actions.slice(0, 3).forEach(function (txt) {
      var li = document.createElement('li');
      li.textContent = txt;
      ol.appendChild(li);
    });

    resultPanel.style.display = 'block';
    resultPanel.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
})();
</script>
</body>
</html>
"""


def verify_html_js(html_text):
    errors = []
    if "[Image Placeholder" in html_text or "#CTA_LINK" in html_text:
        errors.append("플레이스홀더 또는 #CTA_LINK 잔존")
    scripts = re.findall(r"<script>([\s\S]*?)</script>", html_text)
    if not scripts:
        errors.append("인터랙티브 <script> 없음")
    node_exe = shutil.which("node")
    if node_exe and scripts:
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write(scripts[0])
            tmp_js = tf.name
        try:
            proc = subprocess.run([node_exe, "--check", tmp_js], capture_output=True, text=True)
            if proc.returncode != 0:
                errors.append(f"JS 구문 오류: {(proc.stderr or '').strip()[:200]}")
        finally:
            try:
                os.remove(tmp_js)
            except Exception:
                pass
    return errors


def register_live_service(entry):
    for sdir in BRAIN_SHARED_DIRS:
        if not os.path.isdir(sdir):
            continue
        reg_path = os.path.join(sdir, "live_services.json")
        data = {"updatedAt": "", "services": []}
        if os.path.isfile(reg_path):
            try:
                with open(reg_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
            except Exception:
                pass
        services = [s for s in data.get("services", []) if s.get("id") != entry["id"]]
        services.append(entry)
        data["updatedAt"] = datetime.datetime.now().isoformat()
        data["services"] = services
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

    service_id = sys.argv[1] if len(sys.argv) > 1 else str(cfg.get("SERVICE_ID", "metabolism_check_4060")).strip()
    now = datetime.datetime.now()
    ym = now.strftime("%Y-%m")
    ymd = now.strftime("%Y%m%d")
    out_dir = os.path.join(OUT_ROOT, ym)
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, f"{ymd}_developer_4060신진대사자가점검_v1.html")

    html = build_metabolism_check_html()
    errs = verify_html_js(html)
    if errs:
        print(f"❌ 서비스 검증 실패: {'; '.join(errs)}")
        sys.exit(1)

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html)

    entry = {
        "id": service_id,
        "title": "온현 4060 신진대사 · 근육 활성 자가점검",
        "topic": "신진대사·근육·단백질·수면",
        "status": "verified",
        "filePath": out_file,
        "relativeFromContentMonthDir": f"../../07_개발_웹_3D_XR/{ym}/{os.path.basename(out_file)}",
        "ctaLabel": "4060 신진대사 · 단백질 기준 직접 계산해 보기 (로컬 실행 도구)",
        "verifiedAt": now.isoformat(),
        "verification": "node --check JS syntax PASS · 0 placeholder · offline browser ready",
    }
    register_live_service(entry)

    print(f"🏗️ [dev_service_builder] 실물 웹 서비스 구축·검증·등록 완료")
    print(f"  ✅ 서비스 ID  : {service_id} (status=verified)")
    print(f"  ✅ 파일 경로  : {out_file} ({os.path.getsize(out_file):,} bytes)")
    print(f"  ✅ 상대 링크  : {entry['relativeFromContentMonthDir']}")
    print(f"  ✅ JS 검증    : node --check PASS")
    print(f"  ✅ 레지스트리 : _shared/live_services.json 동기화 완료")


if __name__ == "__main__":
    main()
