"""Laptop par ek dafa: rona_raw/NNN_*.jpg -> src9/<naam>.jpg (sheets kat kar alag pose, ek sheet ka ek hi scale).
python prep.py"""
import glob, os
import cv2, numpy as np
RAW = "../rona_raw"
F = {int(os.path.basename(p)[:3]): p for p in glob.glob(f"{RAW}/*.jpg")}
S1 = "khara chalna peeth daurna dara cheekh mudna hamla zakhmi gussa".split()
S2 = "baat ishara sunna kursi zameen sona karwat ghutna jhukna khana".split()
CH = "normal smile hansi sanjeeda fikr darr rona gussa".split()
R1 = "khara chalna peeth reng kona hamla mudna uthana darr ulta".split()
R2 = "side peeth jhaank jhuk pakar chhipkali ulta2 matka simat phaar".split()
RC = "still grin munh shikar soongh cheekh darr chhilna".split()
W4 = "1 2 3 4".split()
# file no -> (naam, qism, poses)
J = {1: ("bashir", "s", S1), 2: ("bashir", "s", S2), 3: ("bashir_f", "g", CH), 4: ("bashir_f", "g", "blink scared scream pakka".split()),
     5: ("bashir", "one", None), 6: ("bashir_walk", "s", W4), 7: ("bashir_run", "s", W4),
     8: ("ghazala", "s", S1), 9: ("ghazala", "s", S2), 10: ("ghazala_f", "g", CH), 11: ("ghazala_f", "g", "blink scared scream pyaar".split()),
     12: ("ghazala", "one", None), 13: ("ghazala_walk", "s", W4), 14: ("ghazala_run", "s", W4),
     15: ("bakht", "s", S1), 16: ("bakht", "s", S2), 17: ("bakht_f", "g", CH), 18: ("bakht_f", "g", "blink scared scream sharm".split()),
     19: ("bakht", "one", None), 20: ("bakht_walk", "s", W4),
     21: ("gamoo", "s", S1), 22: ("gamoo", "s", S2), 23: ("gamoo_f", "g", CH), 24: ("gamoo_f", "g", "blink scared scream pachta".split()),
     25: ("gamoo", "one", None), 26: ("gamoo_walk", "s", W4),
     27: ("bashir_toota", "one", None), 28: ("ghazala_lori", "one", None), 29: ("ghazala_lori2", "one", None), 30: ("ghazala_hosp", "one", None),
     31: ("barkat", "one", None), 32: ("barkat_naqal", "one", None), 33: ("barkat_darr", "one", None),
     34: ("rona_b", "one", None), 35: ("rona_full", "one", None), 36: ("rona", "s", R1), 37: ("rona", "s", R2), 38: ("rona_f", "g", RC),
     41: ("rona_haath", "one", None), 42: ("rona_peeche", "one", None), 43: ("rona_pighal", "one", None),
     44: ("bacha_sota", "one", None), 45: ("bacha_ghoor", "one", None), 46: ("bacha_rota", "one", None), 47: ("bacha_taali", "one", None),
     48: ("bacha_sikur", "one", None), 49: ("bacha_silai", "one", None), 50: ("bacha_reng", "one", None), 51: ("khol_palna", "one", None)}
BGN = {39: "rona_cu1", 40: "rona_cu2", 52: "khet_din", 53: "aangan", 54: "aangan_subah", 55: "bhatti_shaam", 56: "bhatti_raat", 57: "darwaza_raat",
       58: "mendh", 59: "ganna_andar", 60: "tahli", 61: "tahli_jali", 62: "kamra_raat", 63: "kamra_din", 64: "khaat_din", 65: "sehan",
       66: "gali_raat", 67: "shaadi84", 68: "bhatti84", 69: "hosp", 70: "kamra_aakhir",
       71: "sc_doodh", 72: "sc_sote", 73: "sc_bakht_soti", 74: "sc_daranti", 75: "sc_gamoo_khaat", 76: "sc_taane", 77: "sc_lori", 78: "sc_lori2",
       79: "sc_kona", 80: "sc_hosp", 81: "sc_aakhir", 82: "sc_bhatti", 83: "sc_muqabla",
       84: "i_dhaage7", 85: "i_dhaaga1", 86: "i_dhaage5", 87: "i_dhaage6", 88: "i_katora", 89: "i_tahli_bacha", 90: "i_ghutne",
       91: "i_lalten", 92: "i_daranti", 93: "i_karhai", 94: "i_aankhein", 95: "i_pagri", 96: "i_palna",
       97: "k_gamoo", 98: "k_barkat", 99: "k_bakht", 100: "k_dupatta", 101: "k_baazu", 102: "saya"}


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
