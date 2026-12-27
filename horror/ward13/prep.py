"""Laptop par ek dafa: rona_raw/NNN_*.jpg -> src9/<naam>.jpg (sheets kat kar alag pose, ek sheet ka ek hi scale).
python prep.py"""
import glob, os
import cv2, numpy as np
RAW = "../ward13_raw"
F = {int(os.path.basename(p)[:3]): p for p in glob.glob(f"{RAW}/*.jpg")}
S1 = "khara chalna peeth daurna dara cheekh mudna hamla zakhmi gussa".split()
S2 = "baat ishara sunna kursi zameen sona karwat ghutna jhukna khana".split()
CH = "normal smile hansi sanjeeda fikr darr rona gussa".split()
F6 = lambda last: ["normal", "scared", "scream", "cry", "blink", last]
WR = "walk_1 walk_2 walk_3 walk_4 run_1 run_2 run_3 run_4".split()
N1 = "khara tairna peeth makri ulta hamla jhuk jhaank god x10".split()
N2 = "sunna peeth2 jhaank2 jhuk2 pakar reng ulta2 jaal lamba x20".split()
NF = "still khula phati ungli udaas gussa aansu insaan".split()
J = {1: ("nargis", "s", S1), 2: ("nargis", "s", S2), 3: ("nargis_f", "g", CH), 4: ("nargis_f", "g6", F6("f_gussa")), 5: ("nargis", "one", None), 6: ("nargis", "s", WR),
     7: ("tara", "s", S1), 8: ("tara", "s", S2), 9: ("tara_f", "g", CH), 10: ("tara_f", "g6", F6("f_gussa")), 11: ("tara", "one", None), 12: ("tara", "s", WR),
     13: ("nas", "s", S1), 14: ("nas", "s", S2), 15: ("nas_f", "g", CH), 16: ("nas", "one", None), 17: ("nas", "s", WR),
     18: ("tej", "s", S1), 19: ("tej", "s", S2), 20: ("tej_f", "g", CH), 21: ("tej_f", "g6", F6("thaka")), 22: ("tej", "one", None), 23: ("tej", "s", "walk_1 walk_2 walk_3 walk_4 thak_1 thak_2 thak_3 thak_4".split()),
     24: ("tulsi", "s", S1), 25: ("tulsi", "s", S2), 26: ("tulsi_f", "g", CH), 27: ("tulsi_f", "g6", F6("dard")), 28: ("tulsi", "one", None),
     29: ("noori_a", "one", None), 30: ("noori_a_full", "one", None), 31: ("noori_a_face", "one", None), 32: ("noori_b", "one", None), 33: ("noori_full", "one", None),
     34: ("noori", "s", N1), 35: ("noori", "s", N2), 36: ("noori_f", "g", NF), 37: ("noori_munh", "one", None), 38: ("noori_ungli", "one", None),
     39: ("noori_god", "one", None), 40: ("noori_badtar", "one", None), 41: ("noori_sil", "one", None), 42: ("noori_dhool", "one", None)}
BGN = dict(zip(range(43, 98), """gate nurse_din ward_din ward_raat ward_bistar ward_subah lift lift_andar corridor canteen record basement nurse_raat busstop gate_police
i_kada i_phone i_ghari i_drip i_register i_dibba i_qainchi i_nishan i_namak i_patti_sira i_kalaai i_saaf_patti k_daant i_register_patti
sc_tulsi_din sc_tulsi_soti sc_tulsi_dard sc_tara_mez sc_gadda sc_canteen sc_record sc_kheench sc_tara_ghutne sc_stretcher sc_basement sc_dibba sc_god_patti sc_god_noori sc_tulsi_bacha sc_busstop
k_jhalak k_kalaai_patti k_noori_tulsi k_neeche k_tejpal k_tara_ungli k_naseeban k_tara_chehra k_nargis_lipti k_chhat""".split()))
assert len(BGN) == 55, len(BGN)


def bgcol(m):
    return np.median(np.r_[m[:8].reshape(-1, 3), m[-8:].reshape(-1, 3), m[:, :8].reshape(-1, 3), m[:, -8:].reshape(-1, 3)], 0)


