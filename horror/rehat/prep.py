"""Laptop par ek dafa: rona_raw/NNN_*.jpg -> src9/<naam>.jpg (sheets kat kar alag pose, ek sheet ka ek hi scale).
python prep.py"""
import glob, os
import cv2, numpy as np
RAW = "../rehat_raw"
F = {int(os.path.basename(p)[:3]): p for p in glob.glob(f"{RAW}/*.jpg")}
S1 = "khara chalna peeth daurna dara cheekh mudna hamla zakhmi gussa".split()
S2 = "baat ishara sunna kursi zameen sona karwat ghutna jhukna khana".split()
CH = "normal smile hansi sanjeeda fikr darr rona gussa".split()
R1 = "khara chalna peeth reng kona hamla mudna uthana darr ulta".split()
R2 = "side peeth jhaank jhuk pakar chhipkali ulta2 matka simat phaar".split()
RC = "still grin munh shikar soongh cheekh darr chhilna".split()
W4 = "1 2 3 4".split()
# file no -> (naam, qism, poses)
F8 = "normal scared scream cry blink pakka sukoon x8".split()
J = {1: ("laajo", "s", S1), 2: ("laajo", "s", S2), 3: ("laajo_f", "g", CH), 4: ("laajo", "one", None), 5: ("laajo_f2", "g", F8),
     6: ("laajo_walk", "s", W4), 7: ("laajo_run", "s", W4), 8: ("laajo_dari", "one", None), 9: ("laajo_subah", "one", None),
     10: ("janki", "s", S1), 11: ("janki", "s", S2), 12: ("janki_f", "g", CH), 13: ("janki", "one", None), 14: ("janki_f2", "g", F8),
     15: ("janki_walk", "s", W4), 16: ("janki_run", "s", W4), 17: ("janki_patti", "one", None),
     18: ("lakh", "s", S1), 19: ("lakh", "s", S2), 20: ("lakh_f", "g", CH), 21: ("lakh", "one", None), 22: ("lakh_f2", "g", F8),
     23: ("lakh_walk", "s", W4), 24: ("lakh_run", "s", W4), 25: ("lakhj", "s", S1),
     26: ("jodha_f", "g", CH), 27: ("jodha", "one", None), 28: ("jodha_f2", "g", F8), 97: ("jodha", "s", S1),
     29: ("jamna_a", "one", None), 83: ("jamna_aw", "one", None), 84: ("jamna_arota", "one", None),
     30: ("jamna_full", "one", None), 31: ("jamna_cheekh", "one", None), 32: ("jamna_baazu", "one", None), 33: ("jamna_b", "one", None),
     34: ("jamna_khirki", "one", None), 79: ("jamna_cu3", "one", None), 106: ("jamna_cu1", "one", None), 107: ("jamna_khara", "one", None),
     80: ("jamna_f", "g", "still grin munh shikar soongh cheekh darr chhilna".split()),
     81: ("jamna", "s", "khara chalna peeth reng kona hamla mudna uthana darr ulta".split()),
     82: ("jamna", "s", "side peeth jhaank jhuk pakar chhipkali ulta2 matka simat phaar".split()),
     88: ("ullu", "s", "a b c d e f".split()), 89: ("bail", "s", "khara chalna daurna kheench baith uchhal".split())}
BGN = {87: "khet_raasta", 101: "rehat_din", 85: "rehat_raat", 86: "rehat_raat2", 103: "rehat_aakhir", 35: "rehat_band", 36: "kuan_andar",
       37: "aangan_shaam", 38: "aangan_raat", 90: "aangan_raat2", 91: "kotha_din", 93: "kotha_raat", 94: "khirki_pov", 92: "khirki_pov2",
       95: "daraar", 39: "kotha_girta", 40: "malba_subah", 96: "sandook", 98: "ret_lakeer", 99: "fb_kuan", 100: "fb_bhara",
       104: "i_nishan", 105: "i_thamba", 41: "i_tasveer", 102: "i_tasveer2", 42: "i_chooriyan", 43: "i_matka", 44: "i_dhaaga", 45: "i_paani",
       46: "i_takhna", 47: "i_rassi", 48: "i_angootha", 49: "i_hasiya", 50: "i_bailrassi", 51: "i_haath_malba",
       52: "sc_sote", 53: "sc_khaali", 54: "sc_ghara", 55: "sc_hookah", 56: "sc_kalai", 57: "sc_sandook", 58: "sc_neend", 59: "sc_thodi",
       60: "sc_dhaaga", 61: "sc_patti", 62: "sc_jodha", 63: "sc_mashaal", 64: "sc_bail", 65: "sc_malba",
       66: "k_jodha", 67: "k_pahiya", 68: "k_aks", 69: "k_chooriyan", 70: "k_jamna_laajo", 71: "k_lakh_gala", 72: "k_lakh_daraar",
       73: "k_takhna", 74: "k_thamba", 75: "k_chhat", 76: "k_khirki", 77: "k_fb", 78: "k_tukre"}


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
    if kind == "g":          # chehre: seedha grid, sab ek jaise
        H_, W_ = m.shape[:2]; cols = n // rows; B = bgcol(m)
        for i, ps in enumerate(poses):
            r, c = divmod(i, cols); cut = m[r * H_ // rows:(r + 1) * H_ // rows, c * W_ // cols:(c + 1) * W_ // cols]
            s = min(700 / cut.shape[0], 1200 / cut.shape[1]); cv2.imwrite(f"src9/{name}_{ps}.jpg", place(cut, B, s), [1, 95])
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
