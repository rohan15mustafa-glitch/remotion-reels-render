"""Andheri Nadi ka Sawaar. SH = shot list (data.json ke waqt par). python anim.py test u.jpg <sec>.. | python anim.py <k> <n>"""
import bisect, json, os, re, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get("CAPFONT", "C:/Windows/Fonts/segoeuib.ttf")
IMPACT = os.path.join(HERE, "..", "..", "fonts", "impact.ttf")
FPS, W, H, BAR = 24, 1920, 816, 132
D = json.load(open("data.json", encoding="utf-8"))
N = int(D["dur"] * FPS)
LIP, CUE, HOOF = D["lip"], D["cue"], D["hoof"]
LN = {q["id"]: q for q in D["lines"]}
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
lerp = lambda a, b, t: a + (b - a) * t


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


a_ = lambda i, d=0: LN[i]["t0"] + d
e_ = lambda i, d=0: LN[i]["t1"] + d


def w_(i, frag, nth=0, d=0):
    ro = re.findall(r"[\w']+", LN[i]["ro"].lower())
    h = [j for j, q in enumerate(ro) if q.startswith(frag)]
    w = LN[i]["w"]
    return w[min(len(w) - 1, round(h[min(nth, len(h) - 1)] * (len(w) - 1) / max(1, len(ro) - 1)))] + d


# ------------------------------------------------ tasveerein
_C, _B = {}, {}
RIG = dict(
    garun=dict(ey=((371, 341), (550, 341)), hw=52, top=300, bot=380, lid=(196, 208, 246), m=(402, 479, 460, 484, 517, 479), jaw=125, chin=573, neck=640, d=44),
    gcoat=dict(ey=((340, 231), (465, 231)), hw=34, top=205, bot=254, lid=(196, 172, 178), m=(372, 342, 402, 335, 436, 342), jaw=85, chin=400, neck=450, d=32),
    rider=dict(ey=((459, 318), (596, 318)), hw=36, top=300, bot=335, lid=(128, 158, 210), m=(470, 460, 528, 465, 590, 458), jaw=125, chin=582, neck=640, d=40),
    dead=dict(m=(560, 588, 625, 582, 690, 588), jaw=150, chin=690, neck=780, d=44),
    reveal=dict(m=(536, 445, 592, 449, 646, 442), jaw=125, chin=565, neck=620, d=38),
    thor=dict(ey=((450, 191), (559, 191)), hw=26, top=180, bot=203, lid=(70, 92, 140), m=(460, 319, 504, 309, 547, 319), jaw=120, chin=470, neck=500, d=30),
    sigga=dict(ey=((391, 296), (555, 296)), hw=36, top=276, bot=317, lid=(72, 104, 158), m=(409, 475, 480, 465, 542, 475), jaw=110, chin=559, neck=610, d=36))
SPK = dict(garun="G", gcoat="G", rider="S", dead="S", reveal="R", thor="T", sigga="B")
MOUTH = dict(fdouble=((.49, .2), (.95, .43)), faxi=((.95, .36),), fride=((.535, .115), (.97, .45)), gpoint=((.45, .45),), rgive=((.5, .13),), sreach=((.75, .16),), farmer=((.35, .19),))
EYE = dict(garun=.25, gcoat=.167, rider=.231, dead=.319, reveal=.209, thor=.138, sigga=.217, thfear=.135, thcoin=.135, farmer=.134)
EYMIN = dict(reveal=330, dead=330, rider=320)
WALK = dict(fdouble=(52, .58), fride=(24, .6), faxi=(0, .6))


def raw(k):
    c = np.load(f"c_{k}.npy")
    if k == "hcoin_h":
        return c
    return c


def lidimg(c, r, o):
    for x, y in r["ey"]:
        hw, t, b = r["hw"], r["top"] - 5, r["bot"] + 3
        u = np.linspace(-1, 1, 26)
        top = np.c_[x + u * hw, y + (t - y) * np.sqrt(1 - u * u)]
        yl = lerp(t, b, o)
        low = np.c_[x + u * hw, y + (yl - y) * np.sqrt(1 - u * u)]
        cv2.fillPoly(c, [np.int32(np.vstack([top, low[::-1]]) * 16)], (*r["lid"], 255), cv2.LINE_AA, 4)
        cv2.polylines(c, [np.int32(low * 16)], False, (12, 12, 18, 255), 7, cv2.LINE_AA, 4)
    return c


def img(k, lvl=0, lid=0):
    key = (k, lvl, lid)
    if key not in _C:
        if len(_C) > 60:
            _C.clear()
        if lvl:
            c = cv2.resize(img(k, lvl - 1, lid), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
        else:
            if k in ("hcoin_h", "hcoin_c"):
                c = np.load("c_hcoin.npy").copy()
                m = np.zeros(c.shape[:2], np.uint8)
                cv2.fillPoly(m, [np.array([(1030, 725), (1200, 700), (1450, 830), (1450, 1040), (1030, 1040)])], 255)
                c[..., 3] = np.where((m > 0) == (k == "hcoin_c"), c[..., 3], 0)
            elif k.startswith("sil_"):
                a = np.load(f"c_{k[4:]}.npy")[..., 3]
                c = np.dstack([np.full_like(a, 9), np.full_like(a, 6), np.full_like(a, 5), a])
            else:
                c = np.load(f"c_{k}.npy").copy()
            if lid:
                c = lidimg(c, RIG[k], .55 if lid == 1 else 1)
            f = c.astype(np.float32)
            f[..., :3] *= f[..., 3:] / 255
            c = f.clip(0, 255).astype(np.uint8)
            c = cv2.copyMakeBorder(c, 0, 0, 2, 2, cv2.BORDER_CONSTANT) if 0 else c
        _C[key] = c
    return _C[key]


def bgi(k, blur=0):
    if (k, blur) not in _B:
        if len(_B) > 14:
            _B.clear()
        b = np.load(f"c_{k}.npy")
        _B[(k, blur)] = cv2.GaussianBlur(b, (0, 0), blur) if blur else b
    return _B[(k, blur)]


# ------------------------------------------------ nazariya (Z = punch-in)
V = [1., W / 2, H / 2, W / 2, H / 2]      # Z, focus x,y -> screen x,y
vt = lambda x, y: ((x - V[1]) * V[0] + V[3], (y - V[2]) * V[0] + V[4])
CAM = [1344., 756., 2688.]


def w2s(x, y):
    s = W / CAM[2]
    return W / 2 + (x - CAM[0]) * s, H / 2 + (y - CAM[1]) * s


def cam(b, c, rot=0):
    CAM[:] = c
    s = W / c[2] * V[0]
    tx, ty = vt(W / 2 - c[0] * W / c[2], H / 2 - c[1] * W / c[2])
    return cv2.warpAffine(b, np.float32([[s, 0, tx], [0, s, ty]]), (W, H), flags=cv2.INTER_AREA if s < .8 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)


def over(f, m, col):
    m = m[..., None]
    return f * (1 - m) + np.float32(col) * m


def glow(f, x, y, r, col, a):
    x, y = vt(x, y)
    r *= V[0]
    return f + np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r))[..., None] * np.float32(col) * a


