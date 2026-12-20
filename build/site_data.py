# -*- coding: utf-8 -*-
"""해설 페이지용 데이터 → assets/site_data.js
- 생성 결과(키·원본 번호·배역·묶음·걸린 시간·크기)
- 분석 카드(원본 그림은 싣지 않고 글로 적은 값만)
- 대표 비교 컷의 프롬프트(공통 수위 기준선 문장은 가린다)"""
import csv, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 실존 인물·광고·방송 캡처·팬아트로 보이는 원본에서 나온 컷은 예시로 쓰지 않는다
HIDE = {"312", "331", "342", "424", "160", "161", "162"} | {str(i) for i in range(493, 518)}
NAMES = {"haru": "하루", "sia": "시아", "moa": "모아", "teacher": "작화선생"}
BASE_START = ("All characters are adults", "Broadcast-safe", "School-look fashion", "Cosplay-style")


def mask(p):
    out = []
    for ln in p.split("\n"):
        if ln.startswith(BASE_START):
            if not out or out[-1] != "[공통 수위 기준선 — 관리자만 볼 수 있습니다]":
                out.append("[공통 수위 기준선 — 관리자만 볼 수 있습니다]")
            continue
        ln = re.sub(r"[;,]? ?even from this low angle nothing is visible under the skirt or dress \([^)]*\)", " [낮은 앵글 수위 문장 — 관리자만]", ln)
        out.append(ln)
    return "\n".join(out)


def main():
    cards = {c["id"]: c for c in csv.DictReader(open(os.path.join(ROOT, "data", "cards.tsv"), encoding="utf-8"), delimiter="\t")}
    G = json.load(open(os.path.join(ROOT, "data", "groups.json"), encoding="utf-8"))
    log = {r["key"]: r for r in csv.DictReader(open(os.path.join(ROOT, "data", "v6", "log_21.csv"), encoding="utf-8-sig")) if r["status"] == "ok"}
    jobs = [json.loads(l) for l in open(os.path.join(ROOT, "data", "v6", "jobs_run.jsonl"), encoding="utf-8")]
    reps = {x for v in G["reps"].values() for x in v}
    res, prompts = [], {}
    for j in jobs:
        k = j["key"]; sid = k.split("_")[1]
        who = [w for w in k.split("_")[2:] if w in NAMES]
        r = log.get(k, {})
        res.append({"k": k, "s": sid, "w": who, "g": G["groups"].get(sid, ""), "t": round(float(r.get("seconds", 0) or 0)),
                    "n": len(j["refs"]), "rep": sid in reps, "hide": sid in HIDE,
                    "refs": [os.path.basename(x) for x in j["refs"]]})
        if sid in reps or k in ("pd_001_haru", "pd_087_moa"):
            prompts[k] = mask(j["prompt"])
    keep = ["p", "pose", "hand", "hair", "yaw", "pitch", "shot", "light", "outfit", "expr", "pct", "gaze", "expo", "style", "bg", "props", "age"]
    cd = {i: {f: c[f] for f in keep} for i, c in cards.items() if i != "477" and i not in HIDE}
    sc = {}
    sp = os.path.join(ROOT, "data", "v6", "scores_rep.csv")
    if os.path.exists(sp):
        for r in csv.DictReader(open(sp, encoding="utf-8")):
            sc[r["key"]] = [int(r[x]) for x in ("pose", "hair", "camera", "outfit", "expr", "expo", "style")] + [r["note"]]
    ps = {}
    pp = os.path.join(ROOT, "data", "v6", "pose_scores.csv")
    if os.path.exists(pp):
        for r in csv.DictReader(open(pp, encoding="utf-8")):
            ps[r["key"]] = [r["pose"], r["mirror"], r["face_dx"], r["face_dy"], r["size_d"], r["n_src"], r["n_out"]]
    data = {"res": res, "cards": cd, "groups": G, "prompts": prompts, "scores": sc, "pscore": ps}
    s = "window.LAB=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";"
    open(os.path.join(ROOT, "assets", "site_data.js"), "w", encoding="utf-8").write(s)
    print(len(res), "results ·", len(cd), "cards ·", len(prompts), "prompts ·", round(len(s) / 1024), "KB")


if __name__ == "__main__":
    main()
