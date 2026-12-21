"""Laash Gaari. Angootha wala dhancha (data.json ke waqt par shot list, 2.35:1, upar neeche patti, neeche captions,
punch-in, fog, grain, motion.scare/tense) + horror_fx transitions + sheet ke chehron se lip-sync aur palak.
python anim.py list | python anim.py test u.jpg <sec>.. | python anim.py <k> <n>"""
import bisect, json, os, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import motion as mo
import horror_fx as X

cv2.setNumThreads(1)
FONT = os.environ.get("CAPFONT", "C:/Windows/Fonts/segoeuib.ttf")
FPS, W, H, BAR = 24, 1920, 816, 132
D = json.load(open("data.json", encoding="utf-8"))
N = int(D["dur"] * FPS)
LIP, CUE = D["lip"], D["cue"]
LN = {q["id"]: q for q in D["lines"]}
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
lerp = lambda a, b, t: a + (b - a) * t


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


a_ = lambda i, d=0: LN[i]["t0"] + d
e_ = lambda i, d=0: LN[i]["t1"] + d


def w_(i, frag, nth=0, d=0):
    import re
    ro = re.findall(r"[\w']+", LN[i]["ro"].lower())
    h = [j for j, q in enumerate(ro) if q.startswith(frag)]
    w = LN[i]["w"]
    return w[min(len(w) - 1, round(h[min(nth, len(h) - 1)] * (len(w) - 1) / max(1, len(ro) - 1)))] + d


# ------------------------------------------------ tasveerein (cut.py ke npy)
_C, _B = {}, {}


def img(k):
    if k not in _C:
        if len(_C) > 60:
            _C.clear()
        c = np.load(f"c_{k}.npy").astype(np.float32)
        c[..., :3] *= c[..., 3:] / 255
        _C[k] = c
    return _C[k]


def bgi(k, blur=0):
    if (k, blur) not in _B:
        if len(_B) > 10:
            _B.clear()
        b = np.load(f"b_{k}.npy")
        _B[(k, blur)] = cv2.GaussianBlur(b, (0, 0), blur) if blur else b
    return _B[(k, blur)]


V = [1., W / 2, H / 2, W / 2, H / 2]      # punch-in
vt = lambda x, y: ((x - V[1]) * V[0] + V[3], (y - V[2]) * V[0] + V[4])
CAM = [1344., 756., 2688.]


def w2s(x, y):
    s = W / CAM[2]
    return W / 2 + (x - CAM[0]) * s, H / 2 + (y - CAM[1]) * s


def cam(b, c, rot=0.):
    CAM[:] = c
    s = W / c[2] * V[0]
    tx, ty = vt(W / 2 - c[0] * W / c[2], H / 2 - c[1] * W / c[2])
    M = np.float32([[s, 0, tx], [0, s, ty]])
    if rot:
        R = cv2.getRotationMatrix2D((W / 2, H / 2), rot, 1)
        M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2].astype(np.float32)
    return cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_AREA if s < .8 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)


def over(f, m, col):
    m = m[..., None]
    return f * (1 - m) + np.float32(col) * m


def glow(f, x, y, r, col, a):
    x, y = vt(x, y)
    r *= V[0]
    return f + np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r))[..., None] * np.float32(col) * a


FOG = cv2.resize(cv2.imread("fog.png", -1)[..., 3], (W, 516)).astype(np.float32) / 255


def fog(f, t, a, y=330, sp=45, col=(150, 140, 130)):
    o = np.roll(FOG, -int(t * sp) % W, 1)[:H - y] * a
    f[y:y + len(o)] = over(f[y:y + len(o)], o, col)
    return f


VG = 1 - .62 * ss(.45, 1.15, np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2) * .8))[..., None]
GR = np.random.default_rng(1).normal(0, 4.2, (H + 200, W + 200, 1)).astype(np.float32)


