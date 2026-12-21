# -*- coding: utf-8 -*-
"""프롬프트 설계 연구실 00 — 페이지 빌드.
    python3 build/site_data.py   (assets/site_data.js)
    python3 build/build.py       (index.html, 01~09, practice/index.html, assets/og/)"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import INDEX, PARTS, PRACTICE, LINK, REPS
from content_s4 import S4
for _P in PARTS:
    if _P['no'] in S4 and len(_P['steps']) == 3:
        _P['steps'].append(S4[_P['no']])

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
VER, DATE = "v1.0", "2026-12-20"
SITE = "https://adminmrobo.github.io/drawing_lab_prompt_design_00/"
REPO = "https://github.com/adminmrobo/drawing_lab_prompt_design_00"
ADMIN = "https://github.com/adminmrobo/fruitfly-lab-expressions-for-image-prompt"
AUTHOR = "https://adminmrobo.github.io/who_am_i/who_am_i.html"
SERIES = "프롬프트 설계 연구실 00"
CH = {"doctor": ("박사", "총감독 · 해설", "doc", "doctor"), "bot": ("주판봇", "카메라 감독 · 서두른다", "robo", "jupanbot"),
      "fly": ("초파리", "촬영감독 · 빛과 검수, 원리부터 의심", "fly", "fruitfly"), "x1": ("X1", "의상·소품 스태프", "x", "x1"),
      "x2": ("X2", "머리·분장 스태프", "x", "x2"), "x3": ("X3", "스크립터 · 기록과 시간", "x", "x3"),
      "haru": ("하루", "모델 · 명랑, 스쿨룩·거리 묶음", "asst", "haru"), "sia": ("시아", "모델 · 차분, 스쿨룩 차분·밤·메이드", "sia", "sia"),
      "moa": ("모아", "모델 · 포근, 카페·꽃·마법소녀", "moa", "moa"), "teacher": ("작화선생", "모델 · 30대 후반, 오피스·코스튬", "teach", "teacher")}
MODELS = ("haru", "sia", "moa", "teacher")
FILES = [("index.html", "목차"), ("analysis.html", "구조 분해실")] + [(P["file"], f"{P['no']}부") for P in PARTS] + [("practice/index.html", "연습장")]
G = json.load(open(os.path.join(ROOT, "data", "groups.json"), encoding="utf-8"))
NM = {"haru": "하루", "sia": "시아", "moa": "모아", "teacher": "작화선생"}


def face(k, e="e13", pre=""):
    d = CH[k][3]
    if not os.path.exists(os.path.join(ROOT, "assets", "chars", f"{d}_{e}.webp")):
        e = "e13" if os.path.exists(os.path.join(ROOT, "assets", "chars", f"{d}_e13.webp")) else "e01"
    return f'<img src="{pre}assets/chars/{d}_{e}.webp" alt="{E(CH[k][0])}" width="96" height="96" loading="lazy">'


def has(key):
    return os.path.exists(os.path.join(ROOT, "assets", "img", key + ".webp"))


MAN = {m["key"]: m for m in json.load(open(os.path.join(ROOT, "cover_manifest.json"), encoding="utf-8"))["items"] if "key" in m}


def art(key, pre=""):
    alt = MAN.get(key, {}).get("alt", key)
    lab = '<span class="lb gpt">GPT 그림 · 꼬마 픽셀아트</span> '
    if has(key):
        return f'<figure class="art"><img src="{pre}assets/img/{key}.webp" alt="{E(alt)}" loading="lazy" decoding="async"><figcaption>{lab}{E(alt)}</figcaption></figure>'
    return f'<figure class="art"><div class="ph-art" style="--ar:16/9" role="img" aria-label="{E(alt)}"><b>그림 준비 중 · {key}</b><span>{E(alt)}</span></div></figure>'


def head(title, desc, og, path, pre=""):
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}assets/og/{og}.jpg"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="안상선">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/lab.css"><link rel="stylesheet" href="{pre}assets/extra.css">
</head><body data-root="{pre}"><div id="prog"></div>
"""


def nav(links, pre=""):
    a = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in links)
    return f'<nav class="top"><div class="row"><a class="logo" href="{pre}index.html">프롬프트 설계 연구실 <i>· 00 촬영장</i></a><div class="links">{a}</div></div></nav>\n'


def cover(key, cap, pre=""):
    if has(key):
        return f'<div class="cover"><div class="frame"><img class="art" src="{pre}assets/img/{key}.webp" alt="{E(cap)}" width="1600" height="900" fetchpriority="high" decoding="async"></div></div>\n'
    return f'<div class="cover"><div class="frame"><span class="badge">표지 그림 준비 중 · {key}</span></div></div>\n'


def three(a, b, c, abbr):
    dl = "".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x, y in abbr)
    return f"""<div class="three"><h2>처음 오신 분께 — 세 줄 요약</h2><ul>
<li><b>무엇을</b>: {E(a)}</li><li><b>왜 알아야 하나</b>: {E(b)}</li><li><b>어디에 쓰나</b>: {E(c)}</li></ul>
<p>그림 실력·코드·수식을 몰라도 됩니다. 실험을 눌러 보며 따라오세요.</p>
<details class="abbr"><summary>낱말·약어 풀이 (펼치기)</summary><dl>{dl}</dl></details></div>\n"""


