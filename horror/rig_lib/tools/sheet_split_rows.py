"""Ek Zyada (2026-12-29): zip_raw (AI naam, ulti tarteeb) -> src9 naam prompt file se; walk/run/sheet ko rows + connected components se kaat kar alag jpg (har row ki unchai ek, pair ek line par; khaali jagah asal pink). Naye video ke liye prompts path, SHEET aur dohri tasveer ka index badlo."""
import glob, os, re, sys, shutil
sys.path.insert(0, "..")
import cv2, numpy as np
from rig_lib.core.puppet import key_alpha
names = re.findall(r"naam: ([A-Za-z0-9_]+)", open("../../../script-system/horror/ek-zyada-image-prompts.md", encoding="utf-8").read())
fs = sorted(glob.glob("zip_raw/*"))
SHEET = {"zoya_walk_run": ("zoya_walk", "zoya_run"), "sunny_walk_run": ("sunny_walk", "sunny_run"), "barkat_walk_run": ("barkat_walk", "barkat_run"),
         "zoya_walk_back": ("zoya_wb",), "zoya_sheet": ("zoya_s",), "sunny_sheet": ("sunny_s",), "barkat_sheet": ("barkat_s",), "gulnaz_sheet": ("gulnaz_s",),
         "gulnaz_chehre": ("gulnaz_ch",)}
SKIP = {"zoya_chehre", "sunny_chehre", "barkat_chehre", "thumb1", "thumb2"}
def comps(im):
    a = key_alpha(im); m = (a > .3).astype(np.uint8)
    m2 = cv2.dilate(m, np.ones((9, 9), np.uint8)); q, lb, st, cen = cv2.connectedComponentsWithStats(m2)
    big = st[1:, 4].max(); out = [(st[i, :4], i) for i in range(1, q) if st[i, 4] > .08 * big]
    # rows
    out.sort(key=lambda b: b[0][1] + b[0][3] / 2); rows = []
    for b in out:
        cy = b[0][1] + b[0][3] / 2
        if rows and abs(cy - rows[-1][-1][0][1] - rows[-1][-1][0][3] / 2) < im.shape[0] * .2: rows[-1].append(b)
        else: rows.append([b])
    return [sorted(r, key=lambda b: b[0][0]) for r in rows], lb, a
for n, name in enumerate(names, 1):
    i = 99 - n if n <= 8 else 98 - n
    p = fs[i]; im = cv2.imread(p)
    if name.startswith("gulnaz_") and name == "gulnaz_":
        name = {17: "gulnaz_A", 18: "gulnaz_B", 29: "gulnaz_A_full"}[n]
    if name in SKIP: continue
    if name not in SHEET:
        cv2.imwrite(f"src9/{name}.jpg", im, [1, 95]); continue
    rows, lb, a = comps(im); pre = SHEET[name]
    for r, row in enumerate(rows):
        base = pre[min(r, len(pre) - 1)]; k0 = 0 if len(pre) > 1 or r == 0 else sum(len(x) for x in rows[:r])
        y0 = max(0, min(b[0][1] for b in row) - 6); y1 = min(im.shape[0], max(b[0][1] + b[0][3] for b in row) + 6)
        for k, (b, idx) in enumerate(row):
            x0, x1 = max(0, b[0] - 6), min(im.shape[1], b[0] + b[2] + 6)
            c = im[y0:y1, x0:x1].copy(); msk = (lb[y0:y1, x0:x1] == idx)
            msk = cv2.dilate(msk.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
            pk = tuple(int(v) for v in np.median(im[:12, :12].reshape(-1, 3), 0)); c[~msk] = pk          # doosre pose ka tukda: asal pink
            c = cv2.copyMakeBorder(c, 24, 0, 24, 24, cv2.BORDER_CONSTANT, value=pk)
            cv2.imwrite(f"src9/{base}_{k0 + k + 1}.jpg", c, [1, 95])
        print(name, "row", r, len(row))