def boxes(m, n):
    B = bgcol(m); fg = (np.linalg.norm(m.astype(np.float32) - B, axis=2) > 55).astype(np.uint8)
    fg[:4] = fg[-4:] = 0; fg[:, :4] = fg[:, -4:] = 0
    best = None
    for cl, dl in ((25, 15), (15, 9), (9, 5), (5, 3)):
        g = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((cl, cl), np.uint8))
        k, l, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(g, np.ones((dl, dl), np.uint8)))
        bx = [st[i, :4] for i in range(1, k) if st[i, 4] > fg.size * .003]
        if len(bx) == n:
            return bx, B
        if len(bx) > n and best is None:
            best = sorted(bx, key=lambda b: -b[2] * b[3])[:n]
    return best, B


def order(bx, rows):
    bx = sorted(bx, key=lambda b: b[1] + b[3] / 2); per = len(bx) // rows; o = []
    for r in range(rows):
        o += sorted(bx[r * per:(r + 1) * per], key=lambda b: b[0])
    return o


def clean(c, B):
    fg = (np.linalg.norm(c.astype(np.float32) - B, axis=2) > 55).astype(np.uint8)
    k, l, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(fg, np.ones((7, 7), np.uint8)))
    if k <= 2: return c
    big = st[1:, 4].max(); keep = [i for i in range(1, k) if st[i, 4] > big * .15]
    c = c.copy(); c[~np.isin(l, keep)] = B; return c


def place(c, B, s, bottom=740):
    c = clean(c, B)
    c = cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4)
    out = np.full((756, 1344, 3), B, np.uint8); h, w = c.shape[:2]
    h, w = min(h, 750), min(w, 1340); c = c[:h, :w]
    oy, ox = bottom - h, (1344 - w) // 2; out[max(0, oy):oy + h, ox:ox + w] = c[max(0, -oy):]
    return out


def sheet(p, name, poses, kind):
    m = cv2.imread(p); n = len(poses); rows = 2 if n >= 8 else 1
    if kind in ("g", "g6"):          # chehre: seedha grid, sab ek jaise
        rows = 2; H_, W_ = m.shape[:2]; cols = n // rows; B = bgcol(m)
        for i, ps in enumerate(poses):
            r, c = divmod(i, cols); cut = m[r * H_ // rows:(r + 1) * H_ // rows, c * W_ // cols:(c + 1) * W_ // cols]
            s = min(700 / cut.shape[0], 1200 / cut.shape[1]); cv2.imwrite(f"src9/{name}_{ps}.jpg" if not ps.startswith("f_") else f"src9/{name}_{ps[2:]}.jpg", place(cut, B, s), [1, 95])
        return
    bx, B = boxes(m, n)
    if bx is None or len(bx) < n:
        H_, W_ = m.shape[:2]; cols = n // rows; bx = [np.array([c * W_ // cols, r * H_ // rows, W_ // cols, H_ // rows]) for r in range(rows) for c in range(cols)]
        print("GRID", name)
    bx = order(bx, rows)
    mh = max(b[3] for b in bx); mw = max(b[2] for b in bx); s = min(700 / mh, 1200 / mw)
    gl = max(b[1] + b[3] for b in bx[:n // rows]) if name.endswith(("_walk", "_run")) else None
    for ps, (x, y, w, h) in zip(poses, bx):
        y1 = (gl if gl else y + h) + 6
        c = m[max(0, y - 6):y1, max(0, x - 6):x + w + 6]
        cv2.imwrite(f"src9/{name}_{ps}.jpg", place(c, B, s), [1, 95])


def one(p, name):
    m = cv2.imread(p); bx, B = boxes(m, 1)
    x, y, w, h = bx[0] if bx else (0, 0, m.shape[1], m.shape[0])
    c = m[max(0, y - 8):y + h + 8, max(0, x - 8):x + w + 8]; s = min(740 / c.shape[0], 1300 / c.shape[1])
    cv2.imwrite(f"src9/{name}.jpg", place(c, B, s, 752), [1, 95])


os.makedirs("src9", exist_ok=True)
for k, (name, kind, poses) in J.items():
    (one(F[k], name) if kind == "one" else sheet(F[k], name, poses, kind))
for k, name in BGN.items():
    m = cv2.imread(F[k]); cv2.imwrite(f"src9/{name}.jpg", cv2.resize(m, (1344, 756), interpolation=cv2.INTER_AREA), [1, 95])
print(len(os.listdir("src9")))
