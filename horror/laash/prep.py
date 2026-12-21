"""LAPTOP: up/*.jpg (4x saaf) -> cut/b_<manzar>.jpg (2688x1512) + cut/c_<hissa>.png (safed background kata hua).
Sheet ke hisse seg/boxes.json (asal 1376 px) se, sar ki qataarein barabar hisson mein."""
import sys, os, json, cv2, numpy as np
sys.path.insert(0, "../_safed")
from safed_cut import cut

BX = json.load(open("seg/boxes.json"))
os.makedirs("cut", exist_ok=True)
U = lambda n: cv2.imread(f"up/{n}.jpg")
BG = "pul_raat pul2 peechla vanbhoot ghar muqabla mithu_kamra cabin kamra stretcher gali highway ward murdaghar amma_ghar paani shisha hospital garage kabaar bashir_kamra saya mirror basti mg_khoon qabar".split()
# sheet ke pose: naam -> (sheet, box number)
POSE = dict(
    saleem_front=("s_saleem", 0), saleem_34=("s_saleem", 1), saleem_sideL=("s_saleem", 2), saleem_sideR=("s_saleem", 3), saleem_back=("s_saleem", 4), saleem_walk=("s_saleem", 5), saleem_run=("s_saleem", 6),
    saleem_hands=("s_saleem", 7), saleem_point=("s_saleem", 8), saleem_sit=("s_saleem", 9), saleem_sack=("s_saleem", 10), saleem_note=("s_saleem", 11), saleem_side_head=("s_saleem", 19),
    bashir_front=("s_bashir", 0), bashir_34=("s_bashir", 1), bashir_sideL=("s_bashir", 2), bashir_sideR=("s_bashir", 3), bashir_back=("s_bashir", 4), bashir_walk=("s_bashir", 5), bashir_run=("s_bashir", 6),
    bashir_hands=("s_bashir", 7), bashir_rod=("s_bashir", 8), bashir_point=("s_bashir", 9), bashir_sit=("s_bashir", 10), bashir_kneel=("s_bashir", 11), bashir_fall=("s_bashir", 12), bashir_side_head=("s_bashir", 20),
    gaama_front=("s_gaama", 0), gaama_34=("s_gaama", 1), gaama_sideL=("s_gaama", 2), gaama_sideR=("s_gaama", 3), gaama_back=("s_gaama", 4), gaama_walk=("s_gaama", 5), gaama_hands=("s_gaama", 8), gaama_laugh=("s_gaama", 12), gaama_run=("s_gaama", 6), gaama_fall=("s_gaama", 11),
    amma_front=("s_amma", 0), amma_34=("s_amma", 1), amma_side=("s_amma", 2), amma_back=("s_amma", 4), amma_lamp=("s_amma", 14), amma_sit=("s_amma", 11), amma_kneel=("s_amma", 12), amma_hands=("s_amma", 8),
    rafiq_front=("s_rafiq", 0), rafiq_34=("s_rafiq", 1), rafiq_side=("s_rafiq", 2), rafiq_back=("s_rafiq", 4), rafiq_bricks=("s_rafiq", 11), rafiq_walk=("s_rafiq", 5),
    g_crouch=("s_bhoot", 0), g_crouch34=("s_bhoot", 1), g_crawl=("s_bhoot", 2), g_back=("s_bhoot", 3), g_stretch=("s_bhoot", 4), g_reach=("s_bhoot", 5), g_knock=("s_bhoot", 6), g_hand=("s_bhoot", 7), g_hand2=("s_bhoot", 8), g_hand3=("s_bhoot", 9), g_chain=("s_bhoot", 13), g_muffler=("s_bhoot", 12),
    mithu_sit=("p_mithu", 0), mithu_knock=("p_mithu", 1), mithu_cry=("p_mithu", 2), bboorha_sit=("p_bboorha", 0), bboorha_side=("p_bboorha", 1), bboorha_face=("p_bboorha", 2))
# sar ki qataar: naam -> (sheet, pehla box, aakhri box, kitne sar)
HEADS = dict(saleem=("s_saleem", 21, 31, 12), bashir=("s_bashir", 22, 27, 14), gaama=("s_gaama", 21, 26, 14), rafiq=("s_rafiq", 22, 33, 12), bhoot=("s_bhoot", 14, 23, 10))
AMMA_H = list(range(25, 40))       # amma ke sar alag alag mile (30, 32 pairon ke: hatao)
# poori tasveer cutout (safed background)
WHOLE = "p_gface p_gsil p_gkhula p_gjaw p_note p_haathsar p_muffler p_saleemhaath p_steering p_vanback p_taboot p_rafiqA p_register p_ungli p_bori p_bhoot p_van p_taboot2 p_rafiqB p_dust p_mudface".split()


