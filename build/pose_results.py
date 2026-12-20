# -*- coding: utf-8 -*-
"""결과 컷(out_21)에서도 관절점을 뽑아 원본과 비교할 수 있게 한다 — 회원님 서버에서 실행.
    conda activate sticks
    python pose_results.py <out_21 폴더>
→ 같은 폴더 옆에 poses_out.json (키별 관절점 17개). 그림은 만들지 않는다."""
import glob, json, os, sys
import cv2, numpy as np
from rtmlib import Body

src = sys.argv[1] if len(sys.argv) > 1 else "out_21"
body = Body(mode="balanced", backend="onnxruntime", device="cpu")
out, fs = {}, sorted(glob.glob(os.path.join(src, "*.png")))
for n, p in enumerate(fs):
    img = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        continue
    h, w = img.shape[:2]
    kps, sc = body(img)
    people = [[[round(float(x), 1), round(float(y), 1), round(float(c), 3)] for (x, y), c in zip(k, s)] for k, s in zip(kps, sc) if float(s.mean()) >= 0.3]
    out[os.path.splitext(os.path.basename(p))[0]] = {"w": w, "h": h, "people": people}
    if n % 50 == 0:
        print(n, "/", len(fs))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(src)), "poses_out.json"), "w"))
print("완료:", len(out), "컷 → poses_out.json")
