# -*- coding: utf-8 -*-
"""묶음(7)과 배역: 카드 값으로 묶고, 묶음마다 캐릭터를 정한다. 대표 3장(샷 크기별)은 네 명 모두."""
import csv, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COSTUME = r"maid|witch|knight|armor|magical|idol|cheerleader|shrine|gown|gothic|hanbok|racing|qipao|santa|military"
GROUPS = {
    "G1": ("스쿨룩·밝음", "haru"), "G2": ("스쿨룩·차분", "sia"), "G3": ("거리·활동", "haru"),
    "G4": ("포근·꽃·카페", "moa"), "G5": ("밤·시크", "sia"), "G6": ("성인 정장·오피스", "teacher"),
    "G7m": ("코스튬·메이드", "sia"), "G7c": ("코스튬·마법소녀·아이돌", "moa"), "G7k": ("코스튬·기사·마녀·한복 등", "teacher"),
}


def group(c):
    o = (c["outfit"] + " " + c["bg"] + " " + c["props"]).lower(); s = c["style"].lower()
    if re.search(COSTUME, o) or "fantasy" in s:
        if re.search(r"\bmaid\b", o): return "G7m"
        if re.search(r"magical|idol|cheerleader|santa", o): return "G7c"
        return "G7k"
    if c["age"] == "a": return "G6"
    if c["age"] == "t":
        return "G1" if (c["expr"] in ("E01", "E25") and int(c["pct"]) >= 50) else "G2"
    if re.search(r"night|neon|bar|black dress|velvet|leather|moon", o): return "G5"
    if re.search(r"street|city|crosswalk|station|platform|hoodie|denim|shorts|cap|sneaker|sport|jersey|track", o): return "G3"
    return "G4"


def assign(cards):
    out, reps = {}, {}
    for c in cards:
        g = group(c); out[c["id"]] = g
    for g in GROUPS:
        ids = [c for c in cards if out[c["id"]] == g and c["p"] == "1"]
        pick = []
        for shot in (("bust", "waist"), ("thigh", "knee"), ("full", "long")):
            for c in ids:
                if c["shot"] in shot and c["id"] not in pick:
                    pick.append(c["id"]); break
        for c in ids:  # 샷 크기가 모자라면 아무거나로 채움
            if len(pick) >= 3: break
            if c["id"] not in pick: pick.append(c["id"])
        reps[g] = pick[:3]
    return out, reps


if __name__ == "__main__":
    cards = [c for c in csv.DictReader(open(os.path.join(ROOT, "data", "cards.tsv"), encoding="utf-8"), delimiter="\t") if c["id"] != "477"]
    g, reps = assign(cards)
    json.dump({"groups": g, "reps": reps, "cast": {k: v[1] for k, v in GROUPS.items()}, "names": {k: v[0] for k, v in GROUPS.items()}},
              open(os.path.join(ROOT, "data", "groups.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    import collections
    n = collections.Counter(g.values()); who = collections.Counter(GROUPS[x][1] for x in g.values())
    for k in GROUPS: print(k, GROUPS[k][0], GROUPS[k][1], n[k], reps[k])
    print(dict(who))