HOLE = ("g_", "gkhula", "gsil", "ungli", "bhoot", "bori", "taboot2", "bboorha", "mithu", "steering", "saleemhaath")


def save_c(name, m, maxh=None):
    o = cut(m)
    if name.startswith(HOLE) and not name.startswith("bhoot_h"):      # band safed chhed (taangon ke beech) bhi background
        c = m[..., :3].astype(np.int16)
        wh = ((c.min(2) > 238) & (c.max(2) - c.min(2) < 18)).astype(np.uint8)
        k, l, st, _ = cv2.connectedComponentsWithStats(wh)
        for i in range(1, k):
            if st[i, 4] > 60:
                o[..., 3][l == i] = 0
    ys, xs = np.where(o[..., 3] > 20)
    o = o[max(0, ys.min() - 8):ys.max() + 9, max(0, xs.min() - 8):xs.max() + 9]
    if maxh and o.shape[0] > maxh:
        o = cv2.resize(o, (round(o.shape[1] * maxh / o.shape[0]), maxh), interpolation=cv2.INTER_AREA)
    cv2.imwrite(f"cut/c_{name}.png", o)
    return o.shape


def crop(n, box, pad=6):
    m = U(n)
    s = m.shape[1] / 1376
    x, y, w, h = box
    x0, y0, x1, y1 = [int(round(v * s)) for v in (x - pad, y - pad, x + w + pad, y + h + pad)]
    return m[max(0, y0):y1, max(0, x0):x1]


def only(n, box, pad=4):
    """box ke andar sirf sab se bara jism (saath wale ka tukra na aaye)"""
    m = crop(n, box, pad)
    o = cut(m)
    a = (o[..., 3] > 40).astype(np.uint8)
    k, l, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(a, np.ones((7, 7), np.uint8)))
    if k > 2:
        j = 1 + int(np.argmax(st[1:, 4]))
        keep = (l == j)
        m = m.copy()
        m[~keep] = 255
    return m


if __name__ == "__main__":
    what = sys.argv[1:] or ["bg", "pose", "heads", "whole"]
    if "bg" in what:
        for n in BG:
            m = U(n)
            m = cv2.resize(m, (2688, 1512), interpolation=cv2.INTER_AREA)
            cv2.imwrite(f"cut/b_{n}.jpg", m, [1, 86])
        print("bg", len(BG))
    if "pose" in what:
        for k, (n, j) in POSE.items():
            print(k, save_c(k, only(n, BX[n][j]), 1200))
    if "heads" in what:
        def row(who, n, A, B, cnt):
            x0, x1 = A[0], B[0] + B[2]
            y0, y1 = min(A[1], B[1]), max(A[1] + A[3], B[1] + B[3])
            w = (x1 - x0) / cnt
            sc = U(n).shape[1] / 1376
            col = (cut(crop(n, (x0, y0, x1 - x0, y1 - y0), 0))[..., 3] > 40).sum(0)
            cuts = [x0]
            for i in range(1, cnt):
                e = i * w * sc
                lo, hi = int(max(0, e - .3 * w * sc)), int(min(len(col) - 1, e + .3 * w * sc))
                cuts.append(x0 + (lo + int(np.argmin(col[lo:hi]))) / sc)
            cuts.append(x1)
            L = []
            for i in range(cnt):
                m = only(n, (cuts[i], y0, cuts[i + 1] - cuts[i], y1 - y0), 1)
                o = cut(m)
                ys, xs = np.where(o[..., 3] > 40)
                L.append((o, (xs.min() + xs.max()) / 2))
            H0 = max(o.shape[0] for o, _ in L)
            half = int(max(max(cx, o.shape[1] - cx) for o, cx in L)) + 24
            for i, (o, cx) in enumerate(L):
                cv = np.zeros((H0, 2 * half, 4), np.uint8)
                ox = int(round(half - cx))
                cv[:o.shape[0], ox:ox + o.shape[1]] = o[:, :min(o.shape[1], 2 * half - ox)]
                s_ = 760 / H0
                cv = cv2.resize(cv, (round(cv.shape[1] * s_), 760), interpolation=cv2.INTER_AREA)
                cv2.imwrite(f"cut/c_{who}_h{i}.png", cv)
            print(who, cnt, cv.shape)
        for who, (n, a, b, cnt) in HEADS.items():
            if who == "bhoot":
                continue
            row(who, n, BX[n][a], BX[n][b], cnt)
        row("amma", "s_amma", BX["s_amma"][25], BX["s_amma"][39], 13)
    if "whole" in what:
        for n in WHOLE:
            print(n, save_c(n[2:], U(n), 1300))