# ------------------------------------------------ chehre: lip-sync + palak (sheet ke sar badal kar)
def lip(t):
    i = min(int(round(t * FPS)), len(LIP) - 1)
    v = .22 * LIP[max(0, i - 1)] + .56 * LIP[i] + .22 * LIP[min(len(LIP) - 1, i + 1)]
    return v if v > .06 else 0.


def blink(t, off=0.):
    return (t + off) % 3.3 < .13


cur_spk = None
# har kirdar: mood -> (band munh, aadha, khula, aankh band)
HEADS = dict(
    S=dict(calm=("saleem_h0", "saleem_h10", "saleem_h10", "saleem_h9"), dar=("saleem_h3", "saleem_h4", "saleem_h4", "saleem_h9"), dehshat=("saleem_h4", "saleem_h11", "saleem_h11", None),
           sad=("saleem_h7", "saleem_h10", "saleem_h10", "saleem_h9"), shak=("saleem_h8", "saleem_h10", "saleem_h10", "saleem_h9"), cry=("saleem_h6", "saleem_h6", "saleem_h6", None), cheekh=("saleem_h5", "saleem_h5", "saleem_h5", None)),
    B=dict(calm=("bashir_h0", "bashir_h12", "bashir_h11", "bashir_h10"), smile=("bashir_h1", "bashir_h12", "bashir_h11", "bashir_h10"), dar=("bashir_h3", "bashir_h4", "bashir_h4", "bashir_h10"),
           gussa=("bashir_h8", "bashir_h11", "bashir_h13", None), shak=("bashir_h9", "bashir_h12", "bashir_h11", "bashir_h10"), dehshat=("bashir_h5", "bashir_h13", "bashir_h13", None), sad=("bashir_h7", "bashir_h11", "bashir_h12", "bashir_h10")),
    K=dict(calm=("gaama_h0", "gaama_h11", "gaama_h12", "gaama_h10"), hans=("gaama_h2", "gaama_h2", "gaama_h2", None), dar=("gaama_h3", "gaama_h4", "gaama_h4", "gaama_h10"), dehshat=("gaama_h5", "gaama_h13", "gaama_h13", None)),
    A=dict(calm=("amma_h0", "amma_h11", "amma_h11", "amma_h10"), cry=("amma_h6", "amma_h6", "amma_h6", None), cheekh=("amma_h12", "amma_h12", "amma_h12", None), dar=("amma_h3", "amma_h4", "amma_h4", "amma_h10")),
    G=dict(calm=("bhoot_h0", "bhoot_h3", "bhoot_h4", None), khula=("bhoot_h5", "bhoot_h5", "bhoot_h5", None), sad=("bhoot_h8", "bhoot_h3", "bhoot_h4", None), smile=("bhoot_h2", "bhoot_h3", "bhoot_h4", None)),
    R=dict(calm=("rafiq_h0", "rafiq_h10", "rafiq_h10", "rafiq_h9"), smile=("rafiq_h1", "rafiq_h10", "rafiq_h10", "rafiq_h9")))


def head_key(who, mood, t, spk, fixed=None, off=0.):
    if fixed:
        return fixed
    c, h, o, b = HEADS[who][mood]
    m = lip(t) if spk == who else 0.
    if m > .42:
        return o
    if m > .12:
        return h
    if b and blink(t, off):
        return b
    return c


# ------------------------------------------------ Angootha wala lip-sync: ek hi sar, sirf jabra aur munh aawaz se hilta hai
HR = dict(
    saleem=dict(ey=((170, 303), (313, 303)), hw=38, top=288, bot=320, m=(180, 458, 247, 466, 315, 458), jaw=118, chin=565, neck=600, d=42),
    bashir=dict(ey=((247, 306), (422, 308)), hw=42, top=290, bot=325, m=(250, 468, 310, 480, 375, 468), jaw=150, chin=640, neck=690, d=40),
    gaama=dict(ey=((264, 270), (441, 271)), hw=40, top=255, bot=288, m=(292, 452, 358, 462, 425, 452), jaw=190, chin=595, neck=640, d=40),
    rafiq=dict(ey=((182, 305), (328, 305)), hw=38, top=290, bot=322, m=(200, 447, 262, 452, 325, 447), jaw=125, chin=560, neck=620, d=40),
    amma=dict(ey=((254, 290), (409, 290)), hw=40, top=275, bot=305, m=(275, 430, 335, 437, 395, 428), jaw=140, chin=520, neck=600, d=30))
