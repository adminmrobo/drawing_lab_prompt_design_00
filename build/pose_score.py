# -*- coding: utf-8 -*-
"""원본 관절점(poses.json)과 결과 컷 관절점(poses_out.json)을 비교해 603컷을 계산으로 채점한다.
- 포즈 일치도: 두 사람의 몸통(어깨·엉덩이 가운데)을 맞추고 몸통 길이로 크기를 맞춘 뒤, 둘 다 찍힌 관절점의 평균 거리 d
  점수 = 100 × max(0, 1 − d ÷ 0.6)  (0.6은 예시 기준: 몸통 길이의 60%만큼 어긋나면 0점)
- 얼굴 위치 차: 코의 화면 위치(가로·세로 비율) 차이
- 인물 크기 차: 관절점 범위가 화면 높이에서 차지하는 비율의 차이
- 인원: 원본과 결과에서 찾은 사람 수
→ data/v6/pose_scores.csv"""
import csv, json, math, os, statistics as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = json.load(open(os.path.join(ROOT, "data", "v6", "poses.json")))
OUT = json.load(open(os.path.join(ROOT, "data", "v6", "poses_out.json")))
BODY = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 0]


def norm(k):
    ok = lambda i: k[i][2] > 0.3
    if not (ok(5) and ok(6) and ok(11) and ok(12)):
        return None
    sx, sy = (k[5][0] + k[6][0]) / 2, (k[5][1] + k[6][1]) / 2
    hx, hy = (k[11][0] + k[12][0]) / 2, (k[11][1] + k[12][1]) / 2
    L = math.dist((sx, sy), (hx, hy)) or 1
    cx, cy = (sx + hx) / 2, (sy + hy) / 2
    return {i: ((k[i][0] - cx) / L, (k[i][1] - cy) / L) for i in BODY if ok(i)}


def frame(d):
    pts = [(x, y) for p in d["people"] for x, y, c in p if c > 0.3]
    if not pts:
        return None
    k = d["people"][0]
    fx, fy = (k[0][0], k[0][1]) if k[0][2] > 0.3 else (sum(p[0] for p in pts) / len(pts), min(p[1] for p in pts))
    return fx / d["w"], fy / d["h"], (max(p[1] for p in pts) - min(p[1] for p in pts)) / d["h"]


rows = []
for key, o in OUT.items():
    sid = key.split("_")[1]
    s = SRC.get("src_" + sid)
    r = {"key": key, "src": sid, "n_src": len(s["people"]) if s else 0, "n_out": len(o["people"]), "pose": "", "dist": "", "face_dx": "", "face_dy": "", "size_d": "", "mirror": ""}
    if s and s["people"] and o["people"]:
        a, b = norm(s["people"][0]), norm(o["people"][0])
        if a and b:
            SW = {5: 6, 6: 5, 7: 8, 8: 7, 9: 10, 10: 9, 11: 12, 12: 11, 13: 14, 14: 13, 15: 16, 16: 15, 0: 0}
            bm = {SW[i]: (-x, y) for i, (x, y) in b.items()}  # 좌우를 뒤집은 결과(거울상)도 함께 비교
            best = None
            for bb, mir in ((b, 0), (bm, 1)):
                com = [i for i in a if i in bb and i not in (5, 6, 11, 12)]
                if len(com) >= 4:
                    d = st.mean(math.dist(a[i], bb[i]) for i in com)
                    if best is None or d < best[0]:
                        best = (d, mir)
            if best:
                r["dist"] = round(best[0], 3); r["pose"] = round(100 * max(0, 1 - best[0] / 0.6)); r["mirror"] = best[1]
        fa, fb = frame(s), frame(o)
        if fa and fb:
            r["face_dx"] = round(abs(fa[0] - fb[0]) * 100, 1); r["face_dy"] = round(abs(fa[1] - fb[1]) * 100, 1); r["size_d"] = round(abs(fa[2] - fb[2]) * 100, 1)
    rows.append(r)
with open(os.path.join(ROOT, "data", "v6", "pose_scores.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
ps = [r["pose"] for r in rows if r["pose"] != ""]
print(len(rows), "rows · pose scored", len(ps), "median", st.median(ps), "≥70:", sum(p >= 70 for p in ps), "<40:", sum(p < 40 for p in ps))
print("people match", sum(r["n_src"] == r["n_out"] for r in rows), "face dy median", st.median([r["face_dy"] for r in rows if r["face_dy"] != ""]))
