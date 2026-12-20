# -*- coding: utf-8 -*-
"""구조 분해실 데이터 → assets/analysis_data.js (열 가지 계산값) · assets/analysis_prompts.js (가린 프롬프트)
    python3 build/analysis_data.py <fruitfly-lab-expressions-for-image-prompt 폴더> <원본 폴더> [...]
계산 함수는 구조 분해 페이지 생성기(tools/make_pages.py)와 같은 것을 쓴다. 원본 그림은 싣지 않는다."""
import csv, json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADM, SRCS = sys.argv[1], sys.argv[2:]
sys.argv = [sys.argv[0], ROOT] + SRCS
sys.path.insert(0, os.path.join(ADM, "tools"))
import make_pages as MP  # noqa: E402
from PIL import Image  # noqa: E402


def main():
    cards = {c["id"]: c for c in csv.DictReader(open(os.path.join(ROOT, "data", "cards.tsv"), encoding="utf-8"), delimiter="\t")}
    srcs = {r["id"][4:]: r for r in csv.DictReader(open(os.path.join(ROOT, "data", "sources.csv"), encoding="utf-8"))}
    poses = json.load(open(os.path.join(ROOT, "data", "v6", "poses.json"), encoding="utf-8"))
    jobs = {}
    for l in open(os.path.join(ROOT, "data", "v6", "jobs_run.jsonl"), encoding="utf-8"):
        j = json.loads(l); jobs.setdefault(j["key"].split("_")[1], []).append(j)
    A, PR = {}, {}
    for sid in sorted(cards):
        if sid in MP.HIDE or sid not in jobs:
            continue
        pd = poses.get("src_" + sid)
        W, H = (pd["w"], pd["h"]) if pd else (int(srcs[sid]["w"]), int(srcs[sid]["h"]))
        people = pd["people"] if pd else []
        c = MP.comp(people, W, H) if people else None
        rat = {}
        if people:
            k = people[0]; ok = lambda i: k[i][2] > 0.3; d = lambda a, b: math.dist(k[a][:2], k[b][:2])
            if ok(5) and ok(6): rat["sh"] = round(d(5, 6))
            if ok(11) and ok(12): rat["hip"] = round(d(11, 12))
            if ok(5) and ok(6) and ok(11) and ok(12):
                rat["torso"] = round(math.dist(((k[5][0] + k[6][0]) / 2, (k[5][1] + k[6][1]) / 2), ((k[11][0] + k[12][0]) / 2, (k[11][1] + k[12][1]) / 2)))
            legs = [d(a, b) + d(b, e) for a, b, e in ((11, 13, 15), (12, 14, 16)) if ok(a) and ok(b) and ok(e)]
            if legs: rat["leg"] = round(max(legs))
        sk = None
        sp = MP.find_src(srcs[sid]["file"])
        if sp:
            im = Image.open(sp).convert("RGB")
            if im.size != (W, H): im = im.resize((W, H))
            co, inside, parts = MP.skin_ratio(im, people)
            sk = {"c": round(co, 1), "i": None if inside is None else round(inside, 1), "p": {n: round(v, 1) for n, v in parts.items() if v >= 0.05}}
        A[sid] = {"w": W, "h": H, "k": [[[round(x), round(y), round(cf, 2)] for x, y, cf in p] for p in people],
                  "c": None if not c else {x: round(v, 1) if isinstance(v, float) else v for x, v in c.items() if x != "face"} | {"fx": round(c["face"][0]), "fy": round(c["face"][1])},
                  "r": rat, "s": sk}
        for j in jobs[sid]:
            body, meta = MP.split_prompt(j["prompt"])
            PR[j["key"]] = body.replace("{{LOW_ANGLE}}", " [낮은 앵글 수위 문장 — 관리자만]").replace("{{BASELINE}}", "[공통 수위 기준선 — 관리자만 볼 수 있습니다]")
    open(os.path.join(ROOT, "assets", "analysis_data.js"), "w", encoding="utf-8").write("window.ANA=" + json.dumps(A, ensure_ascii=False, separators=(",", ":")) + ";")
    open(os.path.join(ROOT, "assets", "analysis_prompts.js"), "w", encoding="utf-8").write("window.ANP=" + json.dumps(PR, ensure_ascii=False, separators=(",", ":")) + ";")
    print(len(A), "sources ·", len(PR), "prompts")


if __name__ == "__main__":
    main()
