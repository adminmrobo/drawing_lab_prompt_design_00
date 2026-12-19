# -*- coding: utf-8 -*-
"""분석 카드(data/cards.tsv) → 로컬 Qwen-Image-2.1 jobs.jsonl.

python3 build/make_jobs.py --ids 001,014,... --out docs/jobs_pilot.jsonl [--control 001,014]
python3 build/make_jobs.py --all --out docs/jobs_all.jsonl

프롬프트 8줄: 주제 · 포즈 · 구도와 빛 · 옷 · 머리 · 표정 · 화풍과 배경 · 수위 기준선.
같은 원본의 네 모델은 1줄(인물)과 5줄(머리)만 다르다.
"""
import argparse, csv, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL_MARK = "Local rules (Qwen):"   # qwen_local.localize()가 이 표시를 보면 프롬프트를 다시 고치지 않는다
TEXT_FREE = ("Nothing anywhere looks like writing: no letters, no numbers, no logos, no brand marks, "
             "no signatures, no watermarks; bags, caps, shirts and devices are plain.")

CHARS = {
    "haru": dict(
        name="Haru", age="a woman in her twenties",
        core=("big bright blue eyes, light peach skin, no glasses"),
        hair_base="long straight waist-length pink hair with navy blue streaks, a thick navy streak down the center of the bangs",
        hair_keep="two round messy hair buns on top of the head and a small ahoge",
        ref="refs/chars/haru_face.png"),
    "sia": dict(
        name="Sia", age="a woman in her twenties",
        core=("calm gray eyes with slightly lowered lids, small silver drop earrings, light peach skin, no glasses"),
        hair_base="long straight waist-length jet-black hair with side-swept bangs and two thin strands framing the face",
        hair_keep="no hair accessories at all (a plain charcoal hair tie only if the hair is tied)",
        ref="refs/chars/sia_face.png"),
    "moa": dict(
        name="Moa", age="a woman in her twenties",
        core=("big round amber-brown eyes, light peach skin with a soft blush, no glasses"),
        hair_base="long waist-length ash-beige hair with soft wavy ends and neat bangs",
        hair_keep="a white frilled headband and a thin white ribbon tied over the left ear",
        ref="refs/chars/moa_face.png"),
    "teacher": dict(
        name="the drawing teacher", age="a woman in her late thirties with a mature adult face",
        core=("gray eyes with long horizontal adult eye shape, a defined nose, no glasses"),
        hair_base="straight chin-length dark navy bob",
        hair_keep="a yellow pencil tucked behind the left ear",
        ref="refs/chars/teacher_face.png"),
}
ORDER = ["haru", "sia", "moa", "teacher"]
REPRESENTATIVE = open(os.path.join(ROOT, "data", "representative.txt")).read().strip().split(",")
TABLE = json.load(open(os.path.join(ROOT, "data", "ref_table.json"), encoding="utf-8"))
SHOT_GROUP = {"bust": "bust", "waist": "bust", "thigh": "half", "knee": "half", "full": "full", "long": "full"}


def style_group(st):
    return "real" if any(k in st for k in ("semi-real", "painterly", "pastel")) else "cel"


def angle_code(yaw, pitch):
    y, p = abs(int(yaw)), int(pitch)
    return "B" if y > 105 else "L" if p <= -15 else "H" if p >= 15 else "S" if y >= 60 else None


GROUPS = json.load(open(os.path.join(ROOT, "data", "groups.json"), encoding="utf-8"))
OUTFIT = json.load(open(os.path.join(ROOT, "data", "group_outfit_refs.json"), encoding="utf-8"))


def id_refs(cid, card):
    """역할별 참고 그림: [얼굴, 화풍·샷 크기] + [묶음 옷 ref](그 묶음 배역일 때) + [앵글](정면이 아닐 때)"""
    t = TABLE[cid]
    refs = [CHARS[cid]["ref"], "refs/lib/" + t[f"{style_group(card['style'])}_{SHOT_GROUP[card['shot']]}"][0]]
    g = GROUPS["groups"].get(card["id"])
    if g and GROUPS["cast"][g] == cid and OUTFIT.get(g):
        refs.append("refs/lib/" + OUTFIT[g])
    a = angle_code(card["yaw"], card["pitch"])
    if a and f"ang_{a}" in t:
        refs.append("refs/lib/" + t[f"ang_{a}"][0])
    return refs
