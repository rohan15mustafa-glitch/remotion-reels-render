"""sheets/*.jpg (kai pose ek tasveer mein) -> src9/<naam>_<k>.jpg (har pose alag, pink background). Tarteeb: upar se neeche qataar, phir baayen se daayen.
walk sheet: pehli qataar walk_1-4, doosri run_1-4. Baqi: <naam>_1..n"""
import glob, os, sys
sys.path.insert(0, "..")
import cv2, numpy as np
from rig_lib.core.puppet import key_alpha
def pieces(im):
    a = key_alpha(im); m = (a > .1).astype(np.uint8)
    m2 = cv2.dilate(m, np.ones((15, 15), np.uint8))          # alag tukre (haath, dhaage) ek pose mein jodo
    q, lb, st, _ = cv2.connectedComponentsWithStats(m2)
    big = st[1:, 4].max(); B = [st[i] for i in range(1, q) if st[i, 4] > .12 * big]
    B.sort(key=lambda s: s[1] + s[3] / 2)
    rows, cur = [], [B[0]]
    for s in B[1:]:
        if abs((s[1] + s[3] / 2) - np.mean([c[1] + c[3] / 2 for c in cur])) < .35 * np.mean([c[3] for c in cur]): cur.append(s)
        else: rows.append(cur); cur = [s]
    rows.append(cur)
    return [sorted(r, key=lambda s: s[0]) for r in rows]
for p in sorted(glob.glob("sheets/*.jpg")):
    n = os.path.basename(p)[:-4]; im = cv2.imread(p); rows = pieces(im)
    flat = [s for r in rows for s in r]
    if n.endswith("_walk"):
        names = [f"{n[:-5]}_walk_{k+1}" for k in range(len(rows[0]))] + [f"{n[:-5]}_run_{k+1}" for k in range(sum(len(r) for r in rows[1:]))]
    else:
        names = [f"{n}_{k+1}" for k in range(len(flat))]
    hmax = max(s[3] for s in flat) if n.endswith("_walk") else None
    for s, nm in zip(flat, names):
        x, y, w, h = s[:4]
        if hmax: y0 = min(r[1] for r in rows[0 if nm.split("_")[-2] == "walk" else 1]); h = max(r[1] + r[3] for r in rows[0 if nm.split("_")[-2] == "walk" else 1]) - y0; y = y0   # ek qataar = ek hi pair line
        pad = 20; x0, y0_, x1, y1 = max(0, x - pad), max(0, y - pad), min(im.shape[1], x + w + pad), min(im.shape[0], y + h + pad)
        c = im[y0_:y1, x0:x1].copy()
        # padosi pose ka tukra crop mein aaye to pink se dhak do
        a = key_alpha(im)[y0_:y1, x0:x1]; m = (a > .1).astype(np.uint8); q, lb, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((15, 15), np.uint8)))
        if q > 2:
            keep = np.argmax(st[1:, 4]) + 1; pk = np.median(im[:10, :10].reshape(-1, 3), 0)
            c[(lb != keep) & (lb > 0)] = pk
        cv2.imwrite(f"src9/{nm}.jpg", c, [1, 95])
    print(n, [len(r) for r in rows])
