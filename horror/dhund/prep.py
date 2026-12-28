"""Laptop par ek dafa: zip_raw/NNN_*.jpg -> src9/<naam>.jpg (sheets kat kar alag pose). python prep.py"""
import glob, os
import cv2, numpy as np
F = {}
for p in glob.glob("zip_raw/*.jpg"):
    i = int(os.path.basename(p)[:3])
    if i == 82: continue                      # zip mein faltu tasveer
    F[91 - i if i < 82 else 92 - i] = p
WR = "walk_1 walk_2 walk_3 walk_4 run_1 run_2 run_3 run_4".split()
PE = ["peeth", "peeth2"]
F9 = "normal smile hansi sanjeeda fikr darr rona gussa blink".split()
J = {1: ("bilal_khara", "one", None), 2: ("bilal", "s", WR), 3: ("bilal", "s", PE), 4: ("bilal_f", "g9", F9),
     5: ("bilal", "s", "steer steer_dar steer_mud ghutna phenk flinch kalai phone".split()),
     6: ("rehmat_khara", "one", None), 7: ("rehmat", "s", WR), 8: ("rehmat", "s", PE), 9: ("rehmat_f", "g9", F9),
     10: ("rehmat", "s", "baitha steer_kheench chaabi utarna kheencha jeb kandha gira".split()),
     11: ("gulnaz_khara", "one", None), 12: ("gulnaz", "s", WR), 13: ("gulnaz", "s", PE), 14: ("gulnaz_f", "g9", F9),
     15: ("gulnaz", "s", "tokri ginti cheekh chhupi phool dua botal dupatta".split()),
     16: ("fazal_khara", "one", None), 17: ("fazal", "s", "walk_1 walk_2 walk_3 walk_4 khirki parda kheencha darwaza".split()),
     18: ("rehmat96", "s", ["khara", "steer"]), 19: ("shamsher_A", "one", None), 20: ("shamsherA", "s", ["botal", "jeep"]),
     21: ("shamsher_B", "one", None), 22: ("shamsher_khara", "one", None),
     23: ("shamsher", "s", "reng daur ulta lunge jhaank pakar botal lamba chhalang doobta".split()),
     24: ("shamsher", "s", WR), 25: ("shamsher_f", "g8", "band khula cheekh blink off ghurra hansi darr".split()),
     26: ("shamsher_close1", "one", None), 27: ("shamsher_close2", "one", None), 28: ("shamsher_haath", "one", None),
     29: ("shamsher_ulta", "one", None), 30: ("shamsher", "s", ["sil", "sil2"]), 31: ("shamsher_badtar", "one", None),
     32: ("maqbool", "s", ["haath", "ishara"]), 33: ("sawari_chehre", "one", None), 34: ("sawari_cheekh", "one", None), 35: ("sawari_haath", "one", None)}
BGN = dict(zip(range(36, 92), """adda nahar_sadak windscreen windscreen_laal bus_andar cabin_side mirror laalpari_peeche laalpari_side laalpari_khirki jeep_dhancha pul_side pul_saamne paani darwaza chhat pichhla_sheesha bus_latki pul_subah b96_pul b96_jeep b96_kachehri
cu_guchha cu_jeb cu_geela_haath cu_ghari cu_radio cu_tokri cu_chappal cu_guchha_sadak cu_chaabi_hawa cu_kalai cu_phone cu_chappal_pul cu_phool_paani cu_dupatta
sc_cabin sc_gulnaz_seat sc_fazal_khirki sc_steering sc_ulta sc_fazal_kheench sc_girebaan sc_haath_seat sc_barabar sc_rehmat_aankhen kh_rehmat sc_dhakka sc_phenk sc_khatma sc_1996_jeep sc_1996_takkar sc_1996_gawahi sc_subah thumb1 thumb2""".split()))
assert len(BGN) == 56, len(BGN)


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



def grid(p, name, poses, rows, cols):
    m = cv2.imread(p); H_, W_ = m.shape[:2]; B = bgcol(m)
    for i, ps in enumerate(poses):
        r, c = divmod(i, cols); cut = m[r * H_ // rows:(r + 1) * H_ // rows, c * W_ // cols:(c + 1) * W_ // cols]
        s = min(700 / cut.shape[0], 1200 / cut.shape[1]); cv2.imwrite(f"src9/{name}_{ps}.jpg", place(cut, B, s), [1, 95])


os.makedirs("src9", exist_ok=True)
for k, (name, kind, poses) in J.items():
    if kind == "one": one(F[k], name)
    elif kind == "g9": grid(F[k], name, poses, 3, 3)
    elif kind == "g8": grid(F[k], name, poses, 2, 4)
    else: sheet(F[k], name, poses, kind)
for k, name in BGN.items():
    m = cv2.imread(F[k]); cv2.imwrite(f"src9/{name}.jpg", cv2.resize(m, (1344, 756), interpolation=cv2.INTER_AREA), [1, 95])
print(len(os.listdir("src9")))