PAIRS = [("haru", "sia"), ("moa", "teacher")]
TRIOS = [("haru", "sia", "moa"), ("sia", "moa", "teacher")]
YOUNG_TEACHER = dict(
    name="the drawing teacher", age=("the drawing teacher as her younger self, an adult woman of about 23 with a fresh young-adult "
                                     "face (still clearly an adult, never a teenager)"),
    core="gray eyes, a defined nose, no glasses")


def char(cid, card):
    """작화선생 규칙: 10대·20대 옷(age t·y)을 입는 그림에서는 20대 초반의 성인 모습으로 바꾼다."""
    c = dict(CHARS[cid])
    if cid == "teacher" and card.get("age") in ("t", "y"):
        c.update(YOUNG_TEACHER)
        c["young"] = True
    return c

HAIR = {"H00": "loose", "H01": "half-up with soft curls", "H02": "ponytail", "H03": "wavy ponytail",
        "H04": "side ponytail", "H05": "high twin ponytails", "H06": "loose side twist over one shoulder",
        "H07": "side rope braid over one shoulder", "H08": "twin braids", "H09": "half-up with a small braid",
        "H10": "loose with gentle waves", "H11": "loose and flowing", "H12": "loose", "H13": "half-up tied back",
        "H14": "French twist updo", "H15": "tucked updo", "H16": "side chignon", "H17": "full bun",
        "H18": "top knot", "H19": "braided bun", "H20": "loose", "H21": "loose"}
UPDO = {"H14", "H15", "H16", "H17", "H18", "H19"}
EXPR = {}
for e in json.load(open(os.path.join(ROOT, "data", "expressions.json"), encoding="utf-8")):
    EXPR.setdefault(e["id"], e["en"].split("(")[0].strip().lower())

STYLE_WORDS = [
    ("semi-real", "semi-realistic anime illustration: soft blended gradient shading, warm bounce light, thin colored lineart, "
                  "smooth glossy skin without pores, background softly blurred with depth of field"),
    ("painterly", "soft painterly anime illustration with gentle brush-like shading and a warm atmosphere"),
    ("cel", "clean anime cel shading, crisp dark lineart, shadows in two or three flat steps"),
    ("flat", "flat anime colors with simple shading"),
    ("fantasy", "glossy fantasy anime illustration with luminous highlights"),
    ("pastel", "soft pastel anime illustration with gentle gradient shading"),
    ("comic", "sketchy gray comic anime illustration"),
    ("retro", "retro 1990s print look, semi-realistic anime illustration"),
]
STYLE_EXTRA = {"glossy": "glossy highlights", "pastel": "pastel color palette", "fantasy": "soft fantasy glow",
               "bold": "bold thick outlines", "bright": "bright saturated colors", "soft": "soft light edges",
               "clean": "tidy clean finish"}


def camera(yaw, pitch, shot, outfit=""):
    yaw, pitch = int(yaw), int(pitch)
    a = abs(yaw)
    turn = ("facing the camera" if a < 10 else "turned slightly, almost frontal" if a < 30 else
            "three-quarter view" if a < 75 else "side profile view" if a <= 105 else
            "seen from behind at three-quarters, turning her head back")
    if pitch <= -20:
        h = f"low angle, camera below looking up (about {abs(pitch)} degrees)"
    elif pitch < -5:
        h = "slightly low angle"
    elif pitch >= 20:
        h = f"high angle, camera above looking down (about {pitch} degrees)"
    elif pitch > 5:
        h = "slightly high angle"
    else:
        h = "eye-level camera"
    s = {"bust": "bust shot from the top of the head to the chest", "waist": "waist-up shot",
         "thigh": "cowboy shot from the head to mid-thigh", "knee": "shot from the head to the knees",
         "full": "full-body shot with the shoes visible", "long": "long shot, the figure small in the wide scene"}[shot]
    extra = []
    if pitch <= -15:
        extra.append("the viewer looks up at her from below waist height, so her legs look longer and her head smaller in the frame")
        if any(k in outfit for k in ("skirt", "dress")):
            extra.append("even from this low angle nothing is visible under the skirt or dress (the hem stays closed, no underwear shown)")
    elif pitch >= 15:
        extra.append("the viewer looks down at her from above, her head larger and her feet smaller in the frame")
    if a > 105:
        extra.append("her back and one shoulder face the camera and she turns her face back over the shoulder")
    elif 30 <= a <= 105:
        extra.append("her body is clearly turned away from the camera, not facing it squarely")
    return f"{s}, {h}, {turn}" + ("; " + "; ".join(extra) if extra else "")


