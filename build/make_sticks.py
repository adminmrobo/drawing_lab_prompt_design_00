# -*- coding: utf-8 -*-
"""원본 그림에서 뼈대(COCO 17점)를 뽑아 막대 인형 그림을 만든다 — 회원님 서버에서 실행.

    pip install rtmlib onnxruntime opencv-python
    python make_sticks.py <draw_20을 푼 폴더>

- sources.csv(같은 폴더)로 원본 파일 이름 → src_NNN 을 찾는다.
- jobs.jsonl에 나오는 src_NNN만 뽑아 refs/pose/src_NNN.png 로 저장한다(흰 바탕, 그림 크기 = 그 줄의 size).
- 사람을 못 찾은 그림은 막대 인형 없이 만들도록 jobs.jsonl에서 그 참고 그림과 [POSE] 문장을 지운다.
- refs/pose 에 이미 src_NNN.png 가 있으면 그대로 쓰고 새로 뽑지 않는다(따로 모아 둔 뼈대 파일을 넣어 두면 됨).
- 결과 요약: poses_found.csv
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# COCO 17점 연결 (코·눈·귀 / 어깨·팔 / 엉덩이·다리)
LIMBS = [(5, 7), (7, 9), (6, 8), (8, 10), (5, 6), (5, 11), (6, 12), (11, 12), (11, 13), (13, 15), (12, 14), (14, 16),
         (0, 1), (0, 2), (1, 3), (2, 4), (0, 5), (0, 6)]
COLORS = [(255, 0, 0), (255, 85, 0), (255, 170, 0), (255, 255, 0), (170, 255, 0), (85, 255, 0), (0, 255, 0),
          (0, 255, 85), (0, 255, 170), (0, 255, 255), (0, 170, 255), (0, 85, 255), (0, 0, 255), (85, 0, 255),
          (170, 0, 255), (255, 0, 255), (255, 0, 170), (255, 0, 85)]


def main():
    if len(sys.argv) < 2:
        sys.exit("사용법: python make_sticks.py <draw_20을 푼 폴더>")
    src_dir = sys.argv[1]
    import cv2
    import numpy as np
    from rtmlib import Body
    body = Body(mode="balanced", backend="onnxruntime", device="cpu")
    files = {r["id"]: r["file"] for r in csv.DictReader(open(os.path.join(HERE, "sources.csv"), encoding="utf-8"))}
    jobs_path = os.path.join(HERE, "jobs.jsonl")
    jobs = [json.loads(l) for l in open(jobs_path, encoding="utf-8") if l.strip()]
    need = {}
    for j in jobs:
        for r in j.get("refs", []):
            m = re.match(r"refs/pose/(src_\d+)\.png", r)
            if m:
                need[m.group(1)] = j["size"]
    os.makedirs(os.path.join(HERE, "refs", "pose"), exist_ok=True)
    index = {f: os.path.join(d, f) for d, _, fs in os.walk(src_dir) for f in fs}
    found, rows, kpdump = set(), [], {}
    for sid, size in sorted(need.items()):
        if os.path.exists(os.path.join(HERE, "refs", "pose", sid + ".png")) and "--redo" not in sys.argv:
            found.add(sid); rows.append([sid, "", "already there (관절점은 --redo로 다시 뽑기)"]); continue
        p = os.path.join(src_dir, files[sid])
        if not os.path.exists(p):  # 하위 폴더에 있으면 이름으로 찾기
            p = index.get(os.path.basename(files[sid]), p)
        img = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR) if os.path.exists(p) else None  # 한글 경로 대응
        if img is None:
            print(f"{sid}: 원본을 찾지 못함 ({files[sid]})"); rows.append([sid, 0, "no file"]); continue
        h, w = img.shape[:2]
        kps, scores = body(img)
        people = [(k, s) for k, s in zip(kps, scores) if float(s.mean()) >= 0.3]
        kpdump[sid] = {"w": w, "h": h, "people": [[[round(float(x), 1), round(float(y), 1), round(float(c), 3)]
                                                    for (x, y), c in zip(k, s)] for k, s in people]}
        rows.append([sid, len(people), ""])
        print(f"{sid}: 사람 {len(people)}명")
        if not people:
            continue
        W, H = map(int, size.split("x"))
        sc = min(W / w, H / h)
        ox, oy = (W - w * sc) / 2, (H - h * sc) / 2
        can = np.full((H, W, 3), 255, np.uint8)
        t = max(4, int(W / 110))
        for k, s in people:
            pt = [(int(x * sc + ox), int(y * sc + oy)) for x, y in k]
            for (a, b), col in zip(LIMBS, COLORS):
                if s[a] > 0.3 and s[b] > 0.3:
                    cv2.line(can, pt[a], pt[b], col[::-1], t, cv2.LINE_AA)
            for i, q in enumerate(pt):
                if s[i] > 0.3:
                    cv2.circle(can, q, t + 2, (40, 40, 40), -1, cv2.LINE_AA)
        cv2.imwrite(os.path.join(HERE, "refs", "pose", sid + ".png"), can)
        found.add(sid)
    changed = 0
    for j in jobs:
        miss = [r for r in j.get("refs", []) if r.startswith("refs/pose/") and r[10:-4] not in found]
        if miss:
            j["refs"] = [r for r in j["refs"] if r not in miss]
            j["prompt"] = re.sub(r"\[POSE\][^.]*\. ", "", j["prompt"])
            changed += 1
    if changed:
        with open(jobs_path, "w", encoding="utf-8") as f:
            for j in jobs:
                f.write(json.dumps(j, ensure_ascii=False) + "\n")
    old = {}
    if os.path.exists(os.path.join(HERE, "poses.json")):
        old = json.load(open(os.path.join(HERE, "poses.json"), encoding="utf-8"))
    old.update(kpdump)
    json.dump(old, open(os.path.join(HERE, "poses.json"), "w", encoding="utf-8"))  # 구도·신체 비율 계산용 관절점
    with open(os.path.join(HERE, "poses_found.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["id", "people", "note"]] + rows)
    print(f"막대 인형 {len(found)}/{len(need)}장, 막대 인형 없이 만들 줄 {changed}개 → poses_found.csv")


if __name__ == "__main__":
    main()
