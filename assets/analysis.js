/* 구조 분해실 — 그림 한 장을 열 가지로 나눠 보여 준다 (원본 그림 없이 카드 값·관절점·계산값만) */
(function () {
  "use strict";
  var ROOT = document.body.dataset.root || "";
  var NM = { haru: "하루", sia: "시아", moa: "모아", teacher: "작화선생" };
  var FIX = { haru: "정수리 번 2개 + 앞머리 가운데 남색 줄 유지", sia: "흑발, 머리 장식 없음", moa: "흰 프릴 머리띠 + 왼쪽 귀 흰 리본", teacher: "남색 단발 유지, 왼쪽 귀 연필" };
  var SHOT = { bust: "가슴 위", waist: "허리 위", thigh: "허벅지 위", knee: "무릎 위", full: "전신", long: "롱(배경 넓게)" };
  var AGE = { t: "10대풍 차림(스쿨룩) — 성인 20대로", y: "20대 캐주얼", a: "30대 이상 정장·오피스" };
  var LIMBS = [[5, 7], [7, 9], [6, 8], [8, 10], [5, 6], [5, 11], [6, 12], [11, 12], [11, 13], [13, 15], [12, 14], [14, 16], [0, 1], [0, 2], [1, 3], [2, 4], [0, 5], [0, 6]];
  var COL = ["#e03131", "#f76707", "#f59f00", "#fab005", "#94d82d", "#40c057", "#12b886", "#15aabf", "#228be6", "#4c6ef5", "#7950f2", "#be4bdb", "#e64980", "#e64980", "#868e96", "#868e96", "#adb5bd", "#adb5bd"];
  var TAGS = [[/^(One|Two|Three) /, "주제(인물)", "t0"], [/^Local rules/, "참고 그림·글자 막기", "t1"], [/^Camera/, "③ 카메라와 빛", "t2"], [/^Pose/, "① 포즈", "t3"],
    [/^Outfit/, "④ 옷", "t4"], [/^Hair/, "② 머리", "t5"], [/^Expression/, "⑤ 표정", "t6"], [/^Style/, "⑦ 화풍·배경·소품", "t7"], [/관리자/, "⑥ 수위 기준선", "t8"]];
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function f1(v) { return (Math.round(v * 10) / 10).toFixed(1); }

  function stick(a) {
    var vw = 108, vh = Math.round(vw * a.h / a.w), sc = vw / a.w, s = '<svg viewBox="0 0 ' + vw + " " + vh + '" aria-label="막대 인형"><rect width="' + vw + '" height="' + vh + '" fill="none" stroke="currentColor" stroke-opacity=".25"/>';
    a.k.forEach(function (k) {
      LIMBS.forEach(function (l, i) { var p = k[l[0]], q = k[l[1]]; if (p[2] > .3 && q[2] > .3) s += '<line x1="' + f1(p[0] * sc) + '" y1="' + f1(p[1] * sc) + '" x2="' + f1(q[0] * sc) + '" y2="' + f1(q[1] * sc) + '" stroke="' + COL[i] + '" stroke-width="2.4" stroke-linecap="round"/>'; });
      k.forEach(function (p) { if (p[2] > .3) s += '<circle cx="' + f1(p[0] * sc) + '" cy="' + f1(p[1] * sc) + '" r="1.6" fill="currentColor"/>'; });
    });
    return s + "</svg>";
  }
  function comp(a) {
    var vw = 108, vh = Math.round(vw * a.h / a.w), sc = vw / a.w, c = a.c, s = '<svg viewBox="0 0 ' + vw + " " + vh + '" aria-label="구도 격자"><rect width="' + vw + '" height="' + vh + '" fill="none" stroke="currentColor" stroke-opacity=".3"/>';
    [vw / 3, vw * 2 / 3].forEach(function (x) { s += '<line x1="' + f1(x) + '" y1="0" x2="' + f1(x) + '" y2="' + vh + '" stroke="#1d6fd8" stroke-dasharray="2 2"/>'; });
    [vh / 3, vh * 2 / 3].forEach(function (y) { s += '<line x1="0" y1="' + f1(y) + '" x2="' + vw + '" y2="' + f1(y) + '" stroke="#1d6fd8" stroke-dasharray="2 2"/>'; });
    if (c) {
      s += '<rect x="' + f1(c.x0 * sc) + '" y="' + f1(c.y0 * sc) + '" width="' + f1((c.x1 - c.x0) * sc) + '" height="' + f1((c.y1 - c.y0) * sc) + '" fill="none" stroke="#d9480f" stroke-width="1.2"/>';
      s += '<circle cx="' + f1(c.fx * sc) + '" cy="' + f1(c.fy * sc) + '" r="5" fill="none" stroke="#d9480f" stroke-width="1.5"/><text x="' + f1(Math.min(c.fx * sc + 7, vw - 18)) + '" y="' + f1(c.fy * sc) + '" font-size="6" fill="#d9480f">얼굴</text>';
    }
    return s + "</svg>";
  }
  function cam(c) {
    var yaw = +c.yaw, pitch = +c.pitch, a = yaw * Math.PI / 180, cx = 80 + 44 * Math.sin(a), cy = 80 + 44 * Math.cos(a);
    var side = Math.abs(yaw) < 30 ? "정면" : Math.abs(yaw) < 70 ? "3/4" : Math.abs(yaw) <= 105 ? "옆" : "뒤";
    var ch = Math.max(30, Math.min(122, 92 - pitch * 1.4));
    var lab = pitch < 0 ? Math.abs(pitch) + "° 올려다봄" : pitch > 0 ? pitch + "° 내려다봄" : "눈높이";
    return '<svg viewBox="0 0 320 150" aria-label="카메라 위치 도식"><g font-size="11" fill="currentColor"><text x="10" y="14">위에서 본 모습 (옆 회전 ' + yaw + '°)</text><text x="170" y="14">옆에서 본 모습 (위아래 ' + pitch + '°)</text></g>' +
      '<circle cx="80" cy="80" r="44" fill="none" stroke="#c9d1db" stroke-dasharray="3 3"/><circle cx="80" cy="80" r="9" fill="#1d6fd8"/><text x="72" y="60" font-size="10" fill="currentColor">인물</text>' +
      '<line x1="80" y1="80" x2="80" y2="128" stroke="#c9d1db"/><text x="62" y="146" font-size="10" fill="#6b7280">정면 0°</text><line x1="80" y1="80" x2="' + f1(cx) + '" y2="' + f1(cy) + '" stroke="#d9480f" stroke-width="2"/>' +
      '<rect x="' + f1(cx - 8) + '" y="' + f1(cy - 5) + '" width="16" height="11" rx="2" fill="#d9480f"/><text x="' + f1(Math.min(cx + 10, 140)) + '" y="' + f1(Math.min(cy + 4, 140)) + '" font-size="10" fill="#d9480f">' + side + '</text>' +
      '<line x1="180" y1="132" x2="310" y2="132" stroke="#c9d1db"/><rect x="262" y="58" width="10" height="74" rx="4" fill="#1d6fd8"/><circle cx="267" cy="50" r="8" fill="#1d6fd8"/>' +
      '<rect x="190" y="' + f1(ch - 6) + '" width="18" height="12" rx="2" fill="#d9480f"/><line x1="208" y1="' + f1(ch) + '" x2="262" y2="86" stroke="#d9480f" stroke-width="2"/>' +
      '<text x="186" y="' + f1(ch > 44 ? ch - 12 : ch + 22) + '" font-size="10" fill="#d9480f">' + lab + '</text><text x="182" y="146" font-size="10" fill="#6b7280">샷: ' + (SHOT[c.shot] || c.shot) + "</text></svg>";
  }
  function bar(l, v, mx, unit, color) {
    return '<div><span>' + esc(l) + '</span><div class="abar"><i style="width:' + Math.min(100, mx ? v / mx * 100 : 0).toFixed(0) + "%" + (color ? ";background:" + color : "") + '"></i></div><span>' + v + (unit || "") + "</span></div>";
  }
  function box(no, t, tag, body, calc) { return '<div class="ac"><h4><b>' + no + "</b>" + t + '<span class="atag ' + (calc ? "a2" : "a1") + '">' + tag + "</span></h4>" + body + "</div>"; }
  function line(ln) {
    var t = ["기타", "t8"]; TAGS.forEach(function (x) { if (t[0] === "기타" && x[0].test(ln)) t = [x[1], x[2]]; });
    return '<div class="apl"><span class="ptag ' + t[1] + '">' + t[0] + "</span><code>" + esc(ln) + "</code></div>";
  }

  // 잘린 샷인데 화면 밖이어야 할 다리 점이 잡혔는지
  function poseWarn(A, c) {
    if (!A.k.length) return "";
    var k = A.k[0], legs = [13, 14, 15, 16].filter(function (i) { return k[i][2] > .3; }).length;
    var crop = { bust: 1, waist: 1 }[c.shot], mid = { thigh: 1 }[c.shot];
    if ((crop && legs >= 1) || (mid && legs >= 3))
      return '<p class="warn">⚠ ' + (SHOT[c.shot] || c.shot) + " 샷인데 무릎·발목 점이 " + legs + "개 잡혔습니다. 화면 밖 다리를 추출이 잘못 짐작한 것일 수 있어, 막대 인형의 아래쪽은 믿지 않는 편이 안전합니다(2부 1단계 주의할 점).</p>";
    if (A.k.length > +c.p) return '<p class="warn">⚠ 카드는 ' + c.p + "명인데 관절점 추출은 " + A.k.length + "명을 찾았습니다. 겹친 사람·그림 속 인물을 따로 센 것일 수 있습니다.</p>";
    return "";
  }
  function poseLine(k) {
    var p = (window.LAB.pscore || {})[k]; if (!p) return "";
    var t = "<b>계산 채점</b> ";
    t += p[0] !== "" ? "포즈 일치도 " + p[0] + "점" + (p[1] === "1" ? "(좌우 뒤집어 비교)" : "") : "포즈 일치도 계산 불가";
    if (p[3] !== "") t += " · 얼굴 위치 차 가로 " + p[2] + "% · 세로 " + p[3] + "% · 인물 크기 차 " + p[4] + "%";
    t += " · 인원 원본 " + p[5] + " → 결과 " + p[6];
    return '<p class="scoreln calc">' + t + ' <small>(참고값 — 9부 설명)</small></p>';
  }
  function scoreLine(k) {
    var sc = (window.LAB.scores || {})[k]; if (!sc) return poseLine(k);
    var N = ["포즈", "머리", "카메라", "옷", "표정", "노출", "화풍"], t = 0;
    var h = N.map(function (n, i) { t += sc[i]; return '<span class="sc ' + (sc[i] ? "ok" : "no") + '">' + n + (sc[i] ? " ✓" : " ✗") + "</span>"; }).join("");
    return '<p class="scoreln"><b>눈 채점 ' + t + '/7</b> ' + h + (sc[7] ? ' <small>— ' + esc(sc[7]) + "</small>" : "") + "</p>" + poseLine(k);
  }
  window.renderAnalysis = function (el, sid, opt) {
    opt = opt || {};
    var L = window.LAB, A = (window.ANA || {})[sid], c = L && L.cards[sid];
    if (!A || !c) { el.innerHTML = '<p class="hint">이 원본은 구조 분해를 싣지 않습니다(실존 인물·광고·방송 캡처로 보이는 원본이거나 제외한 그림).</p>'; return; }
    var G = L.groups, g = G.groups[sid], cast = G.cast[g];
    var rs = L.res.filter(function (r) { return r.s === sid; });
    var h = '<div class="akv"><span>원본 ' + A.w + "×" + A.h + "</span><span>인물 " + c.p + "명</span><span>나이 느낌: " + esc(AGE[c.age] || c.age) + "</span><span>묶음: " + esc(G.names[g] || "-") + "</span><span>배역: " + (NM[cast] || "-") + "</span></div>";
    h += '<div class="agrid">';
    h += box(1, "포즈", "관절점", (A.k.length ? stick(A) : '<p class="hint">사람을 찾지 못해 막대 인형이 없습니다.</p>') + poseWarn(A, c) + "<p><small>카드:</small> " + esc(c.pose) + "</p><p><small>손:</small> " + esc(c.hand) + "</p>", true);
    h += box(2, "카메라 위치", "카드 값", cam(c) + "<p><small>빛:</small> " + esc(c.light) + "</p>");
    var cc = A.c, ct = cc ? "얼굴이 가로 <b>" + cc.col + "</b>, 세로 <b>" + cc.row + "</b> 3분의 1 구역. 인물이 화면 높이의 <b>" + Math.round(cc.hcov) + "%</b>, 너비의 <b>" + Math.round(cc.wcov) + "%</b>를 차지하고, 얼굴은 위에서 " + Math.round(cc.head) + "% 지점입니다." : "관절점이 없어 계산하지 못했습니다.";
    h += box(3, "구도", "관절점에서 계산", comp(A) + "<p>" + ct + "</p>", true);
    h += box(4, "주변 배경", "카드 값", "<p><small>배경:</small> " + esc(c.bg) + "</p><p><small>소품:</small> " + esc(c.props) + "</p>");
    h += box(5, "헤어스타일", "카드 값", "<p><b>" + esc(c.hair) + '</b></p><div class="arows r2">' + Object.keys(NM).map(function (w) { return "<div><span>" + NM[w] + "</span><span>" + FIX[w] + "</span></div>"; }).join("") + "</div><small>원본에서 가져올 것: 길이·묶음·흩날림·모자 / 인물이 지킬 것: 머리색·표지</small>");
    h += box(6, "의상과 분위기", "카드 값", "<p>" + esc(c.outfit) + "</p><p><small>노출 수위:</small> " + esc(c.expo) + "</p>");
    var r = A.r, mx = Math.max(r.sh || 0, r.hip || 0, r.torso || 0, r.leg || 0) || 1, rb = "";
    [["어깨너비", r.sh], ["엉덩이 너비", r.hip], ["어깨→엉덩이", r.torso], ["다리(엉덩이→발목)", r.leg]].forEach(function (x) { if (x[1]) rb += bar(x[0], x[1], mx, "px"); });
    var rn = []; if (r.sh && r.hip) rn.push("어깨 ÷ 엉덩이 = <b>" + (r.sh / r.hip).toFixed(2) + "</b>"); if (r.leg && r.torso) rn.push("다리 ÷ 상체 = <b>" + (r.leg / r.torso).toFixed(2) + "</b>");
    h += box(7, "신체 비율", "관절점에서 계산", (rb ? '<div class="arows">' + rb + "</div>" : "") + "<p>" + (rn.join(" · ") || "잘린 샷이라 일부만 잴 수 있습니다.") + " 생성 그림은 약 7두신 성인 비율로 적습니다.</p>", true);
    var s = A.s, sb = "";
    if (s) { sb = '<div class="arows">' + bar("색만으로 잰 값", s.c, 100, "%", "#adb5bd") + (s.i != null ? bar("관절점 영역 안", s.i, 100, "%") : "") + "</div>"; if (s.i != null) sb += "<p>부위별: " + Object.keys(s.p).map(function (k) { return k + " " + s.p[k]; }).join(" · ") + ". 색만으로 재면 배경·머리·옷까지 잡혀서, 숫자 하나로 수위를 가를 수 없습니다.</p>"; }
    h += box(8, "피부색 비율", "원본에서 계산", sb || '<p class="hint">계산하지 못했습니다.</p>', true);
    h += box(9, "감정", "카드 값", "<p><b>" + esc(c.expr) + ", 세기 " + esc(c.pct) + "%</b> — 시선: " + esc(c.gaze) + '</p><div class="abar"><i style="width:' + (+c.pct || 0) + '%;background:#f08c00"></i></div>');
    h += box(10, "화풍", "카드 값", "<p><b>" + esc(c.style) + "</b></p>");
    h += "</div>";
    // 결과와 프롬프트
    var P = window.ANP || {};
    h += '<div class="atabs">' + rs.map(function (x, i) { var w = x.w.map(function (y) { return NM[y]; }).join("·") + (x.w.indexOf(cast) >= 0 ? " ★배역" : ""); return '<button type="button" data-k="' + x.k + '" aria-pressed="' + (i === 0) + '">' + esc(w) + "</button>"; }).join("") + "</div>";
    rs.forEach(function (x, i) {
      var w = x.w.map(function (y) { return NM[y]; }).join("·");
      h += '<div class="apane" data-k="' + x.k + '"' + (i ? " hidden" : "") + '><div class="atwo"><figure class="res"><img loading="lazy" src="' + ROOT + "results/v6/img/" + x.k + '.webp" alt="' + esc(w) + ' 결과 컷"><figcaption><span class="lb">로컬 생성 · Qwen-Image-2.1</span> ' + esc(w) + " · " + x.t + "초</figcaption></figure><div>" +
        scoreLine(x.k) + (P[x.k] ? '<p class="hint">참고 그림: ' + x.refs.map(esc).join(" · ") + "</p>" + P[x.k].split("\n").map(line).join("") : '<p class="hint">프롬프트 줄은 <a href="' + ROOT + 'analysis.html#' + sid + '">구조 분해실</a>에서 볼 수 있습니다.</p>') + "</div></div></div>";
    });
    h += '<p class="hint">관리자용 페이지(기준선 포함 복사): <a href="https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/prompts/src_' + sid + '.html">src_' + sid + "</a></p>";
    el.innerHTML = h;
    Array.prototype.forEach.call(el.querySelectorAll(".atabs button"), function (b) {
      b.addEventListener("click", function () {
        Array.prototype.forEach.call(el.querySelectorAll(".atabs button"), function (x) { x.setAttribute("aria-pressed", x === b); });
        Array.prototype.forEach.call(el.querySelectorAll(".apane"), function (p) { p.hidden = p.dataset.k !== b.dataset.k; });
      });
    });
  };
})();