def style_text(st):
    base = next((t for k, t in STYLE_WORDS if k in st), "clean anime cel shading")
    extra = [v for k, v in STYLE_EXTRA.items() if k in st]
    return base + ("; " + ", ".join(extra) if extra else "")


def hair_text(cid, card_hair):
    c = CHARS[cid]
    main, _, wear = card_hair.partition(";")
    hid = main.strip()[:3]
    windy = bool(re.search(r"blow|wind|stream|flowing", main))
    if cid == "teacher":
        style = c["hair_base"] + (", strands lifted by the wind" if windy else "")
        t = f"{style}; she keeps her bob whatever the reference hairstyle is, with {c['hair_keep']}"
    else:
        how = HAIR.get(hid, "loose")
        if hid == "H02":
            how = ("high ponytail" if "high" in main else "low side ponytail" if "side" in main
                   else "low ponytail" if "low" in main else "ponytail")
        keep = c["hair_keep"]
        if cid == "haru" and hid in UPDO:
            keep = "a small ahoge (the two buns become part of the updo)"
        t = f"her {c['hair_base']}, styled {how}" + (", blowing in the wind" if windy else "") + f"; {keep}"
    wear = wear.strip()
    if wear:
        t += f"; wearing {wear if wear.split()[0] in ('a','an','the') else ('an ' if wear[0] in 'aeiou' else 'a ') + wear}"
    return t


def expr_text(eid, pct, gaze):
    pct = int(pct)
    level = "subtle" if pct <= 30 else "clear" if pct <= 60 else "strong"
    g = gaze.replace("viewer", "looking at the viewer")
    return f"{level} {EXPR.get(eid, 'neutral')} expression (about {pct}% intensity), {g}"


def outfit_text(o, age=""):
    o = o.replace("school-look outfit:", "school-look fashion worn as adult street fashion:")
    if age == "t":  # 스쿨룩에는 시스루를 겹치지 않는다
        o = o.replace("sheer ", "").replace("see-through ", "")
    return o


def baseline(teacher=False, swim=False):
    """공통 수위 기준 v2026-12-19: 성인(18세 이상) · 시스루는 불투명 이너와 함께 · 낮은 구도 허용(치마 속 X)
    · 성행위·연상 자세 금지 · 스쿨룩은 성인 패션 · 코스프레는 장르 코스튬"""
    ages = ("All characters are adults (women in their twenties, the drawing teacher in her late thirties)" if teacher
            else "All characters are adults (women in their twenties)")
    l2 = ("Broadcast-safe, general TV level: natural adult body shapes and fitted everyday clothing are fine, including "
          "see-through fashion layers worn over an opaque inner layer, in any pose or camera angle (low angles included, as "
          "long as nothing is visible under a skirt or dress); no nudity, no underwear or lingerie on view, no sexual acts "
          "or poses that suggest them, nothing explicit.")
    if swim:
        l2 += " Swimwear (one-piece or bikini) is fine in this beach or pool scene."
    return "\n".join([
        ages + " with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.",
        l2,
        "School-look fashion (pleated skirt, blazer, ribbon tie) is worn as adult fashion by grown women; "
        "no school building or classroom.",
        "Cosplay-style costumes are fine as generic genre outfits (maid, witch, knight, magical girl, idol) without copying "
        "any specific famous character; not resembling any real person; no text, letters, numbers or logos in the image."])


def size_for(card, src):
    w, h = int(src["w"]), int(src["h"])
    if w > h:
        return "1536x1024"
    return "1024x1024" if card["shot"] == "bust" else "1024x1536"