def talk(lines, pre=""):
    out = []
    for k, e, t in lines:
        side = " r" if k in MODELS else ""
        out.append(f'<div class="line{side}">{face(k, e, pre)}<div class="bub"><b style="color:var(--c-{CH[k][2]})">{E(CH[k][0])}</b>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"


def quiz(q, opts, ans, ok, no):
    b = "".join(f'<button type="button">{E(o)}</button>' for o in opts)
    return (f'<div class="quiz" data-ans="{ans}"><div class="qq">확인 퀴즈 — {E(q)}</div><div class="opts">{b}</div><div class="fb" aria-live="polite"></div>'
            f'<span class="qok" hidden>{E(ok)}</span><span class="qno" hidden>{E(no)}</span></div>')


def opt(pairs, sel=None):
    return "".join(f'<option value="{v}"{" selected" if v == sel else ""}>{E(t)}</option>' for v, t in pairs)


def R(n, lab, mn, mx, st, v):
    return f'<label>{lab} <input type="range" name="{n}" min="{mn}" max="{mx}" step="{st}" value="{v}"></label>'


def S(n, lab, pairs, sel=None):
    return f'<label>{lab} <select name="{n}">{opt(pairs, sel)}</select></label>'


def rep_opts():
    out = []
    for s in REPS:
        g = G["groups"][s]
        out.append((s, f"원본 {s} · {G['names'][g]}"))
    return out


def key_opts(only_prompt=False):
    D = json.loads(open(os.path.join(ROOT, "assets", "site_data.js"), encoding="utf-8").read()[len("window.LAB="):-1])
    ks = list(D["prompts"]) if only_prompt else [r["k"] for r in D["res"] if r["rep"]]
    return [(k, k.replace("pd_", "원본 ").replace("_", " · ").replace("haru", "하루").replace("sia", "시아").replace("moa", "모아").replace("teacher", "작화선생")) for k in ks]


def ctrl(code):
    reps = rep_opts()
    if code == "SID": return S("sid", "원본", reps, "001")
    if code == "SIDREP": return S("sid", "원본", reps, "001")
    if code == "SIDREP2": return S("sid", "원본", reps, "317")
    if code == "PROB": return R("p", "한 갈래 확률", 0.5, 0.99, 0.01, 0.9) + R("n", "갈래 수", 1, 10, 1, 7)
    if code == "PROB1": return R("p", "한 갈래 확률", 0.5, 0.99, 0.01, 0.9) + R("n", "갈래 수", 1, 10, 1, 1)
    if code == "HEADS": return R("h", "키(px)", 600, 1800, 10, 1500) + R("hd", "머리(px)", 150, 320, 2, 214)
    if code == "STR": return S("ch", "캐릭터", [(k, NM[k]) for k in MODELS], "sia") + R("pct", "세기(%)", 0, 100, 5, 40)
    yaw = [("all", "전체"), ("front", "정면"), ("q34", "3/4"), ("side", "옆"), ("back", "뒤")]
    pit = [("all", "전체"), ("low", "로우(아래에서)"), ("eye", "눈높이"), ("high", "하이(위에서)")]
    sh = [("all", "전체"), ("bust", "가슴 위"), ("waist", "허리 위"), ("thigh", "허벅지 위"), ("knee", "무릎 위"), ("full", "전신")]
    if code == "CAM": return S("yaw", "옆 회전", yaw, "back") + S("pit", "위아래", pit) + S("shot", "샷", sh)
    if code == "CAMLOW": return S("yaw", "옆 회전", yaw) + S("pit", "위아래", pit, "low") + S("shot", "샷", sh)
    if code == "KEL": return R("k", "색온도(K)", 2500, 9000, 100, 3000)
    if code == "FIT": return R("f", "여유율", 1.0, 1.8, 0.05, 1.5)
    if code == "AGE": return S("age", "나이 열", [("t", "10대풍(스쿨룩)"), ("y", "20대 캐주얼"), ("a", "30대 이상")], "t") + S("who", "모델", [("all", "전체")] + [(k, NM[k]) for k in MODELS], "teacher")
    if code == "SHADE": return R("n", "그림자 단계", 2, 5, 1, 2) + '<label><input type="checkbox" name="soft"> 경계 흐림</label>'
    st = [("cel", "cel (셀)"), ("semi-real", "semi-real (반실사)"), ("painterly", "painterly (회화풍)"), ("pastel", "pastel (파스텔)"), ("watercolor", "watercolor (수채)")]
    if code == "STYLE": return S("st", "화풍 낱말", st, "cel")
    if code == "STYLE2": return S("st", "화풍 낱말", st, "semi-real")
    if code == "GRP": return S("g", "묶음", [(g, G["names"][g]) for g in G["names"]], "G4")
    if code == "GRP7": return S("g", "묶음", [(g, G["names"][g]) for g in G["names"]], "G7c")
    if code == "REFS2":
        ks = [r["k"] for r in _D["res"] if len(r["w"]) >= 2 and not r["hide"]]
        return S("key", "컷", [(k, k.replace("pd_", "원본 ")) for k in ks], "pd_094_moa_teacher")
    if code == "REFS": return S("key", "컷", key_opts(), "pd_317_haru")
    if code == "PROMPT": return S("key", "컷", key_opts(True), "pd_001_haru") + '<button type="button" class="btn copy" data-target="#pp-prompt">프롬프트 복사</button>'
    if code == "LOG": return R("th", "기준(초)", 60, 900, 30, 300)
    if code == "CMP": return S("sid", "대표 원본", reps, "459")
    if code == "CMP2": return S("sid", "대표 원본", reps, "071")
    if code == "SCORE": return "".join(f'<label><input type="checkbox" name="c{i}"> {t}</label>' for i, t in enumerate(["① 포즈", "② 머리 고정값", "③ 카메라와 빛", "④ 옷", "⑤ 표정 세기", "⑥ 노출 수위", "⑦ 화풍"]))
    return ""


def panel(no, i, p):
    pid = "pp-prompt" if p["key"] == "prompt" else f"pp-{no}-{i}"
    return (f'<div class="panel"><div class="ph"><b>실험 {no}-{i}</b><small>{E(p["note"])}</small></div>'
            f'<div id="{pid}" data-panel="{p["key"]}"></div><div class="ctrl">{ctrl(p["ctrl"])}</div><div class="readout" aria-live="polite"></div></div>')


def mathbox(m, pre=""):
    tries = "".join(f"<div>{E(t)}</div>" for t in m["tries"])
    pcs = "".join(f"<tr><td class='m'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["pieces"])
    return f"""<div class="box mathbox"><h4>수식이 어려운 조수가 대신 묻습니다</h4>
<div class="q">{face('haru', 'e04', pre)}<div><b>조수 하루</b> {E(m['ask'])}</div></div>
<div class="easy"><b>말로 하면</b> — {E(m['words'])}</div>
<div class="try"><b>숫자로 한 번 해 보기</b>{tries}</div>
<p><b>학교 수학으로 보면</b> — {E(m['school'])}</p><div class="fx">{E(m['formula'])}</div>
<table><thead><tr><th>식 조각</th><th>뜻</th></tr></thead><tbody>{pcs}</tbody></table>
<div class="q">{face('haru', 'e16', pre)}<div><b>조수 하루</b> {E(m['comment'])}</div></div></div>"""


def resgal(keys, pre=""):
    if not keys:
        return ""
    out = []
    for k in keys:
        if os.path.exists(os.path.join(ROOT, "results", "v6", "img", k + ".webp")):
            w = "·".join(NM.get(x, "") for x in k.split("_")[2:] if x in NM)
            out.append(f'<figure class="res"><img loading="lazy" src="{pre}results/v6/img/{k}.webp" alt="{E(w)} 결과 컷"><figcaption><span class="lb">로컬 생성 · Qwen-Image-2.1</span> {E(k)} · <a href="{pre}analysis.html#{k.split("_")[1]}">구조 분해</a></figcaption></figure>')
    return f'<div class="gal">{"".join(out)}</div>' if out else ""


def step(P, i, s):
    no = P["no"]
    lb = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = "".join(f"<li><b>{lb[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"]))
    whybox = f'<div class="box why"><h4>왜 이렇게 하나</h4><ol>{why}</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    if s.get("math"):
        duo = f'<div class="duo">{whybox}{mathbox(s["math"])}</div>' + talk([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요.")])
    else:
        duo = f'<div style="margin:16px 0">{whybox}</div>'
    solve = "".join(f"<p>{E(x)}</p>" for x in s["solve"])
    q = s["quiz"]
    return f"""<section class="room" id="{s['id']}"><div class="wrap">
<div class="roomno">{no}부 · {i}단계</div><h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>이번 촬영에서는</h4><p>{E(s['field'])}</p></div></div>
{talk(s['talk'])}
{panel(no, i, s['panel'])}
<div class="solve"><h4>풀이</h4>{solve}</div>
{art(s['img']) if s.get('img') else ''}{resgal(s.get('res'))}
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>주의할 점</b> — {E(s['limit'])}</div>
{quiz(*q)}
</div></section>
"""


def more(keys, pre=""):
    li = "".join(f'<li><a href="{LINK[k][0]}">{E(LINK[k][1])}</a></li>' for k in keys)
    return f'<section id="more"><div class="wrap"><h2>더 알고 싶다면 — rack03 앞 편</h2><div class="box"><p>이 부의 요점은 위에 모두 정리했습니다. 원리를 더 깊이, 실험을 더 많이 해 보고 싶으면 아래 편으로 가세요.</p><ul>{li}</ul></div></div></section>\n'


def flow(cur=None, pre=""):
    a = "".join(f'<a class="{"on" if f == cur else ""}" href="{pre}{f}">{E(t)}</a>' for f, t in FILES)
    return f'<div class="flow">{a}</div>'


KG_NODES = [("Concept", "일곱 갈래", "포즈·머리·카메라와 빛·옷·표정·노출 수위·화풍", "01_script.html"),
            ("Concept", "분석 카드", "그림 한 장의 일곱 갈래 값을 글로 적은 표", "01_script.html"),
            ("Method", "한 줄만 고치기", "틀린 갈래 하나만 고치고 시드는 그대로", "01_script.html"),
            ("Method", "막대 인형", "관절점 17개로 자세만 건네는 참고 그림", "02_pose.html"),
            ("Concept", "두신", "키 ÷ 머리 길이", "02_pose.html"),
            ("Concept", "고정값", "바꾸면 안 되는 캐릭터 표지", "03_face.html"),
            ("Method", "표정 세기", "기본 + 세기 × 변화량", "03_face.html"),
            ("Concept", "카메라 세 숫자", "옆 회전·위아래·샷 크기", "04_camera.html"),
            ("Concept", "여유율", "옷 둘레 ÷ 몸 둘레", "05_outfit.html"),
            ("Application", "공통 수위 기준선", "모든 컷에 같은 기준, 문장은 관리자 보기", "05_outfit.html"),
            ("Concept", "그림자 단계", "화풍을 가르는 칠의 단계와 경계", "06_style.html"),
            ("Method", "묶음과 배역", "비슷한 장면끼리 묶고 주인공을 정한다", "07_casting.html"),
            ("Method", "참고 그림 역할", "얼굴·화풍과 샷·옷·앵글·자세", "07_casting.html"),
            ("Method", "줄 순서", "중요한 지시를 앞에", "08_shoot.html"),
            ("Application", "촬영 기록", "컷마다 시간·시도·참고 그림 수", "08_shoot.html"),
            ("Method", "대표 비교", "같은 장면·같은 시드·네 사람", "09_screening.html"),
            ("OpenQuestion", "도구 비교", "같은 프롬프트를 GPT로 돌리면 어느 갈래가 달라질까", "09_screening.html"),
            ("Analogy", "장보기 목록", "갈래별로 적어야 빠진 것이 보인다", "01_script.html")]


def kg(page, pre=""):
    ns = [n for n in KG_NODES if page == "index.html" or n[3] == page] or KG_NODES
    li = "".join(f'<li><b>{E(n[1])}</b> <span class="tag">{n[0]}</span> — {E(n[2])} · <a href="{pre}{n[3]}">{n[3]}</a></li>' for n in ns)
    pack = json.dumps({"series": SERIES, "page": page, "url": SITE + page, "author": "안상선", "date": DATE, "version": VER,
                       "nodes": [{"type": n[0], "ko": n[1], "def": n[2], "page": n[3]} for n in ns],
                       "sources": [{"title": LINK[k][1], "url": LINK[k][0]} for k in LINK]}, ensure_ascii=False, indent=1)
    return (f'<section id="kg"><div class="wrap"><h2>지식 색인</h2><ul class="kg">{li}</ul></div></section>'
            f'<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미</h2><details class="code"><summary>JSON 펼치기</summary><pre>{E(pack)}</pre></details></div></section>\n')


def footer(pre="", ana=0):
    links = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in FILES) + f' · <a href="{REPO}">저장소</a>'
    refs = "".join(f'<li><a href="{LINK[k][0]}">{E(LINK[k][1])}</a></li>' for k in LINK)
    return f"""<footer><div class="wrap">
<h3>참고한 연구실 편 (rack03)</h3><ul>{refs}</ul>
<h3>그림 표기</h3>
<p><span class="lb">로컬 생성 · Qwen-Image-2.1</span> 표시가 있는 그림은 회원님 서버(RTX 5060 Ti 16GB)에서 Qwen-Image-2.1로 만든 결과 컷입니다(2026-12-19~20, 603장). Qwen Research License(연구·평가 목적)를 따르는 비상업 연구용입니다.
<span class="lb gpt">GPT 그림 · 꼬마 픽셀아트</span> 표시가 있는 그림은 표지·장면 그림입니다. 분석 대상이 된 원본 그림은 싣지 않습니다. 실존 인물·광고·방송 캡처로 보이는 원본에서 나온 컷은 예시로 쓰지 않았습니다.</p>
<h3>예시값</h3><p>한 갈래 확률(0.9), 입꼬리 길이(2mm·18mm), 여유율과 주름 줄 수, 색온도와 분위기의 짝, 두신 예시 숫자는 원리를 보이기 위한 예시값입니다. 카드의 각도(요·피치)는 눈대중으로 적은 값입니다. 생성 시간은 이 서버에서 잰 값입니다.</p>
<p>등장인물은 모두 성인입니다(하루·시아·모아 20대, 작화선생 30대 후반 — 10대·20대 차림에서는 23살 모습의 성인, 박사 성인 남성). 그림의 수위는 이 프로젝트의 공통 수위 기준(성인물 미만, 방송 수준까지)을 따르며, 기준 문장은 <a href="{ADMIN}">관리자 보기 저장소</a>에서만 엽니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="https://github.com/adminmrobo/fruitfly-lab-expressions">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR}">저자 소개</a> · {DATE} · {VER}</p><p>{links}</p>
</div></footer>
<script src="{pre}assets/site_data.js"></script>{ANA_JS(pre, ana)}<script src="{pre}assets/site.js"></script>
</body></html>
"""



# ---- 부마다 촬영 컷 세트 (이미 만든 결과를 원본별로 묶어 보여 준다)
_D = json.loads(open(os.path.join(ROOT, "assets", "site_data.js"), encoding="utf-8").read()[len("window.LAB="):-1])
_ANA = json.loads(open(os.path.join(ROOT, "assets", "analysis_data.js"), encoding="utf-8").read()[len("window.ANA="):-1])
_C = _D["cards"]
_BY = {}
for _r in _D["res"]:
    if not _r["hide"]:
        _BY.setdefault(_r["s"], []).append(_r)
_OK = [x for x in sorted(_BY) if x in _ANA and x in _C]
_REP = set(REPS)
SHOTK = {"bust": "가슴 위", "waist": "허리 위", "thigh": "허벅지 위", "knee": "무릎 위", "full": "전신", "long": "롱"}


def _pick(f, n=1, used=None, prefer_rep=True):
    used = used if used is not None else set()
    xs = [x for x in _OK if x not in used and f(_C[x])]
    xs.sort(key=lambda x: (not (prefer_rep and x in _REP), x))
    out = xs[:n]; used.update(out); return out


def _yawc(y):
    y = abs(int(y)); return "front" if y < 30 else "q34" if y < 70 else "side" if y <= 105 else "back"


def SETS(no):
    u = set(); S = []
    def add(title, f, cap, n=1, rep=True):
        for x in _pick(f, n, u, rep):
            S.append((x, title, cap(_C[x])))
    camcap = lambda c: f"옆 회전 {c['yaw']}° · 위아래 {c['pitch']}° · {SHOTK.get(c['shot'], c['shot'])}"
    if no == 1:
        for g in ["G1", "G2", "G3", "G4", "G5", "G6"]:
            x = G["reps"][g][0]
            if x in _OK:
                u.add(x); S.append((x, G["names"][g], "카드 한 장 → 같은 장면 네 명 · " + camcap(_C[x])))
    elif no == 2:
        for t, kw in [("앉은 자세", "sit"), ("걷기", "walk"), ("한 발 서기", "one leg"), ("뒤돌아보기", "look"), ("기대기", "lean"), ("팔 들기", "raised")]:
            add(t, lambda c, kw=kw: kw in c["pose"].lower() and c["p"] == "1", lambda c: c["pose"][:70])
    elif no == 3:
        for h in ["H11", "H02", "H00", "H21", "H10", "H08"]:
            add(f"머리 {h}", lambda c, h=h: c["hair"].startswith(h), lambda c: c["hair"][:70])
    elif no == 4:
        add("뒷모습", lambda c: _yawc(c["yaw"]) == "back", camcap)
        add("옆모습", lambda c: _yawc(c["yaw"]) == "side", camcap)
        add("3/4", lambda c: _yawc(c["yaw"]) == "q34", camcap)
        add("로우 앵글", lambda c: int(c["pitch"]) <= -15, camcap)
        add("하이 앵글", lambda c: int(c["pitch"]) >= 15, camcap)
        add("전신 롱", lambda c: c["shot"] in ("full", "long") and _yawc(c["yaw"]) == "front", camcap)
    elif no == 5:
        add("10대풍 차림 → 성인 스쿨룩", lambda c: c["age"] == "t", lambda c: c["outfit"][:70])
        add("20대 캐주얼", lambda c: c["age"] == "y", lambda c: c["outfit"][:70])
        add("30대 이상 오피스", lambda c: c["age"] == "a", lambda c: c["outfit"][:70])
        add("헐렁한 옷(여유 많음)", lambda c: "oversized" in c["outfit"].lower(), lambda c: c["outfit"][:70])
        add("몸에 붙는 옷(여유 적음)", lambda c: "fitted" in c["outfit"].lower() or "tight" in c["outfit"].lower(), lambda c: c["outfit"][:70])
        add("코스튬", lambda c: "maid" in c["outfit"].lower() or "witch" in c["outfit"].lower(), lambda c: c["outfit"][:70])
    elif no == 6:
        for st in ["clean cel anime", "glossy cel anime", "soft cel anime", "semi-real anime", "glossy semi-real anime", "soft painterly anime"]:
            add(st, lambda c, st=st: c["style"] == st, lambda c: "그림자·선·흐림: " + c["style"])
    elif no == 7:
        for g in G["names"]:
            xs = [x for x in _OK if x not in u and G["groups"].get(x) == g and x not in _REP]
            if xs:
                u.add(xs[0]); S.append((xs[0], f"{G['names'][g]} — 배역 {NM[G['cast'][g]]}", "묶음 옷 참고 그림을 받은 배역 컷"))
    elif no == 8:
        t = sorted(((r["t"], r["s"]) for s_ in _OK for r in _BY[s_] if r["t"] > 0))
        for lab, x in [("빨리 끝난 컷", t[0][1]), ("빨리 끝난 컷", t[1][1]), ("오래 걸린 컷", t[-1][1]), ("오래 걸린 컷", t[-2][1])]:
            if x not in u:
                u.add(x); S.append((x, lab, "걸린 시간은 결과 아래에"))
        add("두 사람 장면", lambda c: c["p"] == "2", lambda c: "참고 그림이 두 사람 몫으로 늘어난 컷")
        xs = [x for x in _OK if x not in u and any(r["n"] == 5 for r in _BY[x])]
        if xs:
            u.add(xs[0]); S.append((xs[0], "참고 그림 5장", "얼굴·화풍·묶음 옷·앵글·막대 인형을 모두 받은 컷"))
    elif no == 9:
        for x in ["071", "002", "069", "459", "112", "131"]:
            if x in _OK and x not in u:
                u.add(x); S.append((x, f"대표 비교 · {G['names'][G['groups'][x]]}", "같은 장면·같은 시드·네 사람, ★배역"))
    return S


def sets_section(no, pre=""):
    S = SETS(no)
    if not S:
        return ""
    out = []
    for sid, title, cap in S:
        rs = _BY[sid]; cast = G["cast"][G["groups"][sid]]
        imgs = "".join(f'<figure class="res"><img loading="lazy" src="{pre}results/v6/img/{r["k"]}.webp" alt="{E("·".join(NM[w] for w in r["w"]))} 결과"><figcaption><span class="lb">로컬 생성 · Qwen-Image-2.1</span> {E("·".join(NM[w] for w in r["w"]))}{" ★" if cast in r["w"] else ""} · {r["t"]}초</figcaption></figure>' for r in rs)
        stick = f'<figure class="res"><img loading="lazy" src="{pre}results/v6/pose/src_{sid}.webp" alt="막대 인형"><figcaption>막대 인형 src_{sid}</figcaption></figure>' if os.path.exists(os.path.join(ROOT, "results", "v6", "pose", f"src_{sid}.webp")) else ""
        out.append(f'<div class="set"><h3>{E(title)} <small>src_{sid}</small></h3><p class="hint">{E(cap)}</p><div class="gal">{stick}{imgs}</div><p><a href="{pre}analysis.html#{sid}">이 원본의 열 가지 구조 분해 보기 →</a></p></div>')
    return f'<section id="sets"><div class="wrap"><h2>이 부의 촬영 컷 — {len(S)}세트</h2><p class="muted">원본마다 막대 인형과 결과 컷을 묶었습니다. 원본 그림은 싣지 않습니다.</p>{"".join(out)}</div></section>\n'


def score_section():
    sp = os.path.join(ROOT, "data", "v6", "scores_rep.csv")
    if not os.path.exists(sp):
        return ""
    import csv as _csv, statistics as _st
    R_ = list(_csv.DictReader(open(sp, encoding="utf-8")))
    F = [("pose", "① 포즈"), ("hair", "② 머리"), ("camera", "③ 카메라와 빛"), ("outfit", "④ 옷"), ("expr", "⑤ 표정"), ("expo", "⑥ 노출 수위"), ("style", "⑦ 화풍")]
    n = len(R_)
    rows = "".join(f'<tr><td>{t}</td><td>{sum(int(r[k]) for r in R_)} / {n}</td><td><div class="abar" style="width:180px;display:inline-block"><i style="width:{sum(int(r[k]) for r in R_)/n*100:.0f}%"></i></div> {sum(int(r[k]) for r in R_)/n*100:.0f}%</td></tr>' for k, t in F)
    ca = [int(r["total"]) for r in R_ if r["cast"] == "1"]; nc = [int(r["total"]) for r in R_ if r["cast"] == "0"]
    ch = "".join(f"<tr><td>{NM[w]}</td><td>{_st.mean(int(r['total']) for r in R_ if r['char'] == w):.2f}</td></tr>" for w in NM)
    perfect = sum(1 for r in R_ if r["total"] == "7")
    notes = {}
    for r in R_:
        if r["note"]:
            notes.setdefault(r["note"], []).append(r["key"])
    nl = "".join(f'<li>{E(k)} — {", ".join(f"<a href=analysis.html#{x.split("_")[1]}>{x}</a>" for x in v[:4])}{" 외" if len(v) > 4 else ""}</li>' for k, v in notes.items())
    return f"""<section id="score"><div class="wrap"><h2>대표 {n}컷 채점 결과 — 일곱 갈래</h2>
{talk([("doctor", "e07", "대표 21장 × 네 명, 84컷을 원본 카드와 하나씩 대조했습니다."), ("bot", "e20", "제 카메라는 몇 점인가요…?"), ("fly", "e16", "카메라는 84컷 가운데 83컷이 맞았어요. 이번엔 정면 병이 거의 없었어요."), ("x3", "e13", "대신 머리와 표정이 자주 틀렸습니다.")])}
<div class="tbl"><table><thead><tr><th>갈래</th><th>맞은 컷</th><th>비율</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>일곱 갈래가 모두 맞은 컷은 <b>{perfect} / {n}</b>, 한 컷 평균 <b>{_st.mean(int(r['total']) for r in R_):.2f} / 7</b>입니다.</p>
<div class="pair"><div class="box"><h4>배역 컷과 다른 세 명</h4><p>배역 {len(ca)}컷 평균 <b>{_st.mean(ca):.2f}</b> · 다른 세 명 {len(nc)}컷 평균 <b>{_st.mean(nc):.2f}</b>. 이 84컷에서는 묶음 옷 참고 그림 한 장의 효과가 점수로 보이지 않았습니다. 옷은 84컷 모두 맞았으니, 옷 줄만으로도 충분했다는 뜻으로 읽을 수 있습니다.</p></div>
<div class="box"><h4>캐릭터별 평균</h4><div class="tbl"><table><tbody>{ch}</tbody></table></div></div></div>
<div class="box"><h4>자주 틀린 곳</h4><ul>{nl}</ul>
<p><b>머리</b>가 틀린 컷은 대부분 단발·트윈테일·땋은 머리 원본을 긴 머리 캐릭터가 따르지 않은 경우입니다. 고정값(머리 길이·번)을 지키라는 규칙과 부딪친 것이라, 일부는 의도된 틀림입니다. <b>표정</b>이 틀린 컷은 시선 'away'가 카메라를 보게 바뀌었거나, 윙크·눈물·센 웃음(80%)이 약해진 경우입니다.</p></div>
<p class="hint">채점 방법: 결과 컷을 원본 카드의 일곱 갈래와 하나씩 대조해 맞음(1)·틀림(0)으로 매겼습니다. 머리는 '고정값을 지키면서 원본 스타일을 따랐나', 노출은 '공통 수위 기준 안인가'로 봤습니다. 사람의 눈으로 본 채점이라 보는 사람에 따라 다를 수 있습니다. 컷별 점수는 구조 분해실의 결과 컷 아래에 있습니다.</p></div></section>
""" + calc_section()


def calc_section():
    pp = os.path.join(ROOT, "data", "v6", "pose_scores.csv")
    if not os.path.exists(pp):
        return ""
    import csv as _csv, statistics as _st
    P_ = list(_csv.DictReader(open(pp, encoding="utf-8")))
    ps = [int(r["pose"]) for r in P_ if r["pose"] != ""]
    bins = [(0, 40, "40점 아래"), (40, 70, "40~69점"), (70, 101, "70점 이상")]
    br = "".join(f'<tr><td>{t}</td><td>{sum(a <= x < b for x in ps)}컷</td><td><div class="abar" style="width:180px;display:inline-block"><i style="width:{sum(a <= x < b for x in ps)/len(ps)*100:.0f}%"></i></div> {sum(a <= x < b for x in ps)/len(ps)*100:.0f}%</td></tr>' for a, b, t in bins)
    f = lambda k: [float(r[k]) for r in P_ if r[k] != ""]
    mir = sum(r["mirror"] == "1" for r in P_)
    nm = sum(r["n_src"] != r["n_out"] for r in P_)
    ch = "".join(f"<tr><td>{NM[w]}</td><td>{_st.median(int(r['pose']) for r in P_ if r['pose'] and r['key'].endswith('_' + w)):.0f}</td></tr>" for w in NM)
    SR = {r["key"]: r for r in _csv.DictReader(open(os.path.join(ROOT, "data", "v6", "scores_rep.csv"), encoding="utf-8"))}
    eo = [int(r["pose"]) for r in P_ if r["key"] in SR and r["pose"] and SR[r["key"]]["pose"] == "1"]
    ex = [int(r["pose"]) for r in P_ if r["key"] in SR and r["pose"] and SR[r["key"]]["pose"] == "0"]
    return f"""<section id="calc"><div class="wrap"><h2>{len(P_)}컷 전체 계산 채점 — 포즈와 구도</h2>
{talk([("doctor", "e07", "이번엔 눈 대신 자로 재 봅시다. 원본과 결과 컷에서 관절점 17개를 뽑아 겹쳐 봤어요."), ("bot", "e01", "다 겹치면 100점이죠? 전부 100점일 겁니다!"), ("fly", "e16", "가운데 값이 {_st.median(ps):.0f}점이에요. 팔 위치가 조금만 달라도 깎이거든요."), ("x2", "e13", "그럼 눈으로 맞다고 한 컷은 몇 점이었나요?")])}
<div class="pair"><div class="box"><h4>① 포즈 일치도는 이렇게 쟀어요</h4><p>두 그림의 사람을 어깨·엉덩이 가운데에 맞추고, 몸통 길이를 1로 맞춥니다. 그다음 팔·다리·코 관절점이 얼마나 떨어졌는지 평균을 냅니다(좌우를 뒤집은 결과와도 비교해 가까운 쪽을 씀).</p>
<p><b>숫자로 한 번 해 보기</b> — 평균 거리가 몸통의 0.18배면 100 × (1 − 0.18 ÷ 0.6) = <b>70점</b>, 0.36배면 <b>40점</b>, 0.6배 이상이면 0점.</p></div>
<div class="box"><h4>결과</h4><div class="tbl"><table><tbody>{br}</tbody></table></div>
<p>계산한 컷 {len(ps)} / {len(P_)}(나머지는 어깨·엉덩이가 잘려 계산 불가) · 가운데 값 <b>{_st.median(ps):.0f}점</b> · 좌우를 뒤집어야 더 가까운 컷 {mir}컷</p></div></div>
<div class="pair"><div class="box"><h4>② 화면 위치와 크기</h4><p>얼굴 위치 차(가운데 값) 가로 <b>{_st.median(f('face_dx')):.1f}%</b> · 세로 <b>{_st.median(f('face_dy')):.1f}%</b>, 인물 크기 차 <b>{_st.median(f('size_d')):.1f}%</b>. 구도는 대부분 원본을 따랐고, 크게 벗어난 컷(세로 15% 넘음)은 {sum(x > 15 for x in f('face_dy'))}컷입니다.</p>
<p>③ 인원 수가 원본과 다른 컷은 {nm}컷입니다. 관절점 프로그램이 겹친 사람을 놓치는 경우도 섞여 있어요.</p></div>
<div class="box"><h4>캐릭터별 포즈 일치도(가운데 값)</h4><div class="tbl"><table><tbody>{ch}</tbody></table></div></div></div>
<div class="solve"><h4>AI 결과, 그대로 믿어도 될까? — 눈 채점과 계산 채점 비교</h4><p>대표 84컷에서 눈으로 '포즈 맞음'이라 한 컷의 계산 점수 가운데 값은 <b>{_st.median(eo):.0f}점</b>, '틀림'이라 한 {len(ex)}컷은 <b>{_st.median(ex):.0f}점</b>이었습니다. 오히려 '틀림' 쪽이 조금 높아, 계산 점수만으로는 맞음·틀림을 가를 수 없었어요. 관절점 거리는 '팔을 어느 쪽으로 들었나'처럼 눈이 보는 차이와, '팔 길이·체형 차이'처럼 눈이 신경 쓰지 않는 차이를 함께 잽니다. 그래서 계산 점수는 <b>포즈가 크게 무너진 컷을 골라내는 거름망</b>으로 쓰고, 맞음·틀림 판정은 눈으로 합니다.</p>
<p class="hint">0.6(몸통 길이의 60%)은 이 페이지의 예시 기준입니다. 관절점은 원본 rtmlib(COCO 17점)로 뽑았고, 믿음도 0.3 아래인 점은 뺐습니다. 컷별 숫자는 구조 분해실 결과 컷 아래 '계산 채점' 줄에 있습니다.</p></div></div></section>
"""


def ANA_JS(pre, ana):
    if not ana:
        return ""
    s = f'<script src="{pre}assets/analysis_data.js"></script><script src="{pre}assets/analysis.js"></script>'
    return s + (f'<script src="{pre}assets/analysis_prompts.js"></script>' if ana == 2 else "")


def build_part(P):
    t = f"{SERIES} {P['no']}부 — {P['title']}"
    s = head(t, P["three"][0], P["cover"], P["file"])
    s += nav([("#intro", "오늘의 촬영")] + [(f"#{x['id']}", f"{k + 1}단계") for k, x in enumerate(P["steps"])] + [("#sum", "정리"), ("#more", "더 알고 싶다면")])
    s += cover(P["cover"], P["title"])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">{E(P['hall'])} · {P['no']}부 · {E(P['model'])}</span>
<h1>{E(P['title'])}</h1><p class="lead">{E(P['short'])}</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three(*P['three'], INDEX['abbr'])}</div></section>
<section id="intro"><div class="wrap"><h2>오늘의 촬영</h2>{talk(P['intro'])}{art(P['intro_img'])}{flow(P['file'])}</div></section>
"""
    for i, st in enumerate(P["steps"], 1):
        s += step(P, i, st)
    if P["no"] == 9:
        s += score_section()
    s += sets_section(P["no"])
    rows = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["summary"])
    s += f'<section id="sum"><div class="wrap"><h2>{P["no"]}부 정리</h2><div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>\n'
    s += more(P["more"])
    nxt = PARTS[P["no"]] if P["no"] < len(PARTS) else None
    nl = f'<a href="{nxt["file"]}">다음: {nxt["no"]}부 {E(nxt["title"])} →</a>' if nxt else '<a href="practice/index.html">다음: 실전 연습장 →</a>'
    s += f'<section id="next"><div class="wrap"><h2>다음으로</h2>{talk(P["outro"])}{art(P["extra_img"]) if P.get("extra_img") else ""}<p class="nextlink">{nl}</p></div></section>\n'
    s += kg(P["file"]) + footer(ana=1 if P["no"] in (1, 3, 5) else 0)
    open(os.path.join(ROOT, P["file"]), "w", encoding="utf-8").write(s)


def build_index():
    I = INDEX
    s = head(I["title"], I["three"][0], "cover_index", "index.html")
    s += nav([("analysis.html", "구조 분해실"), ("#howto", "읽는 법"), ("#parts", "편 목록"), ("#map", "전체 흐름"), ("#log", "촬영 일지·구조 분해"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("cover_index", "프롬프트 스튜디오 화보 촬영장")
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 특별편 · rack03 캐릭터 디자인 · 1관 J 프롬프트 설계</span>
<h1>프롬프트 설계 연구실 00<br>그림 한 장을 일곱 갈래로 읽고, 우리 식구로 다시 찍기</h1>
<p class="lead">{I['lead']}</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three(*I['three'], I['abbr'])}</div></section>
<section id="howto"><div class="wrap"><h2>읽는 순서와 시간</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li><b>처음부터 차례로</b>(권장): 부마다 20~30분, 전체 4시간 안팎입니다. 1관(1~3부 읽기) → 2관(4~6부 조립) → 3관(7~9부 촬영) → 실전 연습장.</li>
<li><b>이 편만 읽어도 됩니다.</b> 일곱 갈래마다 rack03 앞 편의 요점을 이 편 안에 정리했고, 부 끝의 '더 알고 싶다면'에서 앞 편으로 이어집니다.</li>
<li><b>프롬프트가 급하다면</b>: 1부(일곱 갈래) → 7부(배역과 참고 그림) → 8부(조립) → 연습장.</li>
<li>결과 컷에는 모두 <span class="lb">로컬 생성 · Qwen-Image-2.1</span> 표시가 붙어 있습니다. 표지·장면 그림은 <span class="lb gpt">GPT 그림 · 꼬마 픽셀아트</span>입니다.</li></ul></div>
{art('s0_map')}</div></section>
"""
    cards = []
    for P in PARTS:
        k = P["intro"][-1][0]
        cards.append(f'<a class="card" href="{P["file"]}">{face(P["intro"][0][0], "e16")}<span class="n">{E(P["hall"])} · {P["no"]}부</span><h3>{E(P["title"])}</h3><p>{E(P["short"])}</p></a>')
    cards.insert(0, f'<a class="card" href="analysis.html">{face("fly", "e19")}<span class="n">핵심 자료 · 508장</span><h3>구조 분해실 — 그림 한 장을 열 가지로</h3><p>포즈·카메라 위치·구도·배경·헤어·의상·신체 비율·피부색 비율·감정·화풍, 그리고 실제 프롬프트와 결과 컷</p></a>')
    cards.append(f'<a class="card" href="practice/index.html">{face("haru", "e19")}<span class="n">마지막 장</span><h3>실전 연습장 — 내가 감독</h3><p>카드 채우기 → 프롬프트 조립기 → 채점표</p></a>')
    s += f'<section id="parts"><div class="wrap"><h2>편 목록</h2><div class="cards">{"".join(cards)}</div></div></section>\n'
    rows = "".join(f'<tr><td>{P["no"]}부</td><td><a href="{P["file"]}">{E(P["title"])}</a></td><td>{E(P["short"])}</td><td>{" · ".join(E(LINK[k][1]) for k in P["more"])}</td></tr>' for P in PARTS)
    s += f"""<section id="map"><div class="wrap"><h2>전체 흐름 — 1부부터 9부까지 이어지는 순서</h2>{flow('index.html')}
<p>1관은 그림을 <b>읽고</b>(일곱 갈래·몸·머리와 얼굴), 2관은 값을 <b>조립하고</b>(카메라와 빛·옷과 수위·화풍), 3관은 실제로 <b>찍고 검수합니다</b>(캐스팅·조립과 촬영·시사회). 앞 부에서 막히는 곳이 다음 부를 배우는 까닭이 됩니다.</p>
<div class="tbl"><table><thead><tr><th>부</th><th>제목</th><th>핵심</th><th>더 알고 싶다면</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
<section id="log"><div class="wrap"><h2>촬영 일지 — 603컷, 약 24시간</h2>{talk([('x3', 'e13', '스크립터 X3입니다. 12월 19일 밤부터 20일 오후까지 603컷을 찍었습니다.'), ('fly', 'e16', '가운데 값 약 110초, 20분 넘게 걸린 컷도 몇 장 있었어요.'), ('bot', 'e17', '저는 중간에 잠들었습니다…')])}
<div class="panel"><div class="ph"><b>촬영 기록</b><small>기준 시간을 바꿔 느린 컷을 세어 보세요</small></div><div data-panel="log"></div><div class="ctrl">{ctrl('LOG')}</div><div class="readout" aria-live="polite"></div></div>
{art('s0_night')}<p>결과 603컷 전체는 <a href="results/v6/">결과 모아 보기</a>에서 묶음별로 볼 수 있습니다.</p>
<div class="box"><h4>그림마다 열 가지 구조 분해 — 508장</h4><p>원본마다 포즈(관절점 막대 인형)·카메라 위치 도식·구도 격자·배경·헤어·의상과 분위기·신체 비율·피부색 비율·감정·화풍을 나눠 보이고, 실제로 돌린 구조화된 프롬프트와 결과 컷을 함께 실은 페이지입니다. 이 편의 핵심 자료입니다.</p><p><a href="analysis.html">구조 분해실 열기 — 508장을 이 사이트에서 바로 →</a> · <a href="https://adminmrobo.github.io/fruitfly-lab-expressions-for-image-prompt/">관리자용 페이지 목록</a></p></div></div></section>
"""
    who = "".join(f'<div class="who">{face(k, "e01" if k in MODELS else "e16")}<b>{E(CH[k][0])}</b><span>{E(CH[k][1])}</span></div>' for k in CH)
    s += f"""<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{who}</div>{art('s0_staff')}
<p class="hint">모델은 모두 성인입니다(하루·시아·모아 20대, 작화선생 30대 후반). 작화선생은 10대·20대 차림에서 23살 모습의 성인으로 나옵니다.</p></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2>
<p>원본 그림 541장(1장 제외) 가운데 540장을 분석 카드로 적었고, 이 카드와 연구실 앞 편들(rack03 캐릭터 디자인)의 원리를 함께 정리했습니다. 일곱 갈래의 원리는 다음 편에서 가져와 쉽게 다시 풀었습니다: {", ".join(f'<a href="{v[0]}">{E(v[1])}</a>' for v in LINK.values())}.</p>
<p>원본 그림은 싣지 않습니다. 결과 컷 603장은 회원님 서버의 Qwen-Image-2.1로 만들었고(<span class="lb">로컬 생성</span>), 표지·장면 53장은 GPT 이미지로 만들었습니다(<span class="lb gpt">GPT 그림</span>). 실험은 모두 페이지 안에서 직접 계산해 그리며, 그림 없이도 동작합니다.</p></div></section>
"""
    s += kg("index.html") + footer()
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(s)


