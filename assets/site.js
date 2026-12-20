/* 프롬프트 설계 연구실 00 — 실험 패널·퀴즈·복사 (외부 라이브러리 없음) */
(function () {
  "use strict";
  var ROOT = document.body.dataset.root || "";
  var L = window.LAB || { res: [], cards: {}, groups: { groups: {}, cast: {}, names: {}, reps: {} }, prompts: {} };
  var NM = { haru: "하루", sia: "시아", moa: "모아", teacher: "작화선생" };
  var GNAME = L.groups.names || {};
  var LOCAL = '<span class="lb">로컬 생성 · Qwen-Image-2.1</span>';
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function img(k, cap) {
    return '<figure class="res"><img loading="lazy" src="' + ROOT + 'results/v6/img/' + k + '.webp" alt="' + esc(cap || k) + '"><figcaption>' + LOCAL + ' ' + esc(cap || k) + '</figcaption></figure>';
  }
  function who(r) { return r.w.map(function (w) { return NM[w]; }).join("·"); }
  function yawc(y) { y = Math.abs(+y); return y < 30 ? "front" : y < 70 ? "q34" : y <= 105 ? "side" : "back"; }
  function pitc(p) { p = +p; return p <= -15 ? "low" : p >= 15 ? "high" : "eye"; }
  var YAW = { front: "정면", q34: "3/4", side: "옆", back: "뒤" }, PIT = { low: "로우(아래에서)", eye: "눈높이", high: "하이(위에서)" };
  var SHOT = { bust: "가슴 위", waist: "허리 위", thigh: "허벅지 위", knee: "무릎 위", full: "전신", long: "롱(배경 넓게)" };
  function visible() { return L.res.filter(function (r) { return !r.hide; }); }
  function card(r) { return L.cards[r.s] || null; }
  function out(el, h) { var o = $(".readout", el.closest(".panel")); if (o) o.innerHTML = h; }
  function val(el, n) { var x = $('[name="' + n + '"]', el.closest(".panel")); return x ? (x.type === "checkbox" ? x.checked : x.value) : null; }

  var P = {};
  // 1부: 모두 맞을 확률
  P.prob = function (el) {
    var p = +val(el, "p"), n = +val(el, "n"), all = Math.pow(p, n);
    var bars = ""; for (var i = 1; i <= 10; i++) { var v = Math.pow(p, i); bars += '<rect x="' + (i - 1) * 46 + '" y="' + (150 - v * 140) + '" width="38" height="' + v * 140 + '" fill="' + (i === n ? "#c42a6e" : "#c9d6e6") + '"/><text x="' + ((i - 1) * 46 + 19) + '" y="168" font-size="12" text-anchor="middle">' + i + '</text>'; }
    el.innerHTML = '<svg viewBox="0 0 460 175" style="width:100%;max-width:520px">' + bars + '</svg>';
    out(el, "한 갈래가 맞을 확률 <b>" + p.toFixed(2) + "</b>, 갈래 <b>" + n + "</b>개 → 모두 맞을 확률 <b>" + (all * 100).toFixed(1) + "%</b>. " +
      (all < 0.3 ? "열 번 찍어 서너 번도 다 맞지 않습니다. 한 번에 다 맞히려 하지 말고, 틀린 갈래만 고쳐 다시 찍는 편이 빠릅니다." : all < 0.7 ? "절반 안팎입니다. 틀린 갈래를 찾아 그 줄만 고치면 됩니다." : "대부분 맞습니다. 갈래마다 값을 또렷하게 적었다는 뜻입니다."));
  };
  // 1부: 분석 카드 보기
  P.card = function (el) {
    var sid = val(el, "sid"), c = L.cards[sid]; if (!c) { el.innerHTML = ""; return; }
    if (window.renderAnalysis && window.ANA) { window.renderAnalysis(el, sid); out(el, "원본 그림 대신 <b>글로 적은 값과 계산값</b>만 실었습니다. 이 열 가지가 결과 컷의 대본입니다. <a href=\"" + ROOT + "analysis.html#" + sid + "\">구조 분해실에서 508장 모두 보기 →</a>"); return; }
    var rows = [["① 포즈", c.pose + " / 손: " + c.hand], ["② 머리", c.hair], ["③ 카메라와 빛", "옆 회전 " + c.yaw + "° · 위아래 " + c.pitch + "° · " + (SHOT[c.shot] || c.shot) + " · 빛: " + c.light],
      ["④ 옷", c.outfit], ["⑤ 표정", c.expr + " (" + c.pct + "%) · 시선: " + c.gaze], ["⑥ 노출 수위", c.expo], ["⑦ 화풍", c.style], ["+ 배경·소품·인원", c.bg + " / " + c.props + " / " + c.p + "명"]];
    var rs = visible().filter(function (r) { return r.s === sid; });
    el.innerHTML = '<div class="tbl"><table><tbody>' + rows.map(function (x) { return "<tr><th>" + x[0] + "</th><td>" + esc(x[1]) + "</td></tr>"; }).join("") + '</tbody></table></div><div class="gal">' + rs.map(function (r) { return img(r.k, who(r)); }).join("") + "</div>";
    out(el, "원본 그림 대신 <b>글로 적은 값</b>만 실었습니다. 이 카드 한 장이 아래 컷 " + rs.length + "장의 대본입니다. <a href=\"https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/prompts/src_" + sid + ".html\">이 그림의 열 가지 구조 분해 페이지 →</a>");
  };
  // 2부: 막대 인형과 결과
  P.stick = function (el) {
    var sid = val(el, "sid"), rs = visible().filter(function (r) { return r.s === sid; });
    el.innerHTML = '<div class="gal"><figure class="res"><img src="' + ROOT + 'results/v6/pose/src_' + sid + '.webp" alt="막대 인형 src_' + sid + '"><figcaption>막대 인형 (관절점 17개)</figcaption></figure>' + rs.map(function (r) { return img(r.k, who(r)); }).join("") + "</div>";
    var c = L.cards[sid]; out(el, c ? "카드의 포즈: <b>" + esc(c.pose) + "</b>. 막대 인형은 자세만 건네고, 얼굴·옷·화풍은 다른 참고 그림이 맡습니다." : "");
  };
  // 2부: 두신
  P.heads = function (el) {
    var h = +val(el, "h"), hd = +val(el, "hd"), n = h / hd;
    el.innerHTML = '<svg viewBox="0 0 240 300" style="width:180px">' + Array.apply(null, Array(Math.ceil(n))).map(function (_, i) { return '<circle cx="60" cy="' + (20 + i * (260 / n)) + '" r="' + (130 / n) + '" fill="none" stroke="#7a3fd6"/>'; }).join("") + '<line x1="130" y1="20" x2="130" y2="280" stroke="#333" stroke-width="3"/></svg>';
    out(el, "키 " + h + "px ÷ 머리 " + hd + "px = <b>" + n.toFixed(1) + "두신</b>. " + (n < 5 ? "꼬마 비율입니다. 이 편의 모델은 성인이라 7두신 안팎으로 맞춥니다." : n < 6.5 ? "조금 작아 보입니다. 성인 신호(가로로 긴 눈, 또렷한 콧대)를 함께 적어 두세요." : "성인 비율입니다."));
  };
  // 3부: 표정 세기
  P.strength = function (el) {
    var ch = val(el, "ch"), pct = +val(el, "pct");
    var e = pct < 15 ? "e13" : pct < 40 ? "e25" : pct < 70 ? "e01" : "e19";
    if (ch === "teacher" && e === "e25") e = "e16";
    var mouth = (2 + 0.18 * pct).toFixed(1);
    el.innerHTML = '<div style="display:flex;gap:18px;align-items:center;flex-wrap:wrap"><img src="' + ROOT + 'assets/chars/' + ch + '_e13.webp" width="120" alt="기본 표정"><b>→</b><img src="' + ROOT + 'assets/chars/' + ch + '_' + e + '.webp" width="120" alt="세기 ' + pct + '%"></div>';
    out(el, "표정 = 기본 + 세기 × 변화량. 입꼬리 기본 2mm + " + pct + "% × 18mm = <b>" + mouth + "mm</b> (예시값). 프롬프트에는 '" + (pct < 15 ? "neutral" : "joy") + " expression (about " + pct + "% intensity)'처럼 숫자로 적습니다.");
  };
  // 4부: 카메라 값으로 컷 고르기
  P.camgal = function (el) {
    var y = val(el, "yaw"), p = val(el, "pit"), s = val(el, "shot");
    var rs = visible().filter(function (r) { var c = card(r); return c && r.w.length === 1 && (y === "all" || yawc(c.yaw) === y) && (p === "all" || pitc(c.pitch) === p) && (s === "all" || c.shot === s); });
    el.innerHTML = '<div class="gal">' + rs.slice(0, 12).map(function (r) { var c = card(r); return img(r.k, who(r) + " · " + c.yaw + "°/" + c.pitch + "°/" + (SHOT[c.shot] || c.shot)); }).join("") + "</div>";
    out(el, "조건에 맞는 컷 <b>" + rs.length + "장</b> (앞 12장만 보임). 컷마다 카드에 적은 각도대로 돌아서고 기울었는지 직접 확인해 보세요.");
  };
  // 4부: 색온도
  P.kelvin = function (el) {
    var k = +val(el, "k"), t = (k - 2500) / (9000 - 2500);
    var r = Math.round(255 - 40 * t), g = Math.round(170 + 60 * t), b = Math.round(90 + 165 * t);
    el.innerHTML = '<div style="height:90px;border-radius:12px;background:rgb(' + r + "," + g + "," + b + ')"></div>';
    var mood = k < 3500 ? "촛불·노을 — 따뜻하고 가까운 느낌" : k < 5000 ? "실내 전등·오후 햇살 — 포근함" : k < 6500 ? "한낮 햇빛 — 중립, 상품 사진" : "그늘·흐린 날·밤 화면 — 차갑고 차분함";
    out(el, "<b>" + k + "K</b>: " + mood + ". 숫자가 낮을수록 주황, 높을수록 파랑입니다.");
  };
  // 5부: 여유율
  P.fit = function (el) {
    var f = +val(el, "f"), w = Math.max(0, Math.round((f - 1) * 20));
    el.innerHTML = '<svg viewBox="0 0 300 120" style="width:100%;max-width:420px"><rect x="20" y="30" width="' + (260 / f) + '" height="60" fill="#e5d3b8"/>' + Array.apply(null, Array(w)).map(function (_, i) { return '<path d="M' + (30 + i * (240 / Math.max(w, 1))) + ' 30 q6 30 0 60" stroke="#93651a" fill="none"/>'; }).join("") + '<rect x="20" y="30" width="260" height="60" fill="none" stroke="#333"/></svg>';
    out(el, "옷 둘레 ÷ 몸 둘레 = <b>" + f.toFixed(2) + "</b> → 남는 천 " + Math.round((f - 1) * 100) + "%, 큰 주름 약 <b>" + w + "</b>줄 (예시값). " + (f < 1.05 ? "몸에 붙는 옷: 주름 대신 몸의 볼륨과 당김 주름" : f < 1.3 ? "보통 핏: 접점(어깨·팔꿈치·허리)에서만 주름" : "헐렁한 옷: 남는 천이 아래로 흘러 큰 주름"));
  };
  // 5부: 나이 열로 보기
  P.age = function (el) {
    var a = val(el, "age"), t = val(el, "who");
    var rs = visible().filter(function (r) { var c = card(r); return c && c.age === a && r.w.length === 1 && (t === "all" || r.w[0] === t); });
    el.innerHTML = '<div class="gal">' + rs.slice(0, 8).map(function (r) { return img(r.k, who(r) + " · " + card(r).outfit.slice(0, 40)); }).join("") + "</div>";
    var A = { t: "10대풍 차림(스쿨룩) — 성인 20대로 적고, 작화선생은 23살 모습으로", y: "20대 캐주얼", a: "30대 이상 정장·오피스" };
    out(el, A[a] + ": <b>" + rs.length + "장</b>. 옷 이름(교복 등) 대신 소재·핏·형태와 성인 나이를 적어야 어려 보이지 않습니다.");
  };
  // 6부: 그림자 단계
  P.shade = function (el) {
    var n = +val(el, "n"), soft = val(el, "soft"), s = "";
    for (var i = 0; i < n; i++) { var r = 80 - i * (70 / n), c = Math.round(235 - i * (120 / Math.max(n - 1, 1))); s += '<circle cx="' + (100 - i * 6) + '" cy="' + (100 - i * 6) + '" r="' + r + '" fill="rgb(' + c + "," + Math.round(c * 0.88) + "," + Math.round(c * 0.8) + ')"' + (soft ? ' filter="url(#bl)"' : "") + "/>"; }
    el.innerHTML = '<svg viewBox="0 0 200 200" style="width:200px"><defs><filter id="bl"><feGaussianBlur stdDeviation="6"/></filter></defs>' + s + "</svg>";
    out(el, "그림자 <b>" + n + "단계</b>" + (soft ? " · 경계 흐림" : " · 경계 또렷") + " → " + (n <= 2 && !soft ? "셀 애니(cel shading)" : n <= 3 ? "부드러운 애니" : soft ? "반실사·수채 쪽" : "칠이 많은 일러스트") + ".");
  };
  // 6부: 화풍으로 고르기
  P.stylegal = function (el) {
    var s = val(el, "st");
    var rs = visible().filter(function (r) { var c = card(r); return c && r.w.length === 1 && c.style.toLowerCase().indexOf(s) >= 0; });
    el.innerHTML = '<div class="gal">' + rs.slice(0, 8).map(function (r) { return img(r.k, who(r) + " · " + card(r).style.slice(0, 36)); }).join("") + "</div>";
    out(el, "카드의 화풍 줄에 '" + s + "'가 들어간 컷 <b>" + rs.length + "장</b>.");
  };
  // 7부: 묶음과 배역
  P.groups = function (el) {
    var g = val(el, "g"), rs = visible().filter(function (r) { return r.g === g && !r.rep; });
    var cast = L.groups.cast[g];
    el.innerHTML = '<div style="display:flex;gap:12px;align-items:center"><img src="' + ROOT + 'assets/chars/' + cast + '_e16.webp" width="80" alt=""><div><b>' + esc(GNAME[g]) + "</b> — 배역 <b>" + NM[cast] + "</b></div></div>" +
      '<div class="gal">' + rs.slice(0, 8).map(function (r) { return img(r.k, who(r)); }).join("") + "</div>";
    out(el, "이 묶음의 컷 <b>" + visible().filter(function (r) { return r.g === g; }).length + "장</b>. 배역 그림에는 이 묶음 옷 종류의 참고 그림이 한 장 더 붙습니다.");
  };
  // 7부·8부: 참고 그림의 역할
  P.refs = function (el) {
    var k = val(el, "key"), r = L.res.filter(function (x) { return x.k === k; })[0]; if (!r) return;
    var role = function (f) { return /face/.test(f) ? "얼굴(머리·눈·머리색)" : /_G/.test(f) ? "묶음 옷 종류" : /_ang_/.test(f) ? "앵글" : /src_/.test(f) ? "막대 인형(자세)" : "화풍·샷 크기(비율·선·칠)"; };
    el.innerHTML = '<div class="tbl"><table><thead><tr><th>번호</th><th>파일</th><th>역할</th></tr></thead><tbody>' + r.refs.map(function (f, i) { return "<tr><td>Picture " + (i + 1) + "</td><td>" + esc(f) + "</td><td>" + role(f) + "</td></tr>"; }).join("") + '</tbody></table></div><div class="gal">' + img(r.k, who(r)) + "</div>";
    out(el, "참고 그림 <b>" + r.n + "장</b>, 걸린 시간 <b>" + r.t + "초</b>.");
  };
  // 8부: 프롬프트 줄 보기
  P.prompt = function (el) {
    var k = val(el, "key"), p = L.prompts[k] || "";
    var tag = function (ln) { return /^One |^Two |^Three /.test(ln) ? "인물" : /^Local rules/.test(ln) ? "참고 그림 번호·글자 막기" : /^Camera/.test(ln) ? "③ 카메라와 빛" : /^Pose/.test(ln) ? "① 포즈" : /^Outfit/.test(ln) ? "④ 옷" : /^Hair/.test(ln) ? "② 머리" : /^Expression/.test(ln) ? "⑤ 표정" : /^Style/.test(ln) ? "⑦ 화풍·배경·소품" : /관리자/.test(ln) ? "⑥ 수위" : "기타"; };
    el.innerHTML = '<div class="tbl"><table><tbody>' + p.split("\n").map(function (ln) { return "<tr><th style='white-space:nowrap'>" + tag(ln) + "</th><td style='font-size:13px'>" + esc(ln) + "</td></tr>"; }).join("") + "</tbody></table></div>";
    el.dataset.copy = p;
    out(el, "줄 " + p.split("\n").length + "개. 중요한 지시(인물 수·참고 그림 번호·글자 막기·카메라)를 앞에 둡니다. 수위 기준선은 공개 페이지에서 가립니다.");
  };
  // 8부: 촬영 기록
  P.log = function (el) {
    var th = +val(el, "th"), ts = L.res.map(function (r) { return r.t; }).filter(function (t) { return t > 0; });
    var bins = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]; ts.forEach(function (t) { bins[Math.min(11, Math.floor(t / 60))]++; });
    var mx = Math.max.apply(null, bins), svg = "";
    bins.forEach(function (b, i) { var h = b / mx * 140; svg += '<rect x="' + (i * 36) + '" y="' + (150 - h) + '" width="30" height="' + h + '" fill="' + (i * 60 >= th ? "#e8731a" : "#0b7a86") + '"/><text x="' + (i * 36 + 15) + '" y="166" font-size="10" text-anchor="middle">' + (i === 11 ? "11+" : i) + "</text>"; });
    el.innerHTML = '<svg viewBox="0 0 432 172" style="width:100%;max-width:520px">' + svg + "</svg><p class='hint'>가로: 분, 세로: 장수</p>";
    var over = ts.filter(function (t) { return t >= th; }).length, sorted = ts.slice().sort(function (a, b) { return a - b; });
    out(el, "가운데 값 <b>" + sorted[Math.floor(sorted.length / 2)] + "초</b> · " + th + "초 넘은 컷 <b>" + over + "장</b> / " + ts.length + "장 (" + (over / ts.length * 100).toFixed(1) + "%).");
  };
  // 9부: 대표 비교
  P.compare = function (el) {
    var sid = val(el, "sid"), g = L.groups.groups[sid], cast = L.groups.cast[g];
    var rs = L.res.filter(function (r) { return r.s === sid; });
    el.innerHTML = '<div class="gal g4">' + rs.map(function (r) { var c = r.w.indexOf(cast) >= 0; return img(r.k, who(r) + (c ? " ★배역" : "")); }).join("") + "</div>";
    out(el, "묶음 <b>" + esc(GNAME[g] || "") + "</b>, 배역 <b>" + NM[cast] + "</b>. 배역 컷만 묶음 옷 참고 그림을 한 장 더 받았습니다. 그 차이가 보이는지 7항목으로 채점해 보세요.");
  };
  // 9부: 7항목 채점
  P.score = function (el) {
    var n = $$('input[type=checkbox]', el.closest(".panel")).filter(function (x) { return x.checked; }).length;
    el.innerHTML = '<div style="font-size:28px;letter-spacing:4px">' + "★★★★★★★".slice(0, n) + '<span style="color:#ccd">' + "★★★★★★★".slice(n) + "</span></div>";
    out(el, "<b>" + n + " / 7</b> — " + (n >= 6 ? "그대로 써도 됩니다." : n >= 4 ? "틀린 갈래만 고쳐 다시 찍으세요(1부)." : "카드부터 다시 확인하세요. 참고 그림이 다른 갈래를 끌고 왔을 수 있습니다(7부)."));
  };
  // 연습장: 카드 → 프롬프트
  P.builder = function (el) {
    var f = function (n) { return val(el, n) || ""; };
    var lines = ["One adult woman only: " + f("who") + ", a woman in her twenties.",
      "Camera (important): " + f("shot") + ", " + f("pitch") + ", " + f("yaw") + ". Light: " + f("light") + ".",
      "Pose: " + f("pose") + ".", "Outfit: " + f("outfit") + ", worn instead of the usual lab outfit.",
      "Hair: her usual fixed hairstyle; " + f("hair") + ".", "Expression: " + f("expr") + " expression (about " + f("pct") + "% intensity).",
      "Style: " + f("style") + ". Background: " + f("bg") + ".", "[공통 수위 기준선 4줄 — 관리자 보기에서 붙여 넣기]"];
    var miss = ["pose", "outfit", "bg"].filter(function (n) { return !f(n).trim(); });
    el.innerHTML = '<pre class="promptbox" style="white-space:pre-wrap">' + esc(lines.join("\n")) + "</pre>";
    el.dataset.copy = lines.join("\n");
    out(el, miss.length ? "비어 있는 갈래: <b>" + miss.join(", ") + "</b> — 비워 두면 AI가 원본 그림이나 평소 모습으로 채웁니다." : "일곱 갈래가 모두 찼습니다. 복사해서 도구에 넣고, 9부 채점표로 확인하세요.");
    el.dataset.done = miss.length ? "" : "1";
  };

  // 구조 분해실
  P.ana = function (el) {
    var sid = val(el, "sid"); if (!sid) return;
    window.renderAnalysis(el, sid);
    if (location.hash.slice(1) !== sid) history.replaceState(null, "", "#" + sid);
    var ids = Object.keys(window.ANA).sort(), i = ids.indexOf(sid);
    out(el, "src_" + sid + " (" + (i + 1) + " / " + ids.length + ")");
  };
  function run(el) { var f = P[el.dataset.panel]; if (f) try { f(el); } catch (e) { out(el, "실험을 그리지 못했습니다: " + esc(e.message)); } }
  $$("[data-panel]").forEach(function (el) {
    run(el);
    $$("input,select", el.closest(".panel")).forEach(function (x) { x.addEventListener("input", function () { run(el); }); x.addEventListener("change", function () { run(el); }); });
  });
  // 구조 분해실: 묶음·원본 고르기, 앞뒤 이동, 주소의 #번호
  var ap = document.querySelector('[data-panel="ana"]');
  if (ap && window.ANA) {
    var pnl = ap.closest(".panel"), gs = pnl.querySelector('[name="g"]'), ss = pnl.querySelector('[name="sid"]'), ids = Object.keys(window.ANA).sort();
    var fill = function (keep) {
      var g = gs.value, list = ids.filter(function (s) { return g === "all" || L.groups.groups[s] === g; });
      ss.innerHTML = list.map(function (s) { var c = L.cards[s]; return '<option value="' + s + '">src_' + s + " · " + (c ? c.style.slice(0, 24) : "") + "</option>"; }).join("");
      if (keep && list.indexOf(keep) >= 0) ss.value = keep; run(ap);
    };
    gs.addEventListener("change", function () { fill(); });
    pnl.querySelectorAll("button.mv").forEach(function (b) { b.addEventListener("click", function () { var o = ss.options, i = ss.selectedIndex + (+b.dataset.d); if (i >= 0 && i < o.length) { ss.selectedIndex = i; run(ap); window.scrollTo(0, pnl.offsetTop - 60); } }); });
    var h0 = location.hash.slice(1); if (h0 && window.ANA[h0]) { gs.value = "all"; fill(h0); } else fill();
  }
  // 연습장: 스태프 연습 렌더, 원본 설정 가져오기
  $$("[data-ana-sid]").forEach(function (el) { if (window.renderAnalysis) window.renderAnalysis(el, el.dataset.anaSid); });
  var bp = document.querySelector('[data-panel="builder"]');
  function importCard(sid) {
    var c = L.cards[sid]; if (!c || !bp) return;
    var pn = bp.closest(".panel"), set = function (n, v) { var x = pn.querySelector('[name="' + n + '"]'); if (x) x.value = v; };
    set("shot", { bust: "bust shot", waist: "waist-up shot", thigh: "shot from the head to the knees", knee: "shot from the head to the knees", full: "full-body shot", long: "full-body shot" }[c.shot] || "full-body shot");
    var p = +c.pitch; set("pitch", p <= -15 ? "low angle, camera below looking up (about 20 degrees)" : p >= 15 ? "high angle, camera above looking down (about 20 degrees)" : "eye-level camera");
    set("yaw", { front: "almost frontal", q34: "three-quarter view (about 45 degrees)", side: "side view (about 90 degrees)", back: "seen from behind, looking back over the shoulder" }[yawc(c.yaw)]);
    set("light", c.light); set("pose", c.pose + "; hands: " + c.hand); set("outfit", c.outfit);
    set("hair", c.hair.replace(/^H\d+\s*/, "")); set("bg", c.bg + (c.props && c.props !== "none" ? ". Props: " + c.props : ""));
    set("expr", { E13: "calm neutral", E16: "proud", E04: "surprised" }[c.expr] || "clear joy"); set("pct", c.pct);
    set("style", /semi|painterly|real/i.test(c.style) ? "semi-realistic anime illustration, soft blended shading, thin colored lineart, smooth skin without pores" : "clean anime cel shading, two shadow tones, crisp dark lineart");
    var im = pn.querySelector('[name="import"]'); if (im) im.value = sid;
    run(bp);
  }
  if (bp) {
    var imp = bp.closest(".panel").querySelector('[name="import"]');
    if (imp) imp.addEventListener("change", function () { if (imp.value) importCard(imp.value); });
    $$("[data-import]").forEach(function (b) { b.addEventListener("click", function () { importCard(b.dataset.import); bp.closest(".panel").scrollIntoView({ behavior: "smooth" }); }); });
  }
  // 퀴즈
  $$(".quiz").forEach(function (q) {
    $$(".opts button", q).forEach(function (b, i) {
      b.addEventListener("click", function () {
        var ok = i === +q.dataset.ans; $$(".opts button", q).forEach(function (x) { x.classList.remove("ok", "no"); });
        b.classList.add(ok ? "ok" : "no"); $(".fb", q).textContent = ok ? $(".qok", q).textContent : $(".qno", q).textContent;
      });
    });
  });
  // 복사
  $$("button.copy").forEach(function (b) {
    b.addEventListener("click", function () {
      var t = b.dataset.target ? ($(b.dataset.target).dataset.copy || $(b.dataset.target).textContent) : b.parentNode.querySelector("pre").textContent;
      (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { b.textContent = "복사했습니다"; }, function () { b.textContent = "복사하지 못했습니다 — 직접 선택해 주세요"; });
    });
  });
  // 읽기 진행 막대
  var pg = $("#prog"); if (pg) window.addEventListener("scroll", function () { var h = document.documentElement; pg.style.width = (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight) * 100) + "%"; });
})();