def one(card, src, cid, use_pose=True):
    c = char(cid, card)
    refs = id_refs(cid, card)
    pose_ref = f"refs/pose/src_{card['id']}.png"
    lines = [f"One adult woman only: {c['name']}, {c['age']}, {c['core']}."]
    face = ("copy her hairstyle, hair colors and the pencil behind her ear, but draw her face younger, about 23"
            if c.get("young") else "copy her face, eyes, hairstyle and hair colors")
    mark = (f"{LOCAL_MARK} Picture 1 shows {c['name']}'s face: {face}. "
            f"Picture 2 shows {c['name']} at the same framing and drawing style as this image: copy her adult head-to-body "
            "proportions and the line and shading style. ")
    for k, r in enumerate(refs[2:], 3):
        if "_G" in r:
            mark += (f"Picture {k} shows {c['name']} in clothing of the same kind as this scene: use it only as a guide to how "
                     "this kind of outfit sits on her body, but follow the Outfit line below for the actual outfit. ")
        else:
            mark += f"Picture {k} shows {c['name']} from a similar camera angle: copy how the angle changes her body in the frame. "
    mark += "Do not copy the outfits, poses or backgrounds of these pictures. "
    if use_pose:
        refs.append(pose_ref)
        mark += (f"[POSE] Picture {len(refs)} is a stick-figure pose guide: follow only its body pose and limb positions; "
                 "never draw the stick figure, its lines or dots. ")
    lines.append(mark + TEXT_FREE)
    lines += body_lines(card, [cid])
    lines.append(baseline(cid == "teacher" and not c.get("young"), "swimwear" in card["expo"]))
    return dict(key=f"pd_{card['id']}_{cid}" + ("" if use_pose else "_nopose"), size=size_for(card, src),
                refs=refs, prompt="\n".join(lines), engine="qwen-local",
                page="gallery", part=card["id"], alt=f"src_{card['id']} → {c['name']}")


def body_lines(card, cids):
    hand = "" if card["hand"] == "not visible" else f"; hands: {card['hand']}"
    props = "" if card["props"] == "none" else f" Props: {card['props']}."
    hair = (" ".join(f"{CHARS[x]['name']}'s hair: {hair_text(x, part.split(':',1)[-1])}."
                     for x, part in zip(cids, card["hair"].split("; second:")))
            if len(cids) == 2 else f"Hair: {hair_text(cids[0], card['hair'])}.")
    return [f"Camera (important): {camera(card['yaw'], card['pitch'], card['shot'], card['outfit'])}. Light: {card['light']}. "
            "The camera frames the whole figure naturally, with no close-up on any single body part.",
            f"Pose: {card['pose']}{hand}.",
            f"Outfit: {outfit_text(card['outfit'], card.get('age', ''))}, worn instead of the usual lab outfit.",
            hair,
            f"Expression: {expr_text(card['expr'], card['pct'], card['gaze'])}.",
            f"Style: {style_text(card['style'])}. Background: {card['bg']}.{props}"]