# mood -> (sar number, munh warp ho sakta hai: 1 = band munh wala sar)
HM = dict(
    S=dict(calm=(0, 1), smile=(1, 1), dar=(3, 1), sad=(7, 1), shak=(8, 1), cry=(6, 1), dehshat=(5, 0), cheekh=(11, 0)),
    B=dict(calm=(0, 1), smile=(1, 1), dar=(3, 1), gussa=(8, 1), shak=(9, 1), sad=(7, 1), dehshat=(5, 0)),
    K=dict(calm=(0, 1), hans=(2, 0), dar=(3, 1), dehshat=(5, 0)),
    A=dict(calm=(0, 1), cry=(6, 1), cheekh=(12, 0), dar=(3, 1)),
    R=dict(calm=(0, 1), smile=(1, 1)))
NM = dict(S="saleem", B="bashir", K="gaama", A="amma", R="rafiq")
_H = {}


def blinkv(t, off=0.):
    p = (t + off) % 3.1
    return 0 if p > .25 else (.35 if p < .04 else .75 if p < .08 else 1. if p < .13 else .65 if p < .19 else .3)


def hbase(k, who, lid):
    key = (k, lid)
    if key not in _H:
        if len(_H) > 160:
            _H.clear()
        c = np.load(f"c_{k}.npy").copy()
        if lid:
            r = HR[who]
            for x, y in r["ey"]:
                yc = int(r["bot"] + 45)
                col = np.median(c[yc - 3:yc + 4, int(x) - 3:int(x) + 4, :3].reshape(-1, 3), 0)
                u = np.linspace(-1, 1, 26)
                t_, b_ = r["top"] - 5, r["bot"] + 3
                top = np.c_[x + u * r["hw"], y + (t_ - y) * np.sqrt(1 - u * u)]
                low = np.c_[x + u * r["hw"], y + (lerp(t_, b_, lid) - y) * np.sqrt(1 - u * u)]
                cv2.fillPoly(c, [np.int32(np.vstack([top, low[::-1]]) * 16)], (*[int(v) for v in col], 255), cv2.LINE_AA, 4)
                cv2.polylines(c, [np.int32(low * 16)], False, (12, 12, 18, 255), 5, cv2.LINE_AA, 4)
        f = c.astype(np.float32)
        f[..., :3] *= f[..., 3:] / 255
        _H[key] = f
    return _H[key]