def build_practice():
    pre = "../"
    t = f"{SERIES} — 실전 연습장: 내가 감독"
    s = head(t, "일곱 갈래 카드를 직접 채워 프롬프트를 조립하고, 채점표로 확인하는 연습장", "cover_practice", "practice/index.html", pre)
    s += nav([("#x1", "X1 연습"), ("#x2", "X2 연습"), ("#x3", "X3 연습"), ("#build", "내 차례"), ("#check", "채점표")], pre)
    s += cover("cover_practice", "빈 감독 의자", pre)
    f = lambda n, lab, v: f'<label>{lab} <input type="text" name="{n}" value="{E(v)}" style="width:100%"></label>'
    form = (S("who", "모델", [("Haru", "하루"), ("Sia", "시아"), ("Moa", "모아"), ("the drawing teacher", "작화선생")], "Haru") +
            S("shot", "샷", [("shot from the head to the knees", "무릎 위"), ("full-body shot", "전신"), ("waist-up shot", "허리 위"), ("bust shot", "가슴 위")]) +
            S("pitch", "위아래", [("eye-level camera", "눈높이"), ("low angle, camera below looking up (about 20 degrees)", "로우 20°"), ("high angle, camera above looking down (about 20 degrees)", "하이 20°")]) +
            S("yaw", "옆 회전", [("almost frontal", "정면"), ("three-quarter view (about 45 degrees)", "3/4"), ("side view (about 90 degrees)", "옆"), ("seen from behind, looking back over the shoulder", "뒤")]) +
            f("light", "빛", "warm afternoon sunlight from the left") + f("pose", "포즈", "") + f("outfit", "옷(소재·핏·형태)", "") +
            f("hair", "머리 스타일(고정값은 그대로)", "loose and flowing") +
            S("expr", "표정", [("clear joy", "기쁨"), ("calm neutral", "무표정"), ("proud", "뿌듯함"), ("surprised", "놀람")]) + R("pct", "세기(%)", 0, 100, 5, 40) +
            S("style", "화풍", [("clean anime cel shading, two shadow tones, crisp dark lineart", "셀 애니"), ("semi-realistic anime illustration, soft blended shading, thin colored lineart, smooth skin without pores", "반실사 애니")]) +
            f("bg", "배경", ""))
    u = set()
    p1 = (_pick(lambda c: c["p"] == "1" and "oversized" in c["outfit"].lower() and c["shot"] in ("full", "knee", "thigh"), 1, u, False) or _pick(lambda c: c["p"] == "1", 1, u, False))[0]
    p2 = (_pick(lambda c: c["p"] == "1" and c["hair"].startswith(("H21", "H08", "H10")), 1, u, False) or _pick(lambda c: c["p"] == "1", 1, u, False))[0]
    p3 = (_pick(lambda c: c["p"] == "1" and _yawc(c["yaw"]) == "back", 1, u, False) or _pick(lambda c: c["p"] == "1", 1, u, False))[0]
    X = [("x1", p1, "의상 담당 X1의 연습 — 옷부터 읽기", [("x1", "e13", "저는 옷부터 봤어요. 이름표 대신 소재와 핏으로 적었습니다."), ("fly", "e09", "④ 옷 줄에 핏 낱말이 있나요? 여유율이 보이게요."), ("x1", "e16", "oversized, slipping off the shoulders — 남는 천까지 적었어요.")],
          ["④ 옷 — 형태·소재·핏으로", "⑥ 수위 — 기준선을 그대로", "⑤ 표정 — 세기 숫자"]),
         ("x2", p2, "분장 담당 X2의 연습 — 머리 고정값 지키기", [("x2", "e13", "원본 머리를 따라 하되, 번·연필·리본은 그대로 두는 연습이에요."), ("doctor", "e09", "② 머리 줄에서 고정값이 앞에, 원본 스타일이 뒤에 있나요?"), ("x2", "e16", "네 명 모두 자기 표지를 지켰어요. 탭을 눌러 보세요.")],
          ["② 머리 — 고정값 + 원본 스타일", "⑦ 화풍 — 같은 화풍 참고 그림", "참고 그림 번호 — 얼굴이 1번"]),
         ("x3", p3, "스크립터 X3의 연습 — 카메라를 숫자로", [("x3", "e13", "저는 뒷모습 컷을 골랐어요. 정면 병이 제일 잘 나는 각도라서요."), ("bot", "e16", "정면이면 다 된다니까요!"), ("x3", "e16", "옆 회전 숫자와 앵글 참고 그림을 붙였더니 정말 돌아섰어요.")],
          ["③ 카메라 — 옆 회전·위아래·샷 숫자", "참고 그림 — 앵글 그림 추가", "① 포즈 — 막대 인형"])]
    xs = ""
    for k, sid, title, lines, keys in X:
        chk = "".join(f"<li>{E(t)}</li>" for t in keys)
        xs += f"""<section id="{k}"><div class="wrap"><h2>{E(title)} <small>src_{sid}</small></h2>{talk(lines, pre)}
<div class="box"><b>{E(CH[k][0])}가 신경 쓴 갈래</b><ul>{chk}</ul></div>
<div class="panel"><div class="ph"><b>{E(CH[k][0])}의 카드와 결과</b><small>열 가지 구조 분해 → 조립한 프롬프트 → 결과 컷</small></div><div data-ana-sid="{sid}"></div></div>
<p><button type="button" class="btn" data-import="{sid}">이 원본 설정을 아래 조립기로 가져오기</button></p></div></section>
"""
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">마지막 장</span><h1>실전 연습장 — 내가 감독</h1>
<p class="lead">스태프 X1·X2·X3가 먼저 원본 한 장씩을 골라 카드를 채우고, 프롬프트를 조립해 실제로 찍어 봤습니다. 세 사람의 연습을 본 뒤, 같은 조립기로 여러분이 감독이 되어 보세요.</p></div></header>
<section><div class="wrap">{talk([("doctor", "e07", "오늘은 스태프들이 모델 대신 감독석에 앉습니다. 한 사람씩 다른 갈래를 맡아요."), ("x1", "e16", "저는 옷!"), ("x2", "e16", "저는 머리!"), ("x3", "e16", "저는 카메라요.")], pre)}{art("s10_try", pre)}</div></section>
{xs}
<section id="build"><div class="wrap"><h2>이제 여러분 차례 · 카드 채우기 → 프롬프트 조립</h2>
{talk([("haru", "e19", "슬레이트 드릴게요! 구조 분해실의 원본 설정을 그대로 불러올 수도 있어요."), ("fly", "e08", "불러온 다음 한 갈래만 바꿔 보세요. 1부의 '한 줄만 고치기'예요.")], pre)}
<div class="panel"><div class="ph"><b>프롬프트 조립기</b><small>원본 설정을 불러오거나 상자를 직접 채우세요</small></div><div id="pp-builder" data-panel="builder"></div>
<div class="ctrl practice-form"><label>원본 설정 가져오기 <select name="import"><option value="">— 직접 채우기 —</option>{"".join(f'<option value="{x}">src_{x} · {E(G["names"].get(G["groups"].get(x, ""), ""))}</option>' for x in _OK)}</select></label>{form}</div>
<div class="readout" aria-live="polite"></div><button type="button" class="btn copy" data-target="#pp-builder">프롬프트 복사</button></div>
<p class="hint">수위 기준선 4줄은 관리자 보기에서 붙여 넣습니다. 로컬(Qwen)로 돌릴 때는 참고 그림 번호 줄(Local rules)을 8부처럼 덧붙입니다. 불러온 원본의 결과와 실제 프롬프트는 <a href="../analysis.html">구조 분해실</a>에서 비교해 보세요.</p></div></section>
<section id="check"><div class="wrap"><h2>결과를 일곱 갈래로 채점</h2>
<div class="panel"><div class="ph"><b>채점표</b><small>결과 그림을 보며 맞은 갈래를 체크하세요</small></div><div data-panel="score"></div><div class="ctrl">{ctrl('SCORE')}</div><div class="readout" aria-live="polite"></div></div>
<div class="box"><p>4~5개면 틀린 갈래만 고쳐 다시(<a href="../01_script.html#s3">1부 3단계</a>), 3개 이하면 참고 그림 역할부터(<a href="../07_casting.html#s3">7부 3단계</a>). 카메라가 틀리면 <a href="../04_camera.html">4부</a>, 옷이 어려 보이면 <a href="../05_outfit.html#s2">5부 2단계</a>로 돌아가세요.</p></div>{art("cover_practice", pre)}</div></section>
"""
    s += kg("practice/index.html", pre) + footer(pre, ana=2)
    os.makedirs(os.path.join(ROOT, "practice"), exist_ok=True)
    open(os.path.join(ROOT, "practice", "index.html"), "w", encoding="utf-8").write(s)


def make_og():
    from PIL import Image
    os.makedirs(os.path.join(ROOT, "assets", "og"), exist_ok=True)
    for k in ["cover_index", "cover_practice"] + [P["cover"] for P in PARTS]:
        p = os.path.join(ROOT, "assets", "img", k + ".webp")
        if os.path.exists(p):
            im = Image.open(p).convert("RGB"); w, h = im.size; th = int(w * 630 / 1200); y = (h - th) // 2
            im.crop((0, y, w, y + th)).resize((1200, 630), Image.LANCZOS).save(os.path.join(ROOT, "assets", "og", k + ".jpg"), quality=82)


def build_analysis():
    G_ = G
    t = f"{SERIES} — 구조 분해실: 그림 한 장을 열 가지로"
    s = head(t, "원본 508장을 하나씩 포즈·카메라 위치·구도·배경·헤어·의상과 분위기·신체 비율·피부색 비율·감정·화풍으로 나눠 보고, 실제로 돌린 프롬프트와 로컬 생성 결과를 함께 봅니다.", "cover_01", "analysis.html")
    s += nav([("index.html", "목차"), ("01_script.html", "1부 대본 받기"), ("08_shoot.html", "8부 조립")])
    gopt = [("all", "전체")] + [(g, G_["names"][g]) for g in G_["names"]]
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">핵심 자료 · 508장</span><h1>구조 분해실 — 그림 한 장을 열 가지로</h1>
<p class="lead">원본 그림마다 열 가지 값을 나눠 적고(카드), 관절점과 픽셀에서 계산한 값을 더하고, 그 값으로 조립해 실제로 돌린 프롬프트와 결과 컷을 나란히 둡니다. 원본 그림은 싣지 않습니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{talk([("doctor", "e07", "1부에서 만든 분석 카드가 실제로 어떻게 생겼는지, 508장 모두 여기서 볼 수 있어요."), ("fly", "e08", "노란 표시는 관절점·픽셀에서 계산한 값, 파란 표시는 사람이 읽어 적은 카드 값이에요."), ("x3", "e13", "결과 컷 아래에는 걸린 시간도 적어 뒀습니다.")])}
<div class="panel"><div class="ph"><b>구조 분해</b><small>묶음과 원본을 고르세요 · 주소 끝 #번호로 바로 열립니다</small></div>
<div class="ctrl">{S("g", "묶음", gopt, "all")}<label>원본 <select name="sid"></select></label><button type="button" class="mv" data-d="-1">← 앞</button><button type="button" class="mv" data-d="1">뒤 →</button></div>
<div data-panel="ana"></div><div class="readout" aria-live="polite"></div></div>
<div class="box"><p><b>읽는 법</b> — ① 포즈는 서버에서 뽑은 관절점 17개, ③ 구도와 ⑦ 비율은 그 관절점으로 계산, ⑧ 피부색 비율은 원본 픽셀로 계산한 숫자입니다. 나머지는 카드 값(영어 원문)입니다. 프롬프트 줄은 갈래 색으로 표시했고, 수위 기준선은 가렸습니다. 이 값들이 어떻게 쓰이는지는 <a href="01_script.html">1부</a>(일곱 갈래), <a href="02_pose.html">2부</a>(포즈·비율), <a href="04_camera.html">4부</a>(카메라), <a href="05_outfit.html">5부</a>(옷·수위), <a href="08_shoot.html">8부</a>(프롬프트 조립)에서 설명합니다.</p></div></div></section>
"""
    s += kg("index.html") + footer(ana=2)
    open(os.path.join(ROOT, "analysis.html"), "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    build_analysis()
    build_index()
    for P in PARTS:
        build_part(P)
    build_practice()
    make_og()
    print("built", 2 + len(PARTS), "pages")