def group(card, src, cids):
    C = [char(x, card) for x in cids]
    names = [c["name"] for c in C]
    order = ["first", "second", "third"]

    def sub(t):
        for o, n in zip(order, names):
            t = t.replace(f"the {o}", n).replace(f"{o}:", f"{n}:").replace(f"{o} ", f"{n} ")
        return t.replace("both:", "both women:").replace("all:", "all of them:")
    card2 = {k: sub(v) if isinstance(v, str) else v for k, v in card.items()}
    card2["hair"] = card["hair"]
    refs, picmap, k = [], [], 1
    for x, c in zip(cids, C):
        r = id_refs(x, card)[:2]
        refs += r
        picmap.append(f"Pictures {k} and {k + 1} show {c['name']}")
        k += 2
    num = {2: "two", 3: "three"}[len(cids)]
    lines = [f"Exactly {num} adult women: " + "; ".join(f"{c['name']} ({c['age']}, {c['core']})" for c in C) + ".",
             f"{LOCAL_MARK} " + "; ".join(picmap) + ": copy each one's face, hairstyle, hair colors and adult proportions "
             "and the drawing style; do not copy outfits, poses, framing or backgrounds. "
             f"[POSE] Picture {k} is a stick-figure pose guide for all of them: follow only the body poses; "
             "never draw the stick figures, lines or dots. " + TEXT_FREE]
    refs.append(f"refs/pose/src_{card['id']}.png")
    hairs = card["hair"].replace("; second:", "|").replace("; third:", "|").split("|")
    body = body_lines(card2, cids[:1])
    body[3] = " ".join(f"{c['name']}'s hair: {hair_text(x, h.split(':', 1)[-1])}." for x, c, h in zip(cids, C, hairs))
    lines += body
    lines.append(baseline(any(x == "teacher" and not c.get("young") for x, c in zip(cids, C))))
    return dict(key=f"pd_{card['id']}_" + "_".join(cids), size=size_for(card, src), refs=refs, prompt="\n".join(lines),
                engine="qwen-local", page="gallery", part=card["id"], alt=f"src_{card['id']} → " + "+".join(names))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids"); ap.add_argument("--all", action="store_true")
    ap.add_argument("--control", default="", help="막대 인형 없이 하루만 한 장 더 (비교용)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--plan3", action="store_true", help="원본마다 한 명씩 돌아가며 + 대표 원본은 네 명 모두")
    ap.add_argument("--groups", action="store_true", help="묶음 배역: 원본마다 묶음 배역 한 명 + 묶음 대표 3장은 네 명 모두")
    a = ap.parse_args()
    cards = list(csv.DictReader(open(os.path.join(ROOT, "data", "cards.tsv"), encoding="utf-8"), delimiter="\t"))
    srcs = {r["id"][4:]: r for r in csv.DictReader(open(os.path.join(ROOT, "data", "sources.csv"), encoding="utf-8"))}
    EXCLUDE = {"477"}  # 작가가 AI 사용을 원하지 않는다고 그림에 밝힘 (2026-12-19 제외 결정)
    ids = [c["id"] for c in cards if c["id"] not in EXCLUDE] if a.all else a.ids.split(",")
    by = {c["id"]: c for c in cards}
    jobs = []
    rep = set(REPRESENTATIVE) if a.plan3 else None
    if a.groups:
        R = GROUPS["reps"]
        reps = [x for g in ("G1", "G2", "G3", "G4", "G5", "G6") for x in R[g]] + [R["G7m"][0], R["G7c"][0], R["G7k"][0]]
        ids = reps + [i for i in ids if i not in reps]  # 대표 비교가 맨 앞
        rep = set(reps)
    for n, i in enumerate(ids):
        c = by[i]
        seed = 20261219 + int(i)
        if a.groups and i not in rep:
            cast = GROUPS["cast"][GROUPS["groups"][i]]
            if c["p"] == "2":
                g = group(c, srcs[i], next(pr for pr in PAIRS if cast in pr))
            elif c["p"] == "3":
                g = group(c, srcs[i], next(t for t in TRIOS if cast in t))
            else:
                g = one(c, srcs[i], cast)
            g["seed"] = seed; g["group"] = GROUPS["groups"][i]
            jobs.append(g)
            continue
        if a.plan3 and i not in rep:
            if c["p"] == "2":
                g = group(c, srcs[i], PAIRS[n % 2])
            elif c["p"] == "3":
                g = group(c, srcs[i], TRIOS[n % 2])
            else:
                g = one(c, srcs[i], ORDER[n % 4])
            g["seed"] = seed
            jobs.append(g)
            continue
        before = len(jobs)
        if c["p"] == "2":
            jobs += [group(c, srcs[i], g) for g in PAIRS]
        elif c["p"] == "3":
            jobs += [group(c, srcs[i], g) for g in TRIOS]
        else:
            jobs += [one(c, srcs[i], cid) for cid in ORDER]
        for j in jobs[before:]:
            j["seed"] = seed
    for i in filter(None, a.control.split(",")):
        j = one(by[i], srcs[i], "haru", use_pose=False)
        j["seed"] = 20261219 + int(i)
        jobs.append(j)
    with open(a.out, "w", encoding="utf-8") as f:
        for j in jobs:
            f.write(json.dumps(j, ensure_ascii=False) + "\n")
    print(len(jobs), "jobs →", a.out)


if __name__ == "__main__":
    main()