def fbm(seed, h=1024, w=2048):
    r = np.random.default_rng(seed)
    o = np.zeros((h, w), np.float32)
    a, t = 1, 0
    for n in (4, 8, 16, 32, 64):
        g = np.pad(r.random((n, 2 * n), np.float32), 2, mode="wrap")
        q = cv2.resize(g, (w + 4 * w // (2 * n), h + 4 * h // n), interpolation=cv2.INTER_CUBIC)
        o += a * q[2 * h // n:2 * h // n + h, w // n:w // n + w]
        t += a
        a *= .58
    o /= t
    return (o - o.min()) / (o.max() - o.min())


NA, NB = fbm(1), fbm(2)


def smoke(t, sp=60):
    a = np.roll(NA, (int(t * sp * .6), int(t * sp * .5)), (0, 1))[:H, :W]
    b = np.roll(NB, (int(t * sp * 1.1), -int(t * sp * .4)), (0, 1))[:H, :W]
    return np.clip(a * b * 4 - .62, 0, 1)


def puff(f, d, x, y, vx=70, vy=-30, size=1., a=.9, dur=1.5, seed=0.):
    if not 0 < d < dur:
        return f
    r = (14 + 95 * (1 - np.exp(-d * 1.9))) * size
    cx, cy = vt(x + vx * (1 - np.exp(-d * 1.6)) * size, y + vy * d * size)
    r *= V[0]
    x0, x1, y0, y1 = int(max(0, cx - 4 * r)), int(min(W, cx + 4 * r)), int(max(0, cy - 3 * r)), int(min(H, cy + 3 * r))
    if x1 - x0 < 4 or y1 - y0 < 4:
        return f
    sl = np.s_[y0:y1, x0:x1]
    m = np.exp(-(((xx[sl] - cx) / (r * 1.35)) ** 2 + ((yy[sl] - cy) / r) ** 2))
    n = .2 + 1.1 * smoke(d * 1.5 + seed, 80)[sl]
    m = np.clip(m * n * a * ss(0, .16, d) * (1 - ss(dur * .3, dur, d)), 0, 1) ** 1.1 * .62
    f[sl] = over(f[sl], m, (250, 228, 205))
    return f


FOG = cv2.resize(cv2.imread("fog.png", -1)[..., 3], (W, 516)).astype(np.float32) / 255


def fog(f, t, a, y=330, sp=45, col=(120, 95, 70)):
    o = np.roll(FOG, -int(t * sp) % W, 1)[:H - y] * a
    f[y:y + len(o)] = over(f[y:y + len(o)], o, col)
    return f


SN = np.random.default_rng(3).uniform(0, 1, (170, 4))


def snow(f, t, a=.8, sp=1., wind=70):
    o = np.zeros((H, W), np.uint8)
    for x, y, z, p in SN:
        z = .4 + z
        X = (x * W + 60 * np.sin(t * .9 + p * 6) - t * wind * z) % W
        Y = (y * H + t * 150 * z * sp) % H
        if wind > 200:
            cv2.line(o, (int(X), int(Y)), (int(X + wind * .035 * z), int(Y - 4)), int(90 + 100 * z), 2, cv2.LINE_AA)
        else:
            cv2.circle(o, (int(X * 8), int(Y * 8)), int(8 * (1 + 2.1 * z)), int(90 + 110 * z), -1, cv2.LINE_AA, 3)
    return over(f, o.astype(np.float32) / 255 * a, (255, 240, 225))


def eyes(f, x, y, gap, s, a):
    for q in (-1, 1):
        f = glow(f, x + q * gap / 2, y, 34 * s, (30, 20, 235), .8 * a)
        f = glow(f, x + q * gap / 2, y, 8 * s, (190, 180, 255), 1.1 * a)
    return f


VG = 1 - .62 * ss(.45, 1.15, np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2) * .8))[..., None]
GR = np.random.default_rng(1).normal(0, 4.2, (H + 200, W + 200, 1)).astype(np.float32)

# ------------------------------------------------ kirdar
cur_t = 0.
cur_spk = None


def lip(t):
    return LIP[min(int(round(t * FPS)), len(LIP) - 1)]


def blinkv(t, off):
    p = (t + off) % 3.1
    return 0 if p > .2 else (1 if p < .05 or p > .15 else 2)


def char(f, k, cx, by, h, t, light=(1, 1, 1), fl=False, tilt=0., rot=0., al=1., mouth=None, br=False, world=False, dark=0, gal=None, free=False, sad=0., hair=1., clip=None, off=0., shadow=True, red=0.):
    """cx,by = neeche ka darmiyan; h = poori cutout ki unchai (screen px, ya world)"""
    if world:
        s_ = W / CAM[2]
        cx, by = w2s(cx, by)
        h = h * s_
        if clip is not None:
            clip = w2s(0, clip)[1]
    c0 = img(k)
    hh, ww = c0.shape[:2]
    s0 = h / hh
    if not world and not free and k in EYE:
        by = max(by, EYMIN.get(k, 285) + h * (1 - EYE[k]))
    if not world and k in ("hcoat", "hknock", "hcoin_h", "hcoin_c"):
        cx = min(cx, ww * s0 / 2 - 4)
    cx0, by0 = cx, by
    if world and shadow and not k.startswith("h"):
        X, Y = vt(cx, by - 4)
        a = ww * s0 * .42 * V[0]
        f *= (1 - .5 * al * np.exp(-(((xx - X) / max(a, 1)) ** 2 + ((yy - Y) / max(a * .16, 1)) ** 2) * 1.4))[..., None]
    s = s0 * V[0]
    X, Y = vt(cx, by)
    lv = 0
    while s * 2 ** lv < .55 and lv < 3:
        lv += 1
    r = RIG.get(k)
    lid = blinkv(t, off) if r and "ey" in r else 0
    c = img(k, lv, lid)
    z = 2 ** lv
    # screen bbox
    R = np.hypot(ww / 2, hh) * s if rot else 0
    x0, x1 = (X - R, X + R) if rot else (X - ww * s / 2 - 40 * s, X + ww * s / 2 + 40 * s)
    y0, y1 = (Y - R, Y + R) if rot else (Y - hh * s - 30 * s, Y + 2)
    x0, x1, y0, y1 = int(max(0, x0)), int(min(W, x1)), int(max(0, y0)), int(min(H, y1))
    if x1 - x0 < 3 or y1 - y0 < 3:
        return f
    sl = np.s_[y0:y1, x0:x1]
    u, v = xx[sl] - X, yy[sl] - Y
    if rot:
        a = np.deg2rad(rot)
        pv = hh * s * .5
        v = v + pv
        u, v = u * np.cos(a) + v * np.sin(a), -u * np.sin(a) + v * np.cos(a)
        v = v - pv
    if fl:
        u = -u
    mx, my = u / s + ww / 2, v / s + hh          # cutout px
    if k in WALK and gal:
        amp, hy = WALK[k]
        ph = t * 2 * np.pi * gal
        q = ss(hy * hh, hh, my)
        fr = ss(.38 * ww, .62 * ww, mx)
        mx = mx + amp * q * (np.sin(ph) * (1 - fr) + np.sin(ph + 2.2) * fr) + amp * .35 * q * np.sin(ph * 1 + mx / 60)
        tl = (1 - ss(.0, .2 * ww, mx)) * ss(.2 * hh, .5 * hh, my)
        my = my + tl * 14 * np.sin(ph * .7 + mx / 40)
    elif r:
        ny = r["neck"]
        wt = 1 - ss(ny - 130, ny + 60, my)
        a = np.deg2rad(tilt + .9 * np.sin(t * 1.15 + off))
        mcx = (r["m"][0] + r["m"][4]) / 2
        dx, dy = mx - mcx, my - ny
        mx = mx + wt * dy * np.sin(a)
        my = my - wt * dx * np.sin(a) + 3.5 * np.sin(t * 1.9 + off) * (1 - ss(ny + 80, hh, my))
        if hair:
            hw = ss(r["jaw"] * 1.25, r["jaw"] * 2.4, np.abs(dx)) * ss(r["chin"] - 260, r["chin"] + 20, my) * (1 - ss(ny, ny + 330, my))
            mx = mx + hw * 6 * hair * np.sin(my / 70 + t * 2.4)
    else:
        mx = mx + (1 - my / hh) * hh * .009 * np.sin(t * 1.2 + off)
        if k in ("gback", "dreach", "dfull", "raavi", "rgive"):
            mx = mx + 5 * ss(.45 * hh, .9 * hh, my) * (1 - ss(.9 * hh, hh, my)) * np.sin(t * 2.2 + my / 90)
        if k == "gcoat":
            pass
    if sad and r and "ey" in r:
        q = r["d"] / 44
        my = my - sad * 17 * q * (np.exp(-((mx - r["m"][0]) ** 2 + (my - r["m"][1]) ** 2) / (30 * q) ** 2) + np.exp(-((mx - r["m"][4]) ** 2 + (my - r["m"][5]) ** 2) / (30 * q) ** 2))
        for j, (ex, ey_) in enumerate(r["ey"]):
            bx = ex + (46 if j == 0 else -46) * q
            my = my + max(sad, 0) * 15 * q * np.exp(-((mx - bx) / (34 * q)) ** 2 - ((my - (ey_ - 78 * q)) / (26 * q)) ** 2)
    gap = None
    if r:
        if mouth is None:
            mouth = lip(t) if cur_spk == SPK[k] else 0
        if mouth > .03:
            xa, ya, xm, ym, xb, yb = r["m"]
            d = mouth * r["d"]
            hw, ccx = (xb - xa) / 2 * .84, (xa + xb) / 2
            uu = (mx - ccx) / hw
            pr = np.sqrt(np.clip(1 - uu * uu, 0, 1))
            jp = np.clip(1 - ((mx - ccx) / r["jaw"]) ** 2, 0, 1)
            ll = np.where(mx < xm, lerp(ya, ym, 1 - np.clip((xm - mx) / (xm - xa), 0, 1) ** 2), lerp(yb, ym, 1 - np.clip((mx - xm) / (xb - xm), 0, 1) ** 2))
            q = ss(0, 60, my - ll)
            shf = d * (pr * (1 - q) + jp * q) * (1 - ss(r["chin"] - 20, r["chin"] + 110, my))
            gap = (my > ll) & (my < ll + d * pr)
            rel = np.clip((my - ll) / np.maximum(d * pr, 1), 0, 1)
            my = np.where(my >= ll + d * pr, my - shf, my)
    o = cv2.remap(c, ((mx + .5) / z - .5).astype(np.float32), ((my + .5) / z - .5).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    if gap is not None and gap.any():
        g = cv2.GaussianBlur(gap.astype(np.float32), (0, 0), max(.5, 1.1 * s))[..., None]
        col = np.zeros_like(o)
        col[...] = (28, 18, 54, 255) if k not in ("dead", "reveal") else (16, 9, 20, 255)
        if k not in ("dead", "reveal"):
            col[(np.abs(uu) < .78) & (rel < .28)] = (214, 228, 236, 255)
            col[(((mx - ccx) / (hw * .6)) ** 2 + ((rel - 1.05) / .42) ** 2) < 1] = (74, 68, 150, 255)
        o = col * g + o * (1 - g)
    if clip is not None:
        yc = vt(0, clip)[1]
        o *= (1 - ss(yc - 6, yc + 2, yy[sl]))[..., None]
    f[sl] = o[..., :3] * np.float32(light) * al + f[sl] * (1 - o[..., 3:] / 255 * al)
    if red and k in ("dead", "reveal"):
        ey = ((537, 398), (712, 398)) if k == "dead" else ((515, 293), (658, 293))
        for ex, ey_ in ey:
            q = -1 if fl else 1
            X_, Y_ = cx0 + q * (ex - ww / 2) * s0, by0 + (ey_ - hh) * s0
            f = glow(f, X_, Y_, 46 * s0, (35, 25, 235), .75 * red)
            f = glow(f, X_, Y_, 11 * s0, (185, 175, 255), 1.1 * red)
    if br:
        pts = [((r["m"][0] + r["m"][4]) / 2 / ww, r["m"][1] / hh)] if r else MOUTH.get(k, ())
        for j, (px, py) in enumerate(pts):
            if br == 2 and j == 1:
                continue
            per = 2.3 if j == 0 else 1.7
            q = (t + off + j * .8) % per
            q_ = -1 if fl else 1
            if r:
                f = puff(f, q, cx0 + ((px - .5) * ww + 26) * s0, by0 + ((py - 1) * hh + 34) * s0, 190, 34, .62 * s0 + .12, .62, 1.3, j * 3.)
            else:
                f = puff(f, q, cx0 + q_ * (px - .5) * ww * s0 + 14 * q_, by0 + (py - 1) * hh * s0, (-110 if k == 'fdouble' and j == 0 else 95) * q_, -22, max(.3, 1.5 * s0), .9, 1.35, j * 3.)
    return f


# ------------------------------------------------ shots
SH = []
COLD, NIGHT, WARM, DIM, DUSK = (.98, .8, .68), (.8, .62, .5), (.74, .88, 1.0), (.5, .46, .48), (.88, .8, .8)


def C(k, x, y, h, **o):
    return dict(k=k, x=x, y=y, h=h, world=True, **o)


def B_(k, x, y, h, **o):
    return dict(k=k, x=x, y=y, h=h, world=False, **o)


def shot(t0, bg, c0, c1=None, ch=(), g=(1, 1, 1), blur=0, fx=(), foc=None, split=True, ease=True, post=None, pre=None):
    SH.append(dict(t=t0, bg=bg, c0=c0, c1=c1 or c0, ch=list(ch), g=g, blur=blur, fx=dict(fx) if not isinstance(fx, dict) else fx, foc=foc, split=split, ease=ease, post=post, pre=pre))


Lp = lambda v, p: lerp(v[0], v[1], p) if isinstance(v, tuple) else v


def hits(t, ts, a=16, k=9):
    return sum(a * np.exp(-(t - q) * k) * np.sin((t - q) * 70) for q in ts if 0 <= t - q < .8)


# fx: snow, wind, fog, lamp=(x,y,r,a) world, dim
def draw(S, t, i):
    p = np.clip((t - S["t"]) / max(.1, S["end"] - S["t"]), 0, 1)
    e = ss(0, 1, p) if S["ease"] else p
    c = [lerp(a, b, e) for a, b in zip(S["c0"], S["c1"])]
    fx = S["fx"]
    if "shake" in fx:
        j = hits(t, fx["shake"], fx.get("amp", 18))
        c[0] += j * .6
        c[1] += j
    if "rumble" in fx:
        r = np.random.default_rng(i)
        c[0] += r.normal() * fx["rumble"]
        c[1] += r.normal() * fx["rumble"]
    if S["bg"] is None:
        f = np.zeros((H, W, 3), np.float32)
        CAM[:] = [W / 2, H / 2, W]
    else:
        b = bgi(S["bg"], S["blur"])
        if S["pre"]:
            b = S["pre"](b, t, p)
        f = cam(b, c) * np.float32(S["g"])
    if "lamp" in fx:
        for x, y, r, a in fx["lamp"]:
            X, Y = w2s(x, y)
            q = W / CAM[2]
            f = glow(f, X, Y, r * q, (35, 120, 250), a * (1 + .1 * np.sin(t * 21) + .08 * np.sin(t * 13.7 + 1)))
    if "fogb" in fx:
        f = fog(f, t + 5, fx["fogb"], 250, -30)
    for o in S["ch"]:
        o = dict(o)
        k, x, y, h = o.pop("k"), Lp(o.pop("x"), e), Lp(o.pop("y"), e), Lp(o.pop("h"), e)
        for q in ("tilt", "al", "rot", "mouth", "red"):
            if isinstance(o.get(q), tuple):
                o[q] = lerp(*o[q], e)
        if o.pop("bob", 0):
            G = o.get("gal") or 1
            y += (5 if G < 1.4 else 13) * np.sin(t * 2 * np.pi * G * (2 if G < 1.4 else 1)) * h / 700
            o["rot"] = o.get("rot", 0) + (.5 if G < 1.4 else 1.9) * np.sin(t * 2 * np.pi * G + 1)
        f = char(f, k, x, y, h, t, **o)
    if S["post"]:
        f = S["post"](f, t, p, i)
    if "fog" in fx:
        f = fog(f, t, fx["fog"], 400, 45, fx.get("fcol", (120, 95, 70)))
    if "snow" in fx:
        f = snow(f, t, fx["snow"], 1, fx.get("wind", 70))
    if "dim" in fx:
        f = f * lerp(*fx["dim"], p)
    return f


# ---- khaas asar
def lantern(k, h):
    def g(f, t, p, i, S=None):
        return f
    return g


def raavi_glow(x, y, h):
    X, Y = x + (.22 + .2) * 797 / 1324 * h, y - (1 - .64) * h
    return lambda f, t, p, i: glow(glow(f, X, Y, h * .30, (30, 110, 240), .25 * (1 + .1 * np.sin(t * 17) + .07 * np.sin(t * 11))), X, Y, h * .04, (120, 210, 255), .45)


def black_eyes(f, t, p, i):
    return f


def knocks(f, t, p, i):
    """dastak deta haath, screen par"""
    ts = [CUE["dastak"] + d for d in (0, .62, 1.3)]
    d = min([t - q for q in ts if t >= q], default=9)
    nx = min([q - t for q in ts if q > t], default=9)
    q = 1 - float(ss(0, .13, nx)) if nx < .13 else (1 - float(ss(.02, .26, d)) if d < .26 else 0.)
    return char(f, "hknock", 400 + 130 * q, 760 + 30 * (1 - q), 700, t, light=(1.02, .9, .84))


def coins(f, t, p, i):
    q = CUE["coin"]
    f = char(f, "hcoin_h", 700, 690, 760, t, light=WARM)
    d = t - q + .25
    y = 0 if d < 0 else min(900, 900 * d * d)
    return char(f, "hcoin_c", 700, 690 + y, 760, t, light=WARM)


def cup(f, t, p, i):
    d = t - CUE["cup"] + .42
    if d > 0:
        x, y = 1080 + 130 * d, 330 + min(1000 * d * d, 900)
        a = np.deg2rad(260 * d)
        P = np.float32([(-46, -52), (46, -52), (36, 52), (-36, 52)]) @ np.float32([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        P = np.float32([vt(*(q + (x, y))) for q in P])
        cv2.fillPoly(f, [np.int32(P * 16)], (70, 122, 176), cv2.LINE_AA, 4)
        cv2.polylines(f, [np.int32(P * 16)], True, (10, 10, 14), 7, cv2.LINE_AA, 4)
        m_, e_ax = (P[0] + P[1]) / 2, np.hypot(*(P[1] - P[0])) / 2
        an = np.degrees(np.arctan2(*(P[1] - P[0])[::-1]))
        cv2.ellipse(f, (int(m_[0]), int(m_[1])), (int(e_ax), int(e_ax * .34)), an, 0, 360, (30, 48, 70), -1, cv2.LINE_AA)
        cv2.ellipse(f, (int(m_[0]), int(m_[1])), (int(e_ax), int(e_ax * .34)), an, 0, 360, (10, 10, 14), 6, cv2.LINE_AA)
        for j in range(9):
            r = np.random.default_rng(j)
            X, Y = vt(x + r.uniform(-50, 120) * d * 2, y - 60 + r.uniform(-90, 60) * d)
            cv2.circle(f, (int(X), int(Y)), int(r.uniform(3, 8) * V[0]), (150, 170, 190), -1, cv2.LINE_AA)
    return f


def bubbles(f, t, p, i):
    for j in range(46):
        r = np.random.default_rng(j)
        x = r.uniform(300, 1600) + 18 * np.sin(t * 2 + j)
        y = (r.uniform(0, 900) - t * r.uniform(50, 150)) % 900 - 40
        X, Y = vt(x, y)
        cv2.circle(f, (int(X), int(Y)), int(r.uniform(2, 9) * V[0]), (190, 180, 150), 1 if j % 3 else 2, cv2.LINE_AA)
    return f + (smoke(t, 30)[..., None] * np.float32((46, 40, 20)))


def planks(t0):
    def g(f, t, p, i):
        d = t - t0
        if d > 0:
            for j in range(15):
                r = np.random.default_rng(j + 5)
                x, y = 960 + r.uniform(-230, 230) + r.uniform(-240, 240) * d, 420 + r.uniform(-260, -40) * d + 620 * d * d
                a = r.uniform(0, 6) + d * r.uniform(-7, 7)
                L_, w = r.uniform(40, 120), r.uniform(8, 15)
                q = np.float32([(-L_, -w), (L_, -w), (L_, w), (-L_, w)]) @ np.float32([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) * .95
                q = np.int32(np.float32([vt(*(v + (x, y))) for v in q]) * 16)
                cv2.fillPoly(f, [q], (62, 82, 96), cv2.LINE_AA, 4)
                cv2.polylines(f, [q], True, (12, 12, 16), 4, cv2.LINE_AA, 4)
        return f
    return g


def flash(t0, col=(255, 255, 255), a=170, k=9):
    return lambda f, t, p, i: f + np.float32(col) / 255 * a * np.exp(-(t - t0) * k) if t >= t0 else f


def chain(*g):
    def h(f, t, p, i):
        for q in g:
            f = q(f, t, p, i)
        return f
    return h


def doorpre(b, t, p):
    """darwaza khulna: baayen qabze par"""
    o = ss(CUE["darwaza"] + .35, CUE["darwaza"] + 2.2, t)
    if o <= 0:
        return b
    x0, x1, y0, y1 = 1075, 1613, 388, 1226
    b = b.copy()
    n = cv2.resize(bgi("farm")[250:1300, 1500:2174], (x1 - x0, y1 - y0)).astype(np.float32) * .62
    n[:, :] += np.float32((26, 14, 8))
    c = cv2.resize(img("sil_dfull", 1), (int(593 * .52), int(1421 * .52)), interpolation=cv2.INTER_AREA).astype(np.float32)
    X, Y = 150, y1 - y0 - c.shape[0] - 18
    n[Y:Y + c.shape[0], X:X + c.shape[1]] = c[..., :3] + n[Y:Y + c.shape[0], X:X + c.shape[1]] * (1 - c[..., 3:] / 255)
    leaf = b[y0:y1, x0:x1].copy()
    w = x1 - x0
    a = o * 1.32
    xr = w * np.cos(a)
    sk = 90 * np.sin(a)
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, y1 - y0), (0, y1 - y0)]), np.float32([(0, 0), (xr, -sk), (xr, y1 - y0 + sk), (0, y1 - y0)]))
    lf = cv2.warpPerspective(leaf, M, (w, y1 - y0)).astype(np.float32) * (1 - .55 * o)
    m = cv2.warpPerspective(np.full(leaf.shape[:2], 255, np.uint8), M, (w, y1 - y0)).astype(np.float32)[..., None] / 255
    b[y0:y1, x0:x1] = (lf * m + n * (1 - m)).clip(0, 255).astype(np.uint8)
    return b


HOLE = np.array([(840, 786), (1010, 735), (1210, 692), (1560, 890), (1915, 1075), (1690, 1215), (1445, 1330), (1210, 1230), (1042, 1060)])


def soil(b, t, p):
    q = ss(a_("9.13") - .4, e_("9.13") - .8, t)
    b = b.copy()
    m = np.zeros(b.shape[:2], np.uint8)
    cv2.fillPoly(m, [HOLE], 255)
    yv = np.arange(b.shape[0], dtype=np.float32)[:, None]
    lv = lerp(1380, 660, q)
    n = cv2.resize(NA[:378, :672], (2688, 1512))
    z = cv2.resize(NB[100:604, 200:1096], (2688, 1512), interpolation=cv2.INTER_CUBIC) * .6 + cv2.resize(np.random.default_rng(2).random((126, 224), np.float32), (2688, 1512), interpolation=cv2.INTER_CUBIC) * .4
    tex = np.float32((19, 27, 37)) + (z > .42)[..., None] * np.float32((4, 6, 8)) + (z > .58)[..., None] * np.float32((6, 8, 10))
    tex = cv2.GaussianBlur(tex.astype(np.float32), (0, 0), 1.2)
    mm = cv2.GaussianBlur(m, (0, 0), 5).astype(np.float32) / 255 * ss(lv - 25, lv + 25, yv + (n - .5) * 200)
    b = (b * (1 - mm[..., None]) + tex * mm[..., None]).clip(0, 255).astype(np.uint8)
    if q > .9:
        cv2.polylines(b, [HOLE], True, (14, 16, 20), 7, cv2.LINE_AA)
    return b


def filled(b, t, p):
    if ("grave", "f") not in _B:
        _B[("grave", "f")] = soil(b, 1e6, 1)
    return _B[("grave", "f")]


def bedcoins(f, t, p, i):
    q = (t % 2.4) / 2.4
    X, Y = w2s(1375, 852)
    return glow(f, X, Y, 60 * W / CAM[2], (200, 200, 190), .25 * np.sin(np.pi * q))


def moonopen(f, t, p, i):
    q = ss(CUE["chaand"] - 1.2, CUE["chaand"] + 1., t)
    n = smoke(t * .4, 50)
    m = np.clip((1 - ss(.0, 1., q * 1.6 - .3 + (xx - W * .2) / W * .5)) * (.75 + .5 * n), 0, .93)
    f = over(f, m, (26, 16, 12))
    X, Y = w2s(1599, 336)
    return glow(f, X, Y, 330 * W / CAM[2], (230, 205, 160), .34 * q)


def nishanglow(x, y, r, a=.5):
    return lambda f, t, p, i: glow(f, *w2s(x, y), r, (255, 250, 240), a * (.6 + .4 * np.sin(t * 2.6)))


def headmark(f, t, p, i, S=1):
    return f


def boulderfall(t0):
    def g(f, t, p, i):
        return f
    return g


def txt(s, y, size, col, fo=None):
    im = Image.new("RGB", (W, H))
    ImageDraw.Draw(im).text((W / 2, y), s, font=fo or ImageFont.truetype(FONT, size), fill=col, anchor="mm")
    return np.array(im)[..., ::-1].astype(np.float32)


_T = {}


def endcard(f, t, p, i):
    if not _T:
        _T["a"] = txt("TUMHARA POORA NAAM KYA HAI?", 330, 0, (214, 30, 26), ImageFont.truetype(IMPACT, 118))
        _T["b"] = txt("Safed nishan kitne mile? Comment mein batao.", 480, 46, (235, 228, 212))
    q = CUE["end"]
    f = f + _T["a"] * ss(q + .35, q + .6, t) + _T["b"] * ss(q + 2.2, q + 2.6, t)
    return f * (1 - ss(D["dur"] - .6, D["dur"] - .05, t))


def red_in(a, b):
    return lambda f, t, p, i: f


SNW = dict(snow=.75, fog=.35)
HW = (1344, 700, 2500)
# ===== 1
shot(0, "door_out", (1378, 800, 2300), (1378, 820, 1750), fx=dict(snow=.8, fog=.4, shake=[.27], lamp=[(538, 558, 260, .35)]), split=False)
shot(a_("1.2", -.15), "path", (1344, 820, 2300), (1344, 800, 1900), [B_("raavi", 960, 905, (700, 790))], g=(.7, .66, .62), fx=SNW, post=raavi_glow(960, 905, 745), foc=(960, 330))
shot(a_("1.3", -.1), "farm", (1200, 800, 2500), (1440, 840, 1500), g=(.85, .85, .85), fx=dict(snow=.8, fog=.4, lamp=[(1458, 853, 120, .5)]), split=False)
shot(w_("1.3", "aur", 0, -.1), "grave", (1344, 800, 2300), (1411, 960, 1400), g=(.8, .74, .7), fx=dict(snow=.7, fog=.5), split=False)
shot(a_("1.4", -.2), "path", (1500, 800, 1900), (1400, 800, 1700), [B_("raavi", 820, 1180, (1080, 1140))], g=(.62, .58, .55), blur=5, fx=SNW, post=raavi_glow(820, 1180, 1110), foc=(820, 400), split=False)
shot(w_("1.4", "is", 0, -.1), "door_out", (1260, 850, 1500), (1140, 872, 620), fx=dict(snow=.8, fog=.3, lamp=[(538, 558, 260, .35)]), post=nishanglow(1136, 874, 60, .22), split=False)
shot(a_("1.5", -.1), "path", (1200, 820, 1800), (1300, 820, 1500), [B_("raavi", 1050, 1380, (1300, 1420))], g=(.55, .5, .48), blur=6, fx=SNW, post=raavi_glow(1050, 1380, 1360), foc=(1050, 350))
# ===== 2
shot(a_("2.1", -.9), "farm", (700, 700, 2300), (1300, 780, 1900), g=(1.05, 1.05, 1.05), fx=dict(snow=.7, fog=.35, lamp=[(1458, 853, 130, .4)]), foc=(1000, 420))
shot(w_("2.1", "aur", 0, -.1), "church", (900, 720, 2200), (1300, 700, 1700), fx=SNW)
shot(a_("2.2", -.15), "room", (1200, 800, 2400), (1450, 820, 1900), [C("gmit", (1000, 1030), 1480, 860, light=WARM)], fx=dict(lamp=[(1539, 739, 330, .4)]), split=False)
shot(w_("2.2", "naukrani", 0, -.1), "room", (1539, 700, 1700), (1539, 700, 1500), [B_("garun", (930, 960), 960, (960, 1010), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), foc=(960, 330))
shot(w_("2.2", "main", 0, -.1), "room", (1500, 700, 1500), None, [B_("garun", 960, (1130, 1150), (1300, 1360), light=WARM, tilt=(-2, 3))], blur=8, fx=dict(lamp=[(1700, 600, 330, .5)]), split=False)
shot(a_("2.3", -.15), "church", (1344, 740, 2500), (1310, 700, 1800), [C("fride", (700, 900), 1420, 640, gal=.93, bob=1, light=COLD, br=1)], fx=SNW, split=False)
shot(w_("2.3", "logon", 0, -.1), "church", (1310, 600, 1200), (1330, 560, 900), [B_("rider", (620, 660), 1000, (960, 1000), light=COLD, br=1)], blur=4, fx=SNW, foc=(660, 350))
shot(w_("2.3", "aur", 0, -.1), "bridge", (900, 800, 2300), (1500, 800, 2000), [C("fride", (560, 1560), (930, 985), 560, gal=.93, bob=1, light=DUSK, br=1)], fx=dict(snow=.5, fog=.3), ease=False, foc=(1000, 380))
shot(a_("2.4", -.15), "farm", (1250, 850, 2000), (1300, 860, 1700), [C("rgive", 1120, 1440, 720, light=COLD, br=1), C("gmit", 1560, 1440, 660, fl=True, light=COLD, br=1, off=1.1)], fx=dict(snow=.7, fog=.3, lamp=[(1458, 853, 130, .4)]), foc=(960, 330), split=False)
shot(w_("2.4", "christmas", 0, -.1), "farm", (1250, 850, 1500), (1300, 860, 1300), [B_("rider", 700, 1010, 1010, light=COLD, br=1), B_("garun", 1330, 1080, 930, light=COLD, br=1, off=1.2, tilt=-2)], blur=5, fx=SNW, split=False)
shot(w_("2.4", "us", 0, -.1), "farm", (1200, 900, 900), (1260, 900, 800), [B_("rgive", (560, 640), 1330, 1750, light=COLD), B_("gmit", (1420, 1380), 1370, 1640, fl=True, light=COLD, off=1)], blur=6, fx=SNW, split=False)
shot(a_("2.5", -.2), "farm", (1250, 850, 1300), (1300, 850, 1100), [B_("rider", 960, (1080, 1110), (1180, 1260), light=COLD, br=1)], blur=6, fx=SNW, foc=(960, 420))
shot(a_("2.6", -.15), "farm", (1600, 850, 1200), None, [B_("garun", 960, 1100, (1230, 1270), light=COLD, br=1, tilt=2)], blur=6, fx=SNW, split=False)
shot(a_("2.7", -.15), "farm", (1250, 850, 1000), (1250, 850, 900), [B_("rider", 960, (1230, 1330), (1420, 1620), light=COLD, br=1)], blur=7, fx=SNW, split=False)
shot(a_("2.8", -.1), "farm", (1600, 850, 1600), (1560, 850, 1400), [B_("garun", 1160, 1040, 1080, light=COLD, br=1, tilt=(3, -3)), B_("rgive", 560, 900, 1000, light=COLD)], blur=5, fx=SNW, foc=(1100, 380))
shot(a_("2.9", -.1), "path", (1344, 760, 2300), (1344, 700, 1700), g=(.72, .68, .66), fx=dict(snow=1., fog=.5, wind=260, dim=(1, .55)), foc=(960, 380), split=False)
# ===== 3
shot(a_("3.1", -.6), "farm", (1250, 840, 2400), (1000, 850, 2000), [C("fride", (1300, 480), 1380, 480, fl=True, gal=.93, bob=1, light=DUSK, br=1)], fx=dict(snow=.6, fog=.3, lamp=[(1458, 853, 130, .4)]), ease=False, split=False)
shot(w_("3.1", "to", 0, -.1), "room", (1646, 640, 1100), (1646, 620, 900), [B_("thor", (760, 780), 1000, (980, 1020), light=(.6, .7, .86))], blur=4, fx=dict(lamp=[(1539, 739, 260, .3)]), foc=(770, 330))
shot(w_("3.1", "aur", 0, -.1), "room", (1646, 600, 800), None, [B_("thor", 960, (1430, 1480), (1600, 1680), light=(.5, .58, .72))], g=(.7, .7, .7), blur=8, split=False)
shot(a_("3.2", -.1), "bridge", (1344, 860, 2300), (1378, 960, 1200), fx=dict(snow=.5, fog=.45), foc=(960, 430))
shot(a_("3.3", -.1), "bridge", (700, 1150, 1500), (1700, 1150, 1500), g=(.75, .72, .7), fx=dict(snow=.6, fog=.6), ease=False, foc=(960, 450))
shot(w_("3.3", "neeche", 0, -.1), "under", (1310, 700, 2300), (1310, 900, 1500), fx=dict(dim=(.9, .6)), post=bubbles, split=False)
shot(a_("3.4", -.7), "bridge", (1150, 800, 2000), (1330, 770, 1650), [C("fride", (860, 1300), (930, 985), 560, gal=.93, bob=1, light=DUSK, br=1)], fx=dict(snow=.7, fog=.35, shake=[CUE["creak"]], amp=8), split=False)
shot(CUE["p1"] - .25, "bridge", (1330, 1000, 900), (1330, 1010, 760), fx=dict(snow=.6, shake=[CUE["p1"], CUE["p2"]], amp=34), post=planks(CUE["p1"]), split=False)
shot(CUE["p2"] - .2, "bridge", (1330, 770, 1650), (1330, 780, 1550), [C("fride", 1310, (985, 1040), 560, rot=(0, 9), light=DUSK, br=1)], fx=dict(snow=.6, shake=[CUE["p2"]], amp=40), post=planks(CUE["p2"]), split=False)
shot(CUE["p3"], "broken", (1344, 820, 1800), (1400, 900, 1500), [C("fride", (1370, 1420), (900, 1900), 560, rot=(14, 75), light=NIGHT, shadow=False)], fx=dict(snow=.6, shake=[CUE["p3"], CUE["splash"]], amp=46), post=chain(planks(CUE["p3"]), flash(CUE["p3"], a=150)), split=False)
UW = dict(dim=(1, .85))
shot(CUE["splash"] + .9, "under", (1310, 560, 1900), (1330, 700, 1500), [B_("dfull", (940, 980), (560, 1000), 620, rot=(155, 190), light=(.62, .5, .36))], fx=UW, post=bubbles, split=False)
shot(w_("3.6", "barf", 0, -.1), "under", (1480, 640, 1100), (1559, 690, 560), fx=UW, post=chain(bubbles, nishanglow(1559, 685, 70, .2)), split=False)
shot(w_("3.6", "upar", 0, -.1), "under", (1310, 420, 1100), (1310, 560, 2300), [B_("dfull", 960, (760, 1150), (760, 560), rot=(10, 24), light=(.5, .42, .32))], fx=dict(dim=(1.1, .7)), post=bubbles)
shot(a_("3.7", -.1), "under", (1310, 900, 1300), (1310, 1000, 900), [B_("rider", 960, (1060, 1110), (1120, 1220), light=(.85, .66, .46), mouth=0, hair=2.5)], g=(.8, .8, .8), blur=5, fx=dict(dim=(1, .35)), post=bubbles, foc=(960, 420))
shot(a_("3.8", -.5), "hat", (1344, 800, 2400), (1344, 1050, 1300), g=(.8, .8, .8), fx=dict(snow=.7, fog=.3))
shot(a_("3.9", -.2), "room", (1539, 700, 1300), None, [B_("garun", 960, (1080, 1100), (1200, 1250), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
# ===== 4
shot(a_("4.1", -.8), "hat", (1100, 760, 2500), (1250, 820, 2000), [C("farmer", (1960, 1840), 1380, 640, fl=False, br=1)], fx=dict(snow=.6, fog=.5), split=False)
shot(w_("4.1", "kinare", 0, -.1), "hat", (1344, 1000, 1500), (1344, 1080, 900), fx=dict(snow=.6, fog=.3), split=False)
shot(w_("4.1", "faxi", 0, -.1), "hat", (1500, 800, 2000), (1500, 820, 1700), [C("faxi", 1560, 1420, 760, br=1, light=(.9, .9, .9))], fx=dict(snow=.7, fog=.35, rumble=.8), split=False)
shot(a_("4.2", -.1), "church", (1344, 780, 2500), (1100, 900, 1600), fx=dict(snow=.7, fog=.5), foc=(700, 450), split=False)
shot(w_("4.2", "pul", 0, -.1), "broken", (1344, 780, 2400), (1380, 820, 1800), fx=dict(fog=.4, snow=.5), split=False)
shot(w_("4.2", "bas", 0, -.1), "farm", (1344, 850, 2400), (1430, 860, 1700), [C("farmer", (2000, 1650), 1420, 560, light=COLD, br=1)], fx=dict(snow=.8, fog=.35, lamp=[(1458, 853, 130, .4)]), split=False)
shot(w_("4.2", "aur", 0, -.1), "room", (1300, 800, 2300), (1300, 800, 2000), [C("thor", 1000, 1560, 960, light=WARM), C("farmer", 1800, 1500, 900, light=WARM)], fx=dict(lamp=[(1539, 739, 330, .4)]), split=False)
shot(a_("4.3", -.15), "room", (1450, 700, 1300), None, [B_("thor", 960, (1260, 1290), (1380, 1440), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
shot(a_("4.4", -.1), "room", (1700, 720, 1300), (1660, 720, 1200), [B_("farmer", 960, (1480, 1520), (1560, 1640), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), foc=(900, 330), split=False)
shot(a_("4.5", -.15), "room", (1400, 700, 1500), (1450, 700, 1300), [B_("thor", 880, (1130, 1160), (1200, 1280), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), foc=(880, 330))
shot(a_("4.6", -.1), "room", (1300, 760, 1500), (1400, 760, 1400), [B_("thcoin", 740, 900, 900, light=WARM), B_("farmer", 1560, 1180, 1080, light=WARM)], blur=6, fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
shot(CUE["coin"] - .5, "room", (1600, 900, 1000), None, g=(.6, .6, .6), blur=10, post=coins, split=False)
shot(w_("4.6", "aur", 0, -.1), "farm", (1430, 860, 1700), (1600, 860, 1900), [C("farmer", (1650, 2100), 1420, 560, fl=True, light=COLD, br=1)], fx=dict(snow=.8, fog=.35, lamp=[(1458, 853, 130, .4)]), split=False)
shot(a_("4.7", -.1), "room", (1250, 700, 1500), (1200, 700, 1300), [B_("garun", 960, (1040, 1070), (1100, 1180), light=(.62, .7, .84), tilt=(0, 4), sad=1.)], g=(.75, .75, .75), blur=8, fx=dict(lamp=[(1539, 739, 330, .3)]), split=False)
shot(w_("4.7", "magar", 0, -.1), "room", (1400, 740, 1700), (1420, 740, 1500), [B_("thor", 640, 1010, 1010, light=WARM), B_("garun", 1330, 1060, 900, light=WARM, off=1)], blur=6, fx=dict(lamp=[(1539, 739, 330, .5)]), foc=(700, 350))
shot(a_("4.8", -.1), "room", (1344, 800, 2400), (1400, 800, 2000), [C("sreach", 900, 1500, 860, light=WARM), C("thor", 1850, 1580, 900, light=WARM)], fx=dict(lamp=[(1539, 739, 330, .4)]), split=False)
shot(w_("4.8", "sirf", 0, -.1), "room", (1200, 700, 1400), (1250, 700, 1200), [B_("sigga", 960, (1060, 1100), (1140, 1230), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), foc=(960, 380))
shot(w_("4.8", "aur", 0, -.1), "room", (1500, 800, 1300), None, [B_("thcoin", 800, 930, 930, light=WARM)], blur=7, fx=dict(lamp=[(1539, 739, 330, .5)], shake=[CUE["cup"]], amp=14), post=cup, split=False)
shot(a_("4.9", -.1), "room", (1646, 620, 1000), (1646, 600, 800), [B_("thor", 960, (1250, 1400), (1350, 1620), light=(.5, .6, .78))], g=(.6, .6, .6), blur=8, fx=dict(dim=(1, .6)), foc=(960, 380))
# ===== 5
shot(a_("5.1", -.9), "farm", (1100, 780, 2400), (1300, 820, 1900), fx=dict(snow=.9, fog=.4, lamp=[(1458, 853, 150, .5)]), split=False)
shot(w_("5.1", "garun", 0, -.1), "room", (1300, 800, 2400), (1400, 800, 2000), [C("gmit", 1000, 1480, 860, light=WARM)], fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
shot(w_("5.1", "us", 0, -.1), "room", (1500, 700, 1400), (1550, 700, 1250), [B_("garun", 960, (1050, 1080), (1120, 1190), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
shot(w_("5.1", "laal", 0, -.1), "room", (1500, 800, 1200), None, [B_("gmit", (900, 930), 1500, (1850, 1950), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
shot(a_("5.2", -.1), "door_in", (1344, 800, 2300), (1300, 800, 1900), [C("sreach", 1000, 1470, 880, fl=True, light=(.75, .8, .9))], fx=dict(lamp=[(1949, 504, 260, .35)]), split=False)
shot(a_("5.3", -.15), "door_in", (1344, 700, 1300), (1344, 700, 1200), [B_("sigga", 960, (1060, 1090), (1140, 1210), light=(.8, .86, .96))], blur=7, fx=dict(lamp=[(1949, 504, 260, .35)]), foc=(960, 380))
shot(a_("5.4", -.15), "room", (1500, 700, 1300), None, [B_("garun", 960, (1080, 1110), (1180, 1250), light=WARM)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
shot(a_("5.5", -.1), "door_in", (1344, 760, 1700), (1344, 760, 1600), [B_("sigga", 960, 1040, 1080, light=(.8, .86, .96), tilt=(0, -4))], blur=6, fx=dict(lamp=[(1949, 504, 260, .35)]), split=False)
shot(w_("5.5", "magar", 0, -.1), "door_in", (1344, 820, 2000), (1500, 820, 1900), [C("sreach", (1250, 1600), 1470, 860, fl=True, light=(.7, .74, .84)), C("thor", (1560, 1900), 1560, 940, light=(.7, .74, .84))], fx=dict(lamp=[(1949, 504, 260, .35)], rumble=1.5), foc=(960, 380))
shot(a_("5.6", -.1), "room", (1344, 800, 2600), (1480, 780, 1900), [C("gmit", 1000, 1480, 820, light=WARM)], g=(.85, .85, .85), fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
shot(a_("5.7", -.3), "room", (1539, 780, 900), (1539, 760, 600), fx=dict(lamp=[(1539, 739, 200, .45)]), split=False)
shot(a_("5.8", -.5), "room", (1646, 620, 1300), (1646, 590, 800), [B_("garun", 620, 1060, (1060, 1120), light=(.66, .74, .88), tilt=3, sad=1.)], blur=4, fx=dict(lamp=[(1539, 739, 260, .35)]), split=False)
shot(LN["5.8"]["w"][-3] - .15, "path", (1344, 760, 2300), (1344, 720, 1700), g=(.62, .58, .56), fx=dict(snow=1, fog=.6), split=False)
shot(a_("5.9", -.1), "broken", (1344, 780, 2500), (1400, 800, 1900), g=(.85, .8, .78), fx=dict(snow=.6, fog=.6))
shot(w_("5.9", "jahan", 0, -.1), "broken", (1380, 900, 1400), (1390, 960, 900), g=(.8, .75, .72), fx=dict(snow=.6, fog=.6), split=False)
shot(a_("5.10", -.1), "door_in", (1344, 820, 2400), (1344, 900, 1500), g=(.85, .85, .9), fx=dict(dim=(1, .85)), split=False)
shot(CUE["dastak"] - .35, "door_out", (1250, 800, 1500), None, g=(.8, .8, .8), blur=3, fx=dict(snow=.6, shake=[CUE["dastak"] + q for q in (0, .62, 1.3)], amp=20), post=knocks, split=False)
shot(a_("5.11", -.35), "room", (1500, 700, 1200), None, [B_("garun", 960, (1120, 1140), (1260, 1310), light=(.66, .74, .88), sad=1.)], blur=8, fx=dict(lamp=[(1539, 739, 330, .4)]), split=False)
shot(a_("5.12", -.3), "door_in", (1344, 900, 1500), (1344, 1150, 800), g=(.85, .85, .95), fx=dict(dim=(1, .8)), split=False)
shot(w_("5.12", "jaise", 0, -.1), "under", (1310, 700, 1700), (1310, 800, 1300), g=(.6, .6, .6), post=bubbles, split=False)
shot(a_("5.13", -.3), "door_out", (1378, 800, 1700), (1378, 800, 1300), [B_("dfull", 1000, (1030, 1060), (960, 1010), light=(.2, .16, .14))], g=(.6, .6, .6), fx=dict(snow=.8, fog=.4), split=False)
shot(a_("5.14", -.2), "door_in", (1344, 800, 1700), (1344, 800, 1300), [B_("garun", 960, 1080, (1060, 1120), light=(.6, .62, .72), sad=.8)], g=(.9, .9, .95), fx=dict(dim=(1, .85)), split=False)
shot(a_("5.15", -.1), "room", (1500, 700, 1500), (1450, 700, 1300), [B_("garun", (1000, 940), (1060, 1080), (1130, 1200), light=WARM, tilt=(-3, 3))], blur=8, fx=dict(lamp=[(1539, 739, 330, .45)]), foc=(960, 380))
shot(w_("5.15", "magar", 0, -.1), "farm", (1250, 850, 1300), (1300, 850, 1200), [B_("rider", 720, 1030, 1040, light=COLD), B_("garun", 1310, 1080, 930, light=COLD, off=1)], g=(.9, .9, 1.), blur=6, fx=dict(snow=.6, dim=(.75, .55)), foc=(1300, 380))
shot(a_("5.16", -.15), "room", (1539, 760, 900), (1539, 750, 700), fx=dict(lamp=[(1539, 739, 200, .45)]), post=lambda f, t, p, i: f * (1 - .9 * ss(w_("5.16", "bujhaya"), w_("5.16", "bujhaya") + .18, t)), split=False)
shot(CUE["darwaza"] - .15, "door_in", (1344, 810, 1900), (1344, 800, 1350), pre=doorpre, g=(.85, .85, .9), fx=dict(snow=.0), split=False, post=lambda f, t, p, i: fog(f, t, .5 * ss(CUE["darwaza"] + .6, CUE["darwaza"] + 2, t), 420, 60))
# ===== 6
FM = dict(snow=.85, fog=.45, lamp=[(1458, 853, 100, .15)])
shot(a_("6.1", -.6), "farm", (1344, 780, 2500), (1344, 850, 1900), [C("faxi", 1700, 1420, 560, light=NIGHT, br=1), C("dfull", 1230, 1430, 690, light=NIGHT)], g=(.72, .7, .7), fx=FM, split=False)
shot(w_("6.1", "topi", 0, -.1), "farm", (1300, 800, 1200), None, [B_("dead", 960, (1150, 1170), (1200, 1250), light=NIGHT, mouth=0)], g=(.6, .58, .58), blur=6, fx=SNW, split=False)
shot(w_("6.1", "us", 0, -.1), "farm", (1230, 1250, 1000), (1230, 1300, 800), [C("dfull", 1230, 1430, 690, light=NIGHT)], g=(.72, .7, .7), fx=SNW, split=False)
shot(a_("6.2", -.15), "door_in", (1344, 760, 1300), None, [B_("garun", 960, (1080, 1100), (1180, 1230), light=COLD, br=1)], g=(.7, .7, .8), blur=7, fx=dict(fog=.2))
shot(a_("6.3", -.2), "farm", (1300, 800, 1100), (1300, 800, 1000), [B_("dead", 960, (1160, 1220), (1220, 1320), light=NIGHT)], g=(.55, .52, .52), blur=6, fx=SNW, split=False)
shot(a_("6.4", -.1), "room", (1400, 800, 1900), (1400, 800, 1700), [B_("gcoat", 960, (1000, 1010), (1020, 1060), light=(.7, .7, .78))], g=(.5, .46, .5), blur=5, foc=(960, 330), split=False)
shot(w_("6.4", "doosri", 0, -.1), "farm", (1300, 850, 1300), None, [B_("gcoat", 860, (1420, 1330), (1750, 1800), light=COLD, free=True)], g=(.7, .66, .66), blur=6, fx=SNW, split=False)
shot(a_("6.5", -.1), "farm", (1500, 850, 1600), (1450, 850, 1300), [B_("gback", 960, 1000, (900, 940), light=COLD)], g=(.7, .66, .66), blur=3, fx=SNW, foc=(1060, 560))
shot(a_("6.6", -.1), "farm", (1300, 850, 1700), (1330, 850, 1500), [B_("dreach", (640, 700), 900, 860, light=NIGHT), B_("gcoat", 1430, 1010, 900, light=COLD, br=1)], g=(.7, .66, .66), blur=3, fx=SNW, split=False)
shot(w_("6.6", "dastane", 0, -.1), "farm", (1300, 800, 900), None, [B_("dreach", (640, 720), 1600, 2200, light=NIGHT)], g=(.6, .56, .56), blur=7, fx=SNW, split=False)
shot(w_("6.6", "jaise", 0, -.1), "farm", (1600, 800, 1100), None, [B_("gcoat", 960, (1180, 1200), (1300, 1360), light=COLD, br=1, tilt=-3)], g=(.6, .56, .56), blur=7, fx=dict(snow=.8, fog=.4, rumble=1.), split=False)
shot(a_("6.7", -.1), "farm", (1344, 850, 2100), (1600, 850, 1900), [C("fdouble", (1250, 1900), 1430, 620, gal=.93, bob=1, light=COLD, br=1)], g=(.8, .76, .74), fx=SNW, ease=False, split=False)
shot(a_("6.8", -.2), "path", (1150, 800, 1900), (1500, 800, 1900), [B_("fdouble", 960, 790, 660, gal=1., bob=1, light=COLD, br=1)], g=(.75, .72, .7), fx=SNW, ease=False, split=False)
shot(w_("6.8", "saansein", 0, -.15), "path", (1500, 780, 1500), (1700, 780, 1500), [B_("fdouble", (860, 840), (1080, 1100), (1060, 1120), gal=.93, bob=1, light=COLD, br=1)], g=(.7, .67, .66), blur=3, fx=dict(snow=.6, fog=.3), ease=False, split=False)
shot(a_("6.9", -.25), "path", (1344, 780, 1300), None, [B_("gcoat", 960, (1130, 1150), (1240, 1290), light=COLD, br=1)], g=(.6, .56, .56), blur=6, fx=SNW, split=False)
# ===== 7
RD = dict(gal=.95, bob=1, light=COLD, br=1)
shot(a_("7.1", -.9), "path", (900, 760, 2500), (1500, 760, 2300), [B_("fdouble", (500, 1200), 770, (330, 360), **RD)], g=(.85, .82, .8), fx=dict(snow=.9, fog=.5), ease=False, split=False)
shot(w_("7.1", "raasta", 0, -.1), "path", (1100, 800, 1600), (1600, 800, 1600), [B_("fdouble", 960, 860, 800, **RD)], g=(.75, .72, .7), fx=SNW, ease=False, foc=(820, 300))
shot(a_("7.2", -.15), "path", (1200, 780, 1200), (1350, 780, 1200), [B_("gcoat", 960, 1120, (1230, 1270), light=COLD, br=1)], g=(.6, .57, .56), blur=6, fx=SNW, ease=False, split=False)
shot(a_("7.3", -.15), "path", (1400, 780, 1200), (1550, 780, 1200), [B_("dead", 960, 1160, (1210, 1260), light=NIGHT)], g=(.55, .52, .52), blur=6, fx=SNW, ease=False, split=False)
shot(a_("7.4", -.1), "path", (1350, 780, 1100), (1400, 780, 1100), [B_("gcoat", 960, 1230, 1430, light=COLD, br=1, tilt=3)], g=(.6, .57, .56), blur=6, fx=SNW, split=False)
shot(a_("7.5", -.45), "path", (1550, 780, 900), (1600, 780, 800), [B_("dead", 960, (1330, 1460), (1480, 1720), light=NIGHT)], g=(.45, .42, .42), blur=7, fx=dict(snow=.7, dim=(1, .85)), split=False)
shot(a_("7.6", -.1), "path", (1200, 780, 1300), (1400, 780, 1300), [B_("gcoat", 960, 1120, (1240, 1300), light=COLD, br=1, sad=-.85, tilt=(3, -4))], g=(.6, .57, .56), blur=6, fx=SNW, ease=False, split=False)
shot(w_("7.6", "us", 0, -.1), "path", (1100, 800, 1300), (1500, 800, 1300), [B_("fdouble", (1010, 1060), (1400, 1460), (1500, 1620), **RD)], g=(.7, .67, .66), blur=3, fx=SNW, ease=False, split=False)
shot(a_("7.7", -.35), "path", (1300, 780, 1000), None, [B_("gcoat", 960, (1220, 1260), (1400, 1500), light=COLD, br=1)], g=(.5, .47, .47), blur=7, fx=SNW, split=False)
shot(a_("7.8", -.3), "path", (1400, 780, 1100), (1400, 780, 900), [B_("dhead", 960, (1120, 1180), (1120, 1260), light=(.34, .28, .26))], g=(.4, .37, .37), blur=7, fx=dict(snow=.7), split=False)
shot(a_("7.9", -.1), "path", (900, 780, 1700), (1600, 780, 1700), [B_("fdouble", 960, 800, 640, **RD)], g=(.7, .67, .66), fx=dict(snow=1, fog=.5, wind=240), ease=False, split=False)
shot(w_("7.9", "us", 1, -.1), "path", (1300, 780, 900), None, [B_("gcoat", 960, (1290, 1380), (1520, 1720), light=COLD, br=1)], g=(.45, .42, .42), blur=7, fx=dict(snow=.6, shake=[w_("7.9", "us", 1) + q * .66 for q in range(9)], amp=7), foc=(960, 380))
shot(a_("7.10", -.2), "path", (1400, 780, 1100), (1500, 780, 1100), [B_("gcoat", 1080, 1130, 1260, light=COLD, br=1), B_("dhead", 330, 1180, 900, light=(.16, .13, .12))], g=(.5, .47, .47), blur=6, fx=SNW, split=False)
RG = dict(gal=1.92, bob=1, light=COLD, br=1)
shot(a_("7.11", -.2), "moon", (600, 1000, 1900), (1400, 1000, 1900), [B_("fdouble", (700, 980), 770, 560, **RG)], g=(.62, .6, .6), fx=dict(snow=.9, fog=.5, wind=260), ease=False, split=False)
shot(w_("7.11", "aur", 0, -.1), "moon", (1300, 1150, 1400), (1600, 1150, 1400), [B_("fdouble", 960, 830, 800, **RG)], g=(.6, .58, .58), fx=dict(snow=.9, fog=.4, wind=260, shake=[w_("7.11", "jhatke")], amp=40), ease=False, split=False)
shot(w_("7.11", "jhatke", 1, -.1), "moon", (1400, 800, 1100), None, [B_("dead", 960, 1170, 1240, light=NIGHT, mouth=0, tilt=(0, 9))], g=(.5, .48, .48), blur=6, fx=dict(snow=.8, wind=240), split=False)
shot(a_("7.12", -.15), "moon", (1344, 800, 2300), (1560, 520, 1400), [B_("fdouble", (700, 1060), 800, 300, gal=1.92, bob=1, light=NIGHT)], post=moonopen, fx=dict(snow=.6), split=False)
# ===== 8
DHH = lambda f, t, p, i: glow(f, 960, 408, 30, (255, 252, 245), 0)
shot(a_("8.1", -1.0), "moon", (1599, 500, 1500), (1599, 480, 1200), [B_("dhead", 960, (1000, 1080), (930, 1080), light=(.95, .84, .78))], g=(.8, .8, .8), blur=4, fx=dict(snow=.6), split=False)
shot(w_("8.1", "wahan", 0, -.1), "moon", (1599, 450, 1000), None, [B_("gcoat", 960, (1150, 1170), (1280, 1330), light=(1, .88, .78), br=1)], g=(.8, .8, .8), blur=7, fx=dict(snow=.6, rumble=.8), split=False)
shot(w_("8.1", "aur", 0, -.1), "moon", (1599, 450, 900), None, [B_("dhead", (945, 915), (1330, 2420), (1460, 3050), light=(1, .88, .8))], g=(.7, .7, .7), blur=7, fx=dict(snow=.4), split=False)
shot(a_("8.2", -.12), None, (960, 408, 1920), None, [B_("dhead", (905, 895), (3600, 3750), (4900, 5150), light=(1.1, 1, .95))], fx=dict(rumble=3), post=flash(a_("8.2"), a=120), split=False)
shot(a_("8.3", -.5), "moon", (1400, 700, 1700), (1500, 650, 1500), [B_("fdouble", 960, 820, 640, gal=.95, bob=1, light=COLD, br=1)], g=(.9, .9, .9), fx=SNW, foc=(900, 260), split=False)
shot(w_("8.3", "dheere", 0, -.1), "moon", (1500, 600, 1200), None, [B_("dead", 960, (1160, 1190), (1210, 1280), light=(.6, .5, .44), mouth=0)], g=(.6, .6, .6), blur=6, fx=SNW, split=False)
shot(a_("8.4", -.3), "moon", (1599, 420, 1500), (1599, 380, 1100), [B_("dead", 560, 1050, (1040, 1080), light=(.72, .6, .52))], g=(.95, .95, .95), blur=2, fx=dict(snow=.5), split=False)
shot(w_("8.4", "maut", 0, -.1), "moon", (1500, 600, 1000), None, [B_("dead", 960, (1230, 1300), (1320, 1440), light=(.7, .56, .5), red=(0, .5))], g=(.5, .5, .5), blur=7, fx=dict(snow=.5), split=False)
shot(w_("8.4", "kya", 0, -.1), "moon", (1599, 450, 1000), (1599, 450, 900), [B_("dhead", 960, (1090, 1160), (1100, 1220), light=(.95, .84, .78), tilt=2)], g=(.7, .7, .7), blur=7, fx=dict(snow=.5), split=False)
shot(w_("8.4", "nazar", 0, -.1), "moon", (1500, 600, 800), None, [B_("dead", 960, (1500, 1620), (1700, 1920), light=(.7, .54, .5), red=(.5, 1.))], g=(.35, .35, .35), blur=8, fx=dict(snow=.4), split=False)
shot(a_("8.5", -.5), "moon", (1344, 700, 1000), None, [B_("gcoat", 960, (1230, 1300), (1420, 1560), light=COLD, br=1)], g=(.5, .5, .5), blur=7, fx=dict(snow=.7, rumble=1.4), foc=(960, 380))
shot(a_("8.6", -.15), "moon", (1300, 700, 900), None, [B_("gcoat", 960, (1330, 1360), (1600, 1660), light=COLD, br=1)], g=(.45, .45, .45), blur=7, fx=dict(snow=.6, rumble=.8), split=False)
shot(a_("8.7", -.2), "path", (500, 800, 1900), (2100, 800, 1900), [B_("fdouble", 960, 790, 660, **RG)], g=(.75, .72, .7), fx=dict(snow=1., fog=.5, wind=420), ease=False, split=False)
shot(w_("8.7", "garun", 0, -.1), "path", (700, 780, 1000), (1900, 780, 1000), [B_("gcoat", 960, 1150, 1290, light=COLD, br=1, tilt=(4, -4))], g=(.55, .52, .52), blur=7, fx=dict(snow=.9, wind=420, rumble=2), ease=False, split=False)
shot(w_("8.7", "bheege", 0, -.1), "path", (700, 780, 1000), (1900, 780, 1000), [B_("fdouble", 1120, 1560, 1750, **RG)], g=(.6, .57, .57), blur=6, fx=dict(snow=.9, wind=420), ease=False, split=False)
shot(a_("8.8", -.1), "moon", (500, 900, 2300), (1500, 900, 2300), [B_("fdouble", (500, 1300), 760, 280, gal=1.92, bob=1, light=NIGHT)], g=(.85, .85, .85), fx=dict(snow=.8, fog=.4, wind=240), ease=False, split=False)
shot(a_("8.9", -.1), "path", (1000, 780, 1100), (1500, 780, 1100), [B_("gcoat", 960, 1130, (1240, 1300), light=COLD, br=1)], g=(.55, .52, .52), blur=7, fx=dict(snow=.8, wind=240), ease=False, split=False)
shot(w_("8.9", "woh", 1, -.1), "church", (700, 800, 2500), (1250, 740, 1700), [B_("fdouble", (200, 560), 780, 260, gal=1.92, bob=1, light=NIGHT)], g=(.85, .82, .8), fx=dict(snow=.8, fog=.5), split=False)
# ===== 9
shot(a_("9.1", -.9), "church", (1344, 800, 2500), (1344, 780, 2100), [C("fdouble", (500, 980), 1440, 520, gal=.93, bob=1, light=NIGHT, br=1)], g=(.9, .87, .85), fx=SNW, split=False)
shot(w_("9.1", "andar", 0, -.1), "porch", (1344, 800, 2300), (1344, 760, 1500), g=(.75, .72, .72), fx=SNW, split=False)
shot(a_("9.2", -.1), "church", (1100, 900, 1700), (1000, 950, 1500), [C("dreach", 1100, 1440, 660, fl=True, light=NIGHT)], g=(.85, .82, .8), fx=SNW, split=False)
shot(a_("9.3", -.2), "church", (1200, 800, 1200), None, [B_("dead", 960, (1150, 1200), (1200, 1300), light=NIGHT)], g=(.55, .52, .52), blur=6, fx=SNW)
shot(a_("9.4", -.1), "church", (1000, 900, 1700), (900, 920, 1500), [B_("gback", 1280, 1130, 1000, light=COLD)], g=(.85, .82, .8), fx=SNW, split=False)
shot(w_("9.4", "taza", 0, -.1), "grave", (1700, 800, 1700), (1400, 900, 1700), fx=dict(snow=.7, fog=.4), split=False)
shot(w_("9.4", "aur", 0, -.1), "grave", (1000, 600, 1500), (945, 460, 800), fx=dict(snow=.7, fog=.4), split=False)
shot(a_("9.5", -.2), "church", (1200, 800, 1000), None, [B_("gcoat", 960, (1200, 1290), (1360, 1540), light=COLD, br=1)], g=(.5, .47, .47), blur=7, fx=dict(snow=.7, rumble=.8), split=False)
shot(a_("9.6", -.15), "grave", (1380, 950, 1800), (1411, 1000, 1200), g=(.95, .9, .88), fx=dict(snow=.6, fog=.4), split=False)
shot(w_("9.6", "aur", 0, -.1), "grave", (1250, 960, 900), (1560, 1060, 900), g=(.9, .86, .84), fx=dict(snow=.6, fog=.4), split=False)
shot(w_("9.6", "jaise", 0, -.1), "church", (1200, 800, 1000), None, [B_("gcoat", 1050, 1160, 1280, light=COLD, br=1), B_("dead", 420, 1060, 760, light=(.3, .25, .23), mouth=0, red=(0, .7))], g=(.45, .42, .42), blur=6, fx=dict(snow=.6, dim=(1, .85)), split=False)
shot(a_("9.7", -.15), "church", (900, 850, 1800), (1250, 800, 1700), [C("gback", (900, 1180), (1480, 1250), (760, 480), light=COLD)], g=(.85, .82, .8), fx=dict(snow=.9, fog=.4, rumble=2), split=False)
shot(w_("9.7", "girja", 0, -.1), "porch", (1344, 700, 2000), (1344, 420, 1100), g=(.9, .87, .87), fx=SNW, split=False)
shot(w_("9.7", "us", 0, -.1), "porch", (1344, 780, 1700), (1344, 780, 1500), [C("grope", (1200, 1230), 1280, 780, light=COLD, br=1, shadow=False)], g=(.85, .82, .82), fx=SNW, split=False)
BL = CUE["bell"]


def ropes(ts):
    def g(f, t, p, i):
        return f
    return g


shot(BL[0] - .1, "porch", (1344, 200, 1000), (1344, 180, 900), g=(1., .97, .95), fx=dict(snow=.6, shake=BL, amp=12), split=False)
shot(CUE["grab"] - .1, "porch", (1300, 800, 1400), (1280, 800, 1250), [C("grope", 1290, 1280, 820, light=COLD, shadow=False), B_("hcoat", (180, 330), 900, 640, light=NIGHT)], g=(.75, .72, .72), blur=2, fx=dict(snow=.7, shake=[CUE["grab"] + .3], amp=40), split=False)
shot(a_("9.9", -.2), "porch", (1000, 800, 1000), None, [B_("dead", 960, (1200, 1290), (1280, 1440), light=(.72, .56, .5), red=(.25, .9))], g=(.45, .42, .42), blur=7, fx=dict(snow=.7))
shot(a_("9.10", -.1), "grave", (1300, 900, 1500), (1350, 950, 1300), [C("grope", (1500, 1430), 1180, 700, rot=-8, light=COLD, shadow=False)], g=(.8, .76, .76), fx=dict(snow=.8, fog=.6, rumble=4), split=False)
shot(w_("9.10", "jooton", 0, -.1), "grave", (1500, 1200, 900), (1460, 1180, 800), [C("grope", (1480, 1440), 1200, 760, rot=-6, light=COLD, shadow=False)], g=(.8, .76, .76), fx=dict(snow=.6, rumble=4), split=False)
shot(w_("9.10", "ungliyan", 0, -.1), "porch", (1344, 500, 900), None, [B_("grope", (700, 740), (1500, 1540), 1700, light=COLD)], g=(.75, .72, .72), blur=4, fx=dict(snow=.7, rumble=3), split=False)
shot(w_("9.10", "ghanti", 0, -.1), "porch", (1344, 190, 900), (1344, 180, 800), fx=dict(snow=.6, shake=BL, amp=16), split=False)
shot(a_("9.11", -.5), "porch", (1250, 800, 1100), None, [B_("gcoat", 1080, 1130, 1260, light=COLD, br=1), B_("hcoat", (330, 290), 930, 700, light=NIGHT)], g=(.55, .52, .52), blur=6, fx=dict(snow=.7, rumble=3), split=False)
shot(CUE["rip"], "porch", (1250, 800, 1000), (1250, 800, 1200), [B_("hcoat", (900, 640), 980, (980, 900), light=COLD)], g=(.5, .47, .47), blur=7, fx=dict(snow=.7, shake=[CUE["rip"]], amp=40), post=flash(CUE["rip"], a=170), split=False)
shot(a_("9.12", -.2), "farm", (1500, 850, 1500), (1450, 850, 1100), [B_("gback", 960, 1050, (980, 1080), light=COLD)], g=(.5, .5, .62), blur=4, fx=dict(snow=.5, dim=(.9, .7)), split=False)
shot(w_("9.12", "coat", 1, -.1), "porch", (1344, 800, 1500), (1344, 800, 1400), [C("grope", 1290, 1280, 820, light=COLD, br=1, shadow=False)], g=(.75, .72, .72), fx=SNW, split=False)
shot(w_("9.12", "sawaar", 0, -.1), "porch", (1250, 800, 1200), None, [B_("hcoat", (700, 760), 950, (900, 940), light=COLD)], g=(.5, .47, .47), blur=7, fx=SNW, split=False)
shot(w_("9.12", "aur", 0, -.1), "grave", (1411, 850, 1800), (1411, 950, 1500), [C("dreach", (1330, 1400), (1150, 1250), 680, light=NIGHT, shadow=False)], g=(.85, .8, .8), fx=dict(snow=.7, fog=.4, rumble=2), split=False)


def fall(f, t, p, i):
    q = t - CUE["gira"]
    y = 1220 + 1500 * max(0, q) ** 2
    return char(f, "dfull", 1400, min(y, 2400), 660, t, light=NIGHT, world=True, rot=min(25, 60 * max(0, q)), clip=1235, shadow=False)


shot(CUE["gira"] - .35, "grave", (1411, 900, 1500), (1411, 980, 1300), g=(.85, .8, .8), fx=dict(snow=.7, fog=.5, shake=[CUE["gira"] + .55], amp=44), post=fall, split=False)
shot(a_("9.13", -.6), "grave", (1380, 900, 1900), (1400, 960, 1500), pre=soil, g=(.9, .86, .86), fx=dict(snow=.8, fog=.5, rumble=2), split=False)
# ===== 10
TORCH = [(1620, 600, 140, .25), (1900, 560, 200, .3), (2200, 590, 160, .25)]
CR = dict(snow=.6, fog=.3, lamp=TORCH)
TL = (.74, .84, .98)
shot(a_("10.1", -.7), "crowd", (1600, 750, 1800), (1500, 780, 2300), fx=CR, split=False)
shot(w_("10.1", "garun", 0, -.1), "porch", (1344, 800, 1600), (1344, 800, 1400), [B_("garun", 960, 1060, (1020, 1080), light=COLD, br=1, sad=1.1, tilt=(6, 3))], blur=3, g=(.85, .84, .88), fx=SNW, split=False)
shot(w_("10.1", "sigga", 0, -.1), "crowd", (1700, 780, 1600), (1500, 800, 1500), [C("sreach", (1950, 1500), 1440, 720, fl=True, light=TL)], fx=dict(snow=.6, lamp=TORCH, rumble=1.5), split=False)
shot(a_("10.2", -.15), "crowd", (1800, 700, 1200), (1800, 700, 1100), [B_("sigga", 960, (1100, 1130), (1200, 1260), light=TL, br=1)], blur=6, fx=CR, split=False)
shot(a_("10.3", -.15), "crowd", (1200, 800, 1500), (1200, 800, 1300), [B_("garun", 960, 1080, (1160, 1200), light=COLD, br=1, tilt=(8, 0), sad=1.)], blur=5, fx=CR, split=False)
shot(w_("10.3", "ungli", 0, -.1), "crowd", (1700, 800, 1800), (1750, 800, 1600), [B_("gpoint", (620, 660), 900, (800, 840), light=TL, br=1), B_("thor", 1590, 1020, 860, light=TL)], blur=3, fx=CR, split=False)
shot(a_("10.4", -.15), "crowd", (1300, 750, 1100), (1300, 750, 1000), [B_("garun", 960, (1120, 1200), (1230, 1370), light=TL, br=1, tilt=(0, 3), sad=1.)], blur=6, fx=CR, split=False)
shot(a_("10.5", -.1), "crowd", (1900, 750, 1500), (1900, 750, 1400), [B_("thfear", 960, 900, (900, 930), light=TL)], blur=4, fx=dict(snow=.6, lamp=TORCH, rumble=1), split=False)
shot(w_("10.5", "magar", 0, -.1), "crowd", (1800, 700, 1200), (1800, 700, 1100), [B_("sigga", 960, (1080, 1120), (1180, 1270), light=TL, br=1)], blur=6, fx=CR, split=False)
shot(w_("10.5", "us", 0, -.1), "bridge", (1344, 880, 2000), (1378, 980, 900), g=(1., .96, .94), fx=dict(snow=.4, fog=.3))
shot(w_("10.5", "pul", 1, -.1), "crowd", (1900, 750, 1400), None, [B_("thfear", 1000, (940, 970), (1000, 1070), light=TL)], blur=5, fx=CR, split=False)
shot(w_("10.5", "marammat", 0, -.1), "room", (1500, 800, 1400), (1550, 800, 1200), [B_("thcoin", (800, 860), 920, 920, light=WARM)], g=(.85, .85, .85), blur=6, fx=dict(lamp=[(1539, 739, 330, .5)]), foc=(1250, 560))
shot(a_("10.6", -.1), "room", (1646, 620, 1200), (1646, 600, 900), [B_("thor", (760, 780), 1010, (1000, 1060), light=(.55, .64, .8))], g=(.8, .8, .8), blur=3, fx=dict(lamp=[(1539, 739, 260, .3)]), split=False)
shot(w_("10.6", "ek", 0, -.1), "bridge", (900, 800, 2000), (1300, 780, 1700), [C("fride", (800, 1250), (930, 980), 540, gal=.93, bob=1, light=DUSK, br=1)], g=(.95, .92, .92), fx=dict(snow=.6, fog=.4), ease=False, split=False)
shot(a_("10.7", -.3), "room", (1646, 600, 800), None, [B_("thor", 960, (1400, 1520), (1560, 1760), light=(.5, .56, .7))], g=(.5, .5, .5), blur=8, split=False)
shot(a_("10.8", -.2), "crowd", (1500, 780, 2400), (1500, 780, 1900), g=(.85, .85, .85), fx=CR, split=False)
shot(w_("10.8", "woh", 0, -.1), "path", (1344, 780, 1500), (1344, 780, 1300), [B_("dead", 960, (1120, 1180), (1180, 1290), light=NIGHT, mouth=0)], g=(.55, .52, .52), blur=5, fx=SNW, split=False)
shot(w_("10.8", "ya", 0, -.1), "room", (1646, 620, 1200), (1646, 600, 1000), [B_("thor", 960, (1180, 1260), (1280, 1420), light=(.55, .66, .84))], g=(.6, .6, .6), blur=7, fx=dict(lamp=[(1539, 739, 260, .3)]), split=False)
# ===== 11
shot(a_("11.1", -.9), "farm", (1000, 780, 2300), (1300, 820, 1800), fx=dict(snow=.6, fog=.3, lamp=[(1458, 853, 150, .5)]), split=False)
shot(w_("11.1", "darwaza", 0, -.1), "room", (1450, 760, 1600), (1480, 750, 1400), [B_("sigga", 620, 1010, 960, light=WARM), B_("garun", 1310, 1060, 930, light=WARM, off=1.3, sad=1.)], blur=5, fx=dict(lamp=[(1539, 739, 330, .55)]), foc=(1250, 380))
shot(a_("11.2", -.4), "path", (1344, 760, 2400), (1344, 720, 1800), g=(.62, .58, .57), fx=dict(snow=1, fog=.6), split=False)
shot(w_("11.2", "is", 0, -.1), "farm", (900, 820, 2000), (1500, 840, 1800), [C("faxi", (700, 1500), 1430, 520, light=(.2, .16, .15), bob=1)], g=(.65, .62, .62), fx=dict(snow=.9, fog=.5, lamp=[(1458, 853, 100, .3)]), ease=False, split=False)
shot(a_("11.3", -.15), "room", (1646, 600, 1300), (1646, 580, 620), g=(.6, .6, .64), fx=dict(dim=(1, .9)), post=lambda f, t, p, i: eyes(f, *w2s(1646, 590), 46 * W / CAM[2], .9 * W / CAM[2], ss(a_("11.3") + 1.4, e_("11.3"), t)), split=False)
shot(e_("11.3", .08), "room", (1646, 600, 900), None, [B_("thfear", 960, (1000, 1060), (1180, 1300), light=(.7, .62, .62))], g=(.4, .38, .4), blur=7, fx=dict(rumble=3), split=False)
shot(a_("11.4", -.5), "bed", (1344, 780, 2600), (1300, 800, 2000), g=(1.05, 1.05, 1.05), fx=dict(snow=0.), post=bedcoins, split=False)
shot(w_("11.4", "farsh", 0, -.1), "bed", (1200, 1200, 1300), (1900, 1200, 1300), g=(1.05, 1.05, 1.05), split=False)
shot(w_("11.4", "takiye", 0, -.1), "bed", (1380, 850, 900), (1375, 855, 480), g=(1.1, 1.1, 1.1), post=bedcoins, split=False)
shot(w_("11.4", "aur", 0, -.1), "bed", (2000, 650, 1500), (2150, 620, 900), g=(1., 1., 1.), fx=dict(dim=(1, .8)), split=False)
shot(a_("11.5", -.1), "path", (1200, 780, 2300), (1344, 780, 1900), [B_("sil_farmer", (1500, 1200), 790, (260, 420), br=0)], g=(.85, .82, .8), fx=SNW)
RK = w_("11.5", "rakh")


def drop(f, t, p, i):
    q = RK + .3 - t
    if q > 0:
        c = bgi("boulder")[440:1130, 740:1660].astype(np.float32)
        m = np.zeros(c.shape[:2], np.uint8)
        cv2.fillPoly(m, [np.array([(130, 330), (190, 190), (430, 70), (660, 90), (790, 200), (810, 420), (700, 590), (330, 610), (150, 500)])], 255)
        m = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32) / 255
        s = W / CAM[2]
        X, Y = w2s(1411 - 470, 720 - 2300 * q)
        A = np.float32([[s, 0, X], [0, s, Y]])
        mm = cv2.warpAffine(m, A, (W, H))[..., None]
        return cv2.warpAffine(c, A, (W, H)) * mm * .85 + f * (1 - mm)
    return f


shot(w_("11.5", "us", 0, -.1), "path", (800, 700, 1500), (900, 900, 1500), g=(.85, .82, .8), fx=dict(snow=.8, fog=.5, rumble=5), split=False)
shot(w_("11.5", "qabar", 0, -.1), "grave", (1411, 850, 2000), (1411, 900, 1800), pre=filled, g=(.9, .86, .86), fx=dict(snow=.7, fog=.4, rumble=1.5), post=drop, split=False)
shot(RK + .3, "boulder", (1230, 850, 1800), (1230, 850, 1600), fx=dict(snow=.8, fog=.4, shake=[RK + .3], amp=50), post=flash(RK + .3, a=60), split=False)
shot(a_("11.6", -.15), "room", (1500, 700, 1500), (1500, 700, 1300), [B_("garun", 960, (1060, 1090), (1140, 1220), light=WARM, sad=1.)], blur=8, fx=dict(lamp=[(1539, 739, 330, .5)]), split=False)
shot(w_("11.6", "us", 0, -.1), "door_in", (1344, 800, 2000), (1344, 800, 1600), [B_("garun", 960, 1080, (900, 960), light=(.66, .68, .76), sad=1.)], fx=dict(lamp=[(1949, 504, 260, .3)], dim=(1, .7)), split=False)
# ===== 12
PG = (.6, .56, .54)
shot(a_("12.1", -.9), "church", (1344, 800, 2300), (1344, 780, 1900), [B_("raavi", 960, 850, (620, 680))], g=(.75, .72, .7), fx=SNW, post=raavi_glow(960, 850, 650), split=False)
shot(w_("12.1", "magar", 0, -.1), "church", (1200, 780, 1500), (1250, 780, 1300), [B_("raavi", 880, 1200, (1100, 1170))], g=PG, blur=5, fx=SNW, post=raavi_glow(880, 1200, 1135), foc=(880, 330), split=False)
shot(a_("12.2", -.15), "crowd", (1800, 700, 1200), (1800, 700, 1100), [B_("sigga", 960, (1100, 1130), (1200, 1260), light=TL)], g=(.6, .6, .75), blur=6, fx=dict(snow=.5, dim=(.85, .6)), split=False)
shot(w_("12.2", "peeche", 0, -.1), "church", (1250, 780, 1300), (1300, 780, 1200), [B_("raavi", 1010, 1330, (1250, 1310))], g=PG, blur=6, fx=SNW, post=raavi_glow(1010, 1330, 1280), foc=(1010, 330))
shot(a_("12.3", -.15), "church", (1310, 560, 1500), (1310, 520, 1000), g=(.85, .82, .8), fx=dict(snow=.7, fog=.4), split=False)
shot(w_("12.3", "us", 2, -.1), "church", (1300, 780, 1100), (1300, 780, 1000), [B_("raavi", 960, (1500, 1560), (1450, 1560))], g=(.5, .46, .45), blur=7, fx=SNW, post=raavi_glow(960, 1530, 1505), foc=(960, 330))
shot(a_("12.4", -.15), "under", (1310, 600, 1900), (1310, 800, 1300), g=(.75, .75, .75), post=bubbles, split=False)
shot(w_("12.4", "ya", 0, -.1), "path", (1300, 780, 1000), None, [B_("reveal", 960, 946, (760, 790), light=(.13, .1, .1), mouth=0)], g=(.3, .28, .28), blur=8, fx=dict(snow=.5), post=lambda f, t, p, i: glow(f, 960, 900, 300, (25, 90, 200), .3 * (1 + .1 * np.sin(t * 17))), split=False)
shot(a_("12.5", -.3), "digger", (1344, 756, 2600), (1600, 850, 1900), fx=dict(snow=.6, fog=.45, lamp=[(1656, 628, 200, .0)]), split=False)
shot(w_("12.5", "ek", 0, -.1), "digger", (1880, 870, 1300), (1430, 1020, 900), fx=dict(snow=.6, fog=.4), split=False)
RV = lambda f, t, p, i: glow(f, 880, 760, 260, (25, 95, 215), .3 * (1 + .1 * np.sin(t * 17) + .07 * np.sin(t * 11)))
shot(a_("12.6", -.35), "path", (1300, 780, 1300), (1300, 780, 1200), [B_("reveal", 960, (946, 960), (770, 810), light=(.86, .8, .82))], g=(.5, .46, .46), blur=6, fx=SNW, post=RV, split=False)
shot(a_("12.7", -.25), "path", (1300, 780, 1000), None, [B_("reveal", 960, (1260, 1320), (1400, 1500), light=(.84, .78, .8))], g=(.42, .39, .39), blur=7, fx=SNW, post=RV, split=False)
shot(a_("12.8", -.25), "path", (1300, 780, 900), None, [B_("hcoat", (620, 660), 960, (900, 930), light=(.86, .8, .82))], g=(.4, .37, .37), blur=7, fx=SNW, split=False)
shot(w_("12.8", "aur", 0, -.1), "digger", (1430, 950, 1400), (1430, 1040, 620), g=(.8, .8, .8), fx=dict(snow=.6, fog=.5), split=False)
shot(a_("12.9", -.5), "path", (1300, 780, 700), None, [B_("reveal", 960, (1380, 1760), (1560, 2150), light=(.8, .7, .74), red=(0, 1.))], g=(.3, .27, .28), blur=8, fx=dict(snow=.5, dim=(1, .9)), split=False)
shot(CUE["end"], None, (960, 408, 1920), post=endcard, split=False)

SH.sort(key=lambda s: s["t"])
for j, s in enumerate(SH):
    s["end"] = SH[j + 1]["t"] if j + 1 < len(SH) else D["dur"]
TS = [s["t"] for s in SH]
SCN = [a_(f"{n}.1", -.9 if n not in (7, 8) else 0) for n in range(2, 13)]
BRK = [s["t"] for s in SH if any(abs(s["t"] - (LN[f"{n}.1"]["t0"])) < 1.3 and s["t"] <= LN[f"{n}.1"]["t0"] for n in (2, 3, 4, 5, 10, 11, 12))]


def scene(i):
    global cur_spk
    t = i / FPS
    j = max(0, bisect.bisect_right(TS, t) - 1)
    S = SH[j]
    cur_spk = next((q["s"] for q in D["lines"] if q["t0"] <= t <= q["t1"]), None)
    L_ = S["end"] - S["t"]
    n = max(1, int(np.ceil(L_ / 5.0))) if (S["split"] or L_ > 6.6) else 1
    k = min(n - 1, int((t - S["t"]) / L_ * n))
    q = (t - S["t"]) / L_ * n - k
    fx_, fy_ = S["foc"] or (W / 2, H * .46)
    for o in S["ch"]:
        if not o["world"] and o["k"] in EYE and not o.get("free"):
            h_ = Lp(o["h"], .5)
            fx_, fy_ = Lp(o["x"], .5), max(Lp(o["y"], .5), EYMIN.get(o["k"], 285) + h_ * (1 - EYE[o["k"]])) - h_ * (1 - EYE[o["k"]]) + 40
            break
    if k == 0:
        V[:] = [1., W / 2, H / 2, W / 2, H / 2]
    else:
        Z = (1.42, 1.16, 1.6)[(k - 1) % 3] * (1 + .05 * q)
        ox = (0, 90, -70)[(k - 1) % 3]
        V[:] = [Z, fx_, fy_, W / 2 + ox, H * .46]
    f = draw(S, t, i)
    for b in BRK:
        if abs(t - b) < .3:
            f = f * ss(0, .3, abs(t - b))
    if t < .25:
        f = f * t / .25
    g = np.random.default_rng(i).integers(0, 200, 2)
    f = 255 * (np.clip(f * VG, 0, 255) / 255) ** .84
    return f + GR[g[0]:g[0] + H, g[1]:g[1] + W]


COL = dict(R=(245, 240, 228), G=(255, 206, 150), S=(150, 205, 255), T=(255, 170, 120), B=(200, 230, 170))
CAPT = [c[0] for c in D["cap"]]
_cp = {}


def capimg(j):
    if j not in _cp:
        _cp.clear()
        a, b, s, tx = D["cap"][j]
        im = Image.new("RGB", (W, BAR))
        ImageDraw.Draw(im).text((W / 2, 58), tx, font=ImageFont.truetype(FONT, 52), fill=COL[s], anchor="mm")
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
            print(round(s["t"], 2), round(s["end"] - s["t"], 2), s["bg"], [c["k"] for c in s["ch"]])
    elif sys.argv[1] == "test":
        T = []
        for x in sys.argv[3:]:
            m = full(int(float(x) * FPS))
            m = cv2.resize(m, (480, 270), interpolation=cv2.INTER_AREA)
            cv2.putText(m, x, (4, 14), 0, .42, (0, 255, 255), 1, cv2.LINE_AA)
            T.append(m)
        T += [T[0] * 0] * (-len(T) % 4)
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[a:a + 4]) for a in range(0, len(T), 4)]), [1, 90])
    else:
        k, n = int(sys.argv[1]), int(sys.argv[2])
        a, b = N * k // n, N * (k + 1) // n
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-c:v", "libx264", "-threads", "1", "-preset", "fast", "-crf", "22", "-pix_fmt", "yuv420p", f"seg{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b):
            p.stdin.write(full(i).tobytes())
        p.stdin.close()
        sys.exit(p.wait())