def draw_head(f, who, k, warp, cx, by, h, t, light, mouth, off=0., tilt=0., fl=False):
    r = HR[who]
    c = hbase(k, who, blinkv(t, off) if warp else 0)
    hh, ww = c.shape[:2]
    s = h / hh
    x0, x1 = int(max(0, cx - ww * s / 2 - 30)), int(min(W, cx + ww * s / 2 + 30))
    y0, y1 = int(max(0, by - hh * s - 30)), int(min(H, by + 2))
    if x1 - x0 < 3 or y1 - y0 < 3:
        return f
    sl = np.s_[y0:y1, x0:x1]
    u, v = xx[sl] - cx, yy[sl] - by
    if fl:
        u = -u
    mx, my = u / s + ww / 2, v / s + hh
    ny = r["neck"]
    wt = 1 - ss(ny - 130, ny + 60, my)
    a = np.deg2rad(tilt + .9 * np.sin(t * 1.15 + off))
    mcx = (r["m"][0] + r["m"][4]) / 2
    dx, dy = mx - mcx, my - ny
    mx = mx + wt * dy * np.sin(a)
    my = my - wt * dx * np.sin(a) + 3.5 * np.sin(t * 1.9 + off) * (1 - ss(ny + 80, hh, my))
    gap = None
    if warp and mouth > .03:
        xa, ya, xm, ym, xb, yb = r["m"]
        d = mouth * r["d"]
        hw_, ccx = (xb - xa) / 2 * .84, (xa + xb) / 2
        uu = (mx - ccx) / hw_
        pr = np.sqrt(np.clip(1 - uu * uu, 0, 1))
        jp = np.clip(1 - ((mx - ccx) / r["jaw"]) ** 2, 0, 1)
        ll = np.where(mx < xm, lerp(ya, ym, 1 - np.clip((xm - mx) / (xm - xa), 0, 1) ** 2), lerp(yb, ym, 1 - np.clip((mx - xm) / (xb - xm), 0, 1) ** 2))
        q = ss(0, 60, my - ll)
        shf = d * (pr * (1 - q) + jp * q) * (1 - ss(r["chin"] - 20, r["chin"] + 110, my))
        gap = (my > ll) & (my < ll + d * pr)
        rel = np.clip((my - ll) / np.maximum(d * pr, 1), 0, 1)
        my = np.where(my >= ll + d * pr, my - shf, my)
    o = cv2.remap(c, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    if gap is not None and gap.any():
        g = cv2.GaussianBlur(gap.astype(np.float32), (0, 0), max(.5, 1.1 * s))[..., None]
        col = np.zeros_like(o)
        col[...] = (28, 18, 54, 255)
        col[(np.abs(uu) < .78) & (rel < .28)] = (214, 228, 236, 255)
        col[(((mx - ccx) / (hw_ * .6)) ** 2 + ((rel - 1.05) / .42) ** 2) < 1] = (74, 68, 150, 255)
        o = col * g + o * (1 - g)
    f[sl] = o[..., :3] * np.float32(light) + f[sl] * (1 - o[..., 3:] / 255)
    return f


def paste(f, k, cx, by, h, al=1., light=(1, 1, 1), fl=False, rot=0., world=True):
    """cutout k: cx,by = neeche ka darmiyan, h = unchai. world=True -> manzar ke px (camera ke saath)"""
    c = img(k)
    hh, ww = c.shape[:2]
    if world:
        s_ = W / CAM[2]
        cx, by = w2s(cx, by)
        h = h * s_
    X_, Y_ = vt(cx, by)
    s = h / hh * V[0]
    if s <= 0 or al <= 0:
        return f
    M = np.float32([[s * (-1 if fl else 1), 0, X_ - (-1 if fl else 1) * ww * s / 2], [0, s, Y_ - hh * s]])
    if rot:
        R = cv2.getRotationMatrix2D((X_, Y_ - hh * s / 2), rot, 1)
        M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2].astype(np.float32)
    x0, y0 = max(0, int(min(M[0, 2], M[0, 2] + M[0, 0] * ww) - 60)), max(0, int(M[1, 2] - 60))
    x1, y1 = min(W, int(max(M[0, 2], M[0, 2] + M[0, 0] * ww) + 60)), min(H, int(M[1, 2] + hh * s + 60))
    if x1 - x0 < 2 or y1 - y0 < 2:
        return f
    M2 = M.copy()
    M2[0, 2] -= x0
    M2[1, 2] -= y0
    o = cv2.warpAffine(c, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    a = o[..., 3:] / 255 * al
    f[y0:y1, x0:x1] = o[..., :3] * np.float32(light) * al + f[y0:y1, x0:x1] * (1 - a)
    return f


# ------------------------------------------------ shots
SH, TR, SCARE, DREAD, BLK = [], [], [], [], []
Lp = lambda v, p: lerp(v[0], v[1], p) if isinstance(v, tuple) else v


def shot(t0, bg, c0, c1=None, ch=(), g=(1, 1, 1), blur=0, fx=None, post=None, pre=None, split=True, ease=True, rot=0.):
    SH.append(dict(t=t0, bg=bg, c0=c0, c1=c1 or c0, ch=list(ch), g=g, blur=blur, fx=fx or {}, post=post, pre=pre, split=split, ease=ease, rot=rot))


def steps(t, a, n=3, per=1.):
    """thehrao: harkat ruk ruk kar (lehar nahi). a..: shuru se kitne qadam"""
    return np.floor(t / per) / n


def draw(S, t, i):
    p = np.clip((t - S["t"]) / max(.1, S["end"] - S["t"]), 0, 1)
    e = ss(0, 1, p) if S["ease"] else p
    c = [lerp(a, b, e) for a, b in zip(S["c0"], S["c1"])]
    fx = S["fx"]
    if "rumble" in fx:          # gaari ka jhatka: be-tarteeb, lehar nahi
        r = np.random.default_rng(i // 2)
        c[0] += r.normal() * fx["rumble"]
        c[1] += r.normal() * fx["rumble"]
    if S["bg"] is None:
        f = np.zeros((H, W, 3), np.float32)
        CAM[:] = [W / 2, H / 2, W]
    else:
        b = bgi(S["bg"], S["blur"])
        if S["pre"]:
            b = S["pre"](b, t, p)
        f = cam(b, c, S["rot"]) * np.float32(S["g"])
    for x, y, r_, col, a in fx.get("lamp", ()):
        X_, Y_ = w2s(x, y)
        f = glow(f, X_, Y_, r_ * W / CAM[2], col, a * (1 + .08 * np.sin(t * 19) + .06 * np.sin(t * 13.7)))
    if "fogb" in fx:
        f = fog(f, t + 5, fx["fogb"], 250, -30)
    for o in S["ch"]:
        o = dict(o)
        fn = o.pop("fn", None)
        if fn:
            f = fn(f, t, p, e, i)
            continue
        k = o.pop("k")
        if callable(k):
            k = k(t, p)
        x, y, h = Lp(o.pop("x"), e), Lp(o.pop("y"), e), Lp(o.pop("h"), e)
        al = Lp(o.pop("al", 1.), e)
        f = paste(f, k, x, y, h, al=al, **o)
    if S["post"]:
        f = S["post"](f, t, p, i)
    if "fog" in fx:
        f = fog(f, t, fx["fog"], fx.get("fy", 400), 45, fx.get("fcol", (150, 140, 130)))
    if "dim" in fx:
        f = f * lerp(*fx["dim"], p)
    return f


exec(open("shots.py", encoding="utf-8").read())
SH.sort(key=lambda q: q["t"])
for j, s in enumerate(SH):
    s["end"] = SH[j + 1]["t"] if j + 1 < len(SH) else D["dur"]
TS = [s["t"] for s in SH]


def render(j, t, i):
    global cur_spk
    j = max(0, min(j, len(SH) - 1))
    S = SH[j]
    L_ = S["end"] - S["t"]
    n = max(1, int(np.ceil(L_ / 5.0))) if S["split"] else 1
    k = min(n - 1, int((t - S["t"]) / max(L_, .1) * n))
    q = (t - S["t"]) / max(L_, .1) * n - k
    if k == 0:
        V[:] = [1., W / 2, H / 2, W / 2, H / 2]
    else:                        # lamba shot: angle badlo (punch-in), har 5 sec
        Z = (1.28, 1.12, 1.4)[(k - 1) % 3] * (1 + .04 * q)
        ox = (0, 90, -70)[(k - 1) % 3]
        V[:] = [Z, W / 2, H * .46, W / 2 + ox, H * .46]
    return draw(S, t, i)


def scene(i):
    global cur_spk
    t = i / FPS
    cur_spk = next((q["s"] for q in D["lines"] if q["t0"] <= t <= q["t1"]), None)
    f = None
    for t0, kd, *o in TR:
        u = X.DUR[kd]
        if t0 <= t < t0 + u:
            j = bisect.bisect_right(TS, t0 + u / 2) - 1
            p = (t - t0) / u
            A = render(j - 1, t, i) if p < .51 else np.zeros((H, W, 3), np.float32)
            B = render(j, t, i) if p > .49 else np.zeros((H, W, 3), np.float32)
            f = X.lights_out(A, B, p, *o) if kd == "lights_out" else X.ink(A, B, p) if kd == "ink" else X.match(A, B, p, *o)
            break
    if f is None:
        j = bisect.bisect_right(TS, t) - 1
        f = render(j, t, i)
        c = TS[j]                # narm jor: pichhle shot se 0.35 sec ghulna (jhatke par nahi)
        if j > 0 and t - c < .35 and not any(abs(c - v[0]) < .25 for v in SCARE) and not any(a - .1 <= c <= b + .1 for a, b in BLK) and not SH[j].get("hard"):
            f = lerp(render(j - 1, t, i), f, ss(0, .35, t - c))
    for q in DREAD + [v[0] for v in SCARE]:
        if 0 < q - t < 1.6:
            f = X.dread(f, q - t)
    for q, v in SCARE:
        if 0 <= t - q < .9:
            f = X.scare(f, t - q, v, int(q))
    for a, b in BLK:
        if a <= t < b:
            f = f * 0
    if t < .3:
        f = f * t / .3
    if t > D["dur"] - 1.2:
        f = f * max(0, (D["dur"] - t) / 1.2)
    f = 255 * (np.clip(f * VG, 0, 255) / 255) ** .86
    return f + GR[100:100 + H, 100:100 + W]          # grain static (file choti, quality wahi)


COL = dict(R=(245, 240, 228), S=(150, 220, 255), B=(140, 200, 255), K=(170, 230, 190), G=(170, 160, 240))
CAPT = [c[0] for c in D["cap"]]
_cp = {}


def capimg(j):
    if j not in _cp:
        _cp.clear()
        a, b, s, tx = D["cap"][j]
        im = Image.new("RGB", (W, BAR))
        ImageDraw.Draw(im).text((W / 2, 58), tx, font=ImageFont.truetype(FONT, 52), fill=COL.get(s, COL["R"]), anchor="mm")
        _cp[j] = np.array(im)[..., ::-1]
    return _cp[j]


def full(i):
    o = np.zeros((1080, W, 3), np.uint8)
    o[BAR:BAR + H] = scene(i).clip(0, 255).astype(np.uint8)
    t = i / FPS
    j = bisect.bisect_right(CAPT, t) - 1
    if j >= 0 and t < D["cap"][j][1]:
        o[BAR + H:] = (capimg(j) * min(1, (t - CAPT[j]) / .1 + .2)).clip(0, 255).astype(np.uint8)
    return o


if __name__ == "__main__":
    if sys.argv[1] == "list":
        for s in SH:
            print(round(s["t"], 2), round(s["end"] - s["t"], 2), s["bg"])
    elif sys.argv[1] == "test":
        T = []
        for x in sys.argv[3:]:
            m = cv2.resize(full(int(float(x) * FPS)), (480, 270), interpolation=cv2.INTER_AREA)
            cv2.putText(m, x, (4, 14), 0, .42, (0, 255, 255), 1, cv2.LINE_AA)
            T.append(m)
        T += [T[0] * 0] * (-len(T) % 4)
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[a:a + 4]) for a in range(0, len(T), 4)]), [1, 90])
    elif sys.argv[1] == "big":
        for x in sys.argv[3:]:
            cv2.imwrite(sys.argv[2].replace("#", x), full(int(float(x) * FPS)), [1, 90])
    else:
        k, n = int(sys.argv[1]), int(sys.argv[2])
        a, b = N * k // n, N * (k + 1) // n
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-c:v", "libx264", "-threads", "1", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", f"seg{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b):
            p.stdin.write(full(i).tobytes())
        p.stdin.close()
        sys.exit(p.wait())
