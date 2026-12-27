"""Ghungroo. SH = shot list (data.json ke waqt par). python anim.py test u.jpg <sec>.. | python anim.py <k> <n>"""
import bisect, json, os, re, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import motion as mo
import horror_fx as X

cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get("CAPFONT", "C:/Windows/Fonts/segoeuib.ttf")
IMPACT = os.path.join(HERE, "..", "..", "fonts", "impact.ttf")
FPS, W, H, BAR = 24, 1920, 816, 132
D = json.load(open("data.json", encoding="utf-8"))
SEG = (0., D["dur"])
I0 = int(SEG[0] * FPS)
N = int((SEG[1] - SEG[0]) * FPS)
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
    bashir=dict(ey=((406, 278), (531, 278)), hw=26, top=266, bot=290, lid=(55, 88, 140), m=(428, 420, 463, 418, 500, 420), jaw=110, chin=495, neck=560, d=24),
    ghazala=dict(ey=((315, 248), (450, 248)), hw=30, top=236, bot=262, lid=(120, 150, 200), m=(357, 362, 390, 360, 422, 362), jaw=105, chin=440, neck=500, d=24),
    bakht=dict(ey=((503, 283), (666, 283)), hw=32, top=270, bot=296, lid=(90, 128, 178), m=(513, 418, 570, 415, 628, 418), jaw=130, chin=500, neck=560, d=26),
    gamoo=dict(ey=((367, 282), (590, 282)), hw=30, top=268, bot=294, lid=(50, 75, 110), m=(477, 480, 510, 478, 542, 480), jaw=110, chin=560, neck=620, d=24))
SPK = dict(bashir="B", ghazala="G", bakht="A", gamoo="M")
LOOK = dict(bashir=((406, 278, 20, 12), (531, 278, 20, 12)), ghazala=((315, 248, 24, 14), (450, 248, 24, 14)), bakht=((503, 283, 24, 13), (666, 283, 24, 13)), gamoo=((590, 282, 22, 12),))
MOUTH = {}
EYE = dict(bashir=.2, ghazala=.18, bakht=.2, gamoo=.2)
EYMIN = {}
RED = {}
GAIT = {}
WALK = {}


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
        if len(_C) > 90:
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
                c = np.load(f"{k}.npy" if k.startswith("w_") else f"c_{k}.npy").copy()
            if lid:
                c = lidimg(c, RIG[k], lid)
            f = c.astype(np.float32)
            if not k.startswith("w_"):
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
        if b.shape[2] == 4:          # pink wala cutout ko poore frame ka close-up: kaala dhuandla peechha
            c = b.astype(np.float32); a = c[..., 3:] / 255
            s_ = min(1460 / c.shape[0], 2600 / c.shape[1]); c = cv2.resize(c, None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR); a = c[..., 3:] / 255
            cv_ = np.zeros((1512, 2688, 3), np.float32); cv_[...] = (14, 12, 16)
            cv_ += (np.exp(-(((np.mgrid[0:1512, 0:2688][1] - 1344) / 1100.) ** 2 + ((np.mgrid[0:1512, 0:2688][0] - 700) / 800.) ** 2)) * 30)[..., None] * np.float32((.6, .55, .7))
            y0, x0 = 1512 - c.shape[0], (2688 - c.shape[1]) // 2
            cv_[y0:, x0:x0 + c.shape[1]] = c[..., :3] * a + cv_[y0:, x0:x0 + c.shape[1]] * (1 - a)
            b = cv_.clip(0, 255).astype(np.uint8)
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
    i = min(int(round(t * FPS)), len(LIP) - 1)
    v = .22 * LIP[max(0, i - 1)] + .56 * LIP[i] + .22 * LIP[min(len(LIP) - 1, i + 1)]
    return v if v > .06 else 0.


def blinkv(t, off):
    p = (t + off) % 3.1
    return 0 if p > .25 else (.35 if p < .04 else .75 if p < .08 else 1. if p < .13 else .65 if p < .19 else .3)


def char(f, k, cx, by, h, t, light=(1, 1, 1), fl=False, tilt=0., rot=0., al=1., mouth=None, br=False, world=False, dark=0, gal=None, free=False, sad=0., hair=1., clip=None, off=0., shadow=True, red=0., gr=0., look=None, nerv=.4, mp=None, rub=0, blank=0, breathe=0., smile=0., fear=0., ang=0., nod=0., sway=0., turn=0., live=1.):
    """cx,by = neeche ka darmiyan; h = poori cutout ki unchai (screen px, ya world)"""
    k0 = k
    if sway:
        rot = rot + sway * np.sin(t * 2.3 + off) + sway * .35 * np.sin(t * 5.1 + off)
    al = float(np.clip(al, 0, 1))
    if al <= 0:
        return f
    if mp is not None and k in mo.WK and not world:
        by = max(by, EYMIN.get(k, 285) + h * (1 - EYE[k]))
    if mp is not None and k in mo.WK:      # insaan se bhoot: mp 0..1
        k = f"w_{k}_{int(round(np.clip(mp, 0, 1) * (mo.WK[k] - 1))):02d}"
        q_ = img(k).shape[0]
        by, h = by + 150 * h / (q_ - 300), h * q_ / (q_ - 300)
    if gr and k in mo.WK:          # asal chaal ke frame; 300 px hashiya walk.py ka
        k = mo.gait(k, t, gr, off)
        q_ = img(k).shape[0]
        by, h = by + 150 * h / (q_ - 300) * (W / CAM[2] if 0 else 1), h * q_ / (q_ - 300)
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
    lid = 0 if blank else blinkv(t, off) if r and "ey" in r else 0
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
        my = my - wt * dx * np.sin(a) + 3.5 * np.sin(t * 1.9 + off) * (1 - ss(ny + 80, hh, my)) - wt * nod * 9 * np.sin(t * 2 * np.pi * 1.7) ** 2
        if hair:
            hw = ss(r["jaw"] * 1.25, r["jaw"] * 2.4, np.abs(dx)) * ss(r["chin"] - 260, r["chin"] + 20, my) * (1 - ss(ny, ny + 330, my))
            mx = mx + hw * 6 * hair * np.sin(my / 70 + t * 2.4)
    else:
        mx = mx + (1 - my / hh) * hh * .009 * np.sin(t * 1.2 + off)
        if breathe:
            my = my + breathe * hh * .012 * (1 - my / hh) * np.sin(t * 2.6 + off)
        if rub:
            ar = np.exp(-((mx - 330) / 190) ** 2 - ((my - 600) / 110) ** 2) * (1 - ss(690, 730, my))
            mx = mx + rub * ar * 26 * np.sin(t * 2 * np.pi * 1.6)
        if k in ("gback", "dreach", "dfull", "raavi", "rgive"):
            mx = mx + 5 * ss(.45 * hh, .9 * hh, my) * (1 - ss(.9 * hh, hh, my)) * np.sin(t * 2.2 + my / 90)
        if k == "gcoat":
            pass
    if live and not k.startswith(("w_", "sil_")):      # zinda jism: haath, sar, saans, taangein (har kirdar, har scene)
        base = k0.split("_")[0]
        spk = 1. if cur_spk is not None and SPK.get(base) == cur_spk else 0.
        en = live * (1 + 1.4 * spk + .8 * ang)
        u_, v_ = mx / ww, my / hh
        ph = t * 2 * np.pi
        if r:          # kamar tak: kandhe aur haath neeche ke hisse mein
            sh = ss(.62, .78, v_)
            for sd, p0 in ((-1, 0.), (1, 1.7)):
                reg = sh * ss(.18, .02, (u_ - .5) * sd * -1 + .32 - .32) if 0 else sh * (ss(.55, .85, u_) if sd > 0 else ss(.45, .15, u_))
                mx = mx + reg * hh * (.006 + .016 * spk) * en * np.sin(ph * (.55 + .5 * spk) + p0 + off)
                my = my + reg * hh * (.004 + .012 * spk) * en * np.sin(ph * (.55 + .5 * spk) * 1.3 + p0 + off + .6)
            my = my - ss(.55, .75, v_) * hh * .004 * np.sin(ph * .38 + off)          # saans: seena upar neeche
        else:          # poora jism
            hd = 1 - ss(.08, .24, v_)
            mx = mx + hd * hh * .005 * en * np.sin(ph * .21 + off)                     # sar halka jhoolta
            my = my - ss(.22, .3, v_) * (1 - ss(.45, .55, v_)) * hh * .005 * np.sin(ph * .4 + off)   # saans
            arm = ss(.24, .34, v_) * (1 - ss(.62, .72, v_))
            for sd, p0 in ((-1, 0.), (1, 1.9)):
                side = ss(.62, .8, u_) if sd > 0 else ss(.38, .2, u_)
                q = arm * side * ss(.24, .6, v_)                                         # kohni se haath tak zyada
                mx = mx + q * hh * (.005 + .014 * spk) * en * np.sin(ph * (.45 + .55 * spk) + p0 + off)
                my = my + q * hh * (.003 + .009 * spk) * en * np.sin(ph * (.45 + .55 * spk) * 1.4 + p0 + off)
            hip = ss(.45, .6, v_) * (1 - ss(.86, .97, v_))                              # wazan badalna, pair farsh par
            mx = mx + hip * hh * .006 * live * np.sin(ph * .17 + off + 1.)
        if fear:          # darr: kaanpna, pair saakit
            q = (1 - ss(.85, .97, v_)) * fear * hh * .0018
            mx = mx + q * np.sin(t * 61 + off); my = my + q * .6 * np.sin(t * 53 + off)
    if turn and r and "ey" in r:      # sar ka halka murna (3/4): chehre ke nuqoosh nazar ki taraf khiskein, kinara wahi
        fcx = (r["ey"][0][0] + r["ey"][1][0]) / 2; fcy = (r["ey"][0][1] + r["chin"]) / 2
        rx_, ry_ = r["jaw"] * 1.35, (r["chin"] - r["ey"][0][1]) * 1.25 + 40
        dd = ((mx - fcx) / rx_) ** 2 + ((my - fcy) / ry_) ** 2
        wq = np.clip(1 - dd, 0, 1) ** 1.6
        mx = mx - turn * .16 * r["jaw"] * wq
    if k0 in LOOK:
        g_ = look if look is not None else mo.gaze(t, off, nerv)
        mx, my = mo.lookwarp(mx, my, LOOK[k0], g_, .62)
    if sad and r and "ey" in r:
        q = r["d"] / 44
        my = my - sad * 17 * q * (np.exp(-((mx - r["m"][0]) ** 2 + (my - r["m"][1]) ** 2) / (30 * q) ** 2) + np.exp(-((mx - r["m"][4]) ** 2 + (my - r["m"][5]) ** 2) / (30 * q) ** 2))
        for j, (ex, ey_) in enumerate(r["ey"]):
            bx = ex + (46 if j == 0 else -46) * q
            my = my + max(sad, 0) * 15 * q * np.exp(-((mx - bx) / (34 * q)) ** 2 - ((my - (ey_ - 78 * q)) / (26 * q)) ** 2)
    if r and "ey" in r and (smile or fear or ang):      # jazba: honth ke kone, bhaven (synctoon jaisa, code se)
        q = r["d"] / 44
        G2 = lambda cx_, cy_, sx, sy: np.exp(-((mx - cx_) / sx) ** 2 - ((my - cy_) / sy) ** 2)
        if smile:
            cs = G2(r["m"][0], r["m"][1], 26 * q, 22 * q) + G2(r["m"][4], r["m"][5], 26 * q, 22 * q)
            my = my + smile * 13 * q * cs
            mx = mx + smile * 5 * q * (G2(r["m"][0], r["m"][1], 26 * q, 22 * q) - G2(r["m"][4], r["m"][5], 26 * q, 22 * q))
        for j, (ex, ey_) in enumerate(r["ey"]):
            sgn = 1 if j == 0 else -1
            bi = G2(ex + sgn * 40 * q, ey_ - 74 * q, 30 * q, 24 * q)       # andar wala sira
            bo = G2(ex - sgn * 34 * q, ey_ - 70 * q, 34 * q, 24 * q)       # bahar wala sira
            my = my + fear * 16 * q * (bi + .75 * bo) - ang * 14 * q * bi + ang * 4 * q * bo
        if fear:      # honth thore khule, dabe hue kone
            my = my - fear * 6 * q * (G2(r["m"][0], r["m"][1], 22 * q, 18 * q) + G2(r["m"][4], r["m"][5], 22 * q, 18 * q))
        if ang:
            my = my - ang * 6 * q * (G2(r["m"][0], r["m"][1], 22 * q, 18 * q) + G2(r["m"][4], r["m"][5], 22 * q, 18 * q))
    gap = None
    if r:
        if mouth is None:
            if blank: mouth = 0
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
        col[...] = (28, 18, 54, 255) if k not in ("ammib",) else (16, 9, 20, 255)
        if k not in ("ammib",):
            col[(np.abs(uu) < .78) & (rel < .28)] = (214, 228, 236, 255)
            col[(((mx - ccx) / (hw * .6)) ** 2 + ((rel - 1.05) / .42) ** 2) < 1] = (74, 68, 150, 255)
        o = col * g + o * (1 - g)
    if clip is not None:
        yc = vt(0, clip)[1]
        o *= (1 - ss(yc - 6, yc + 2, yy[sl]))[..., None]
    f[sl] = o[..., :3] * np.float32(light) * al + f[sl] * (1 - o[..., 3:] / 255 * al)
    if red and k in RED:
        ey = RED[k]
        gp = .11 * (abs(ey[0][0] - ey[-1][0]) or 90)
        for ex, ey_ in ey:
            q = -1 if fl else 1
            X_, Y_ = cx0 + q * (ex - ww / 2) * s0, by0 + (ey_ - hh) * s0
            f = glow(f, X_, Y_, gp * s0, (35, 25, 235), .8 * red)
            f = glow(f, X_, Y_, .26 * gp * s0, (185, 175, 255), 1.1 * red)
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


def shot(t0, bg, c0, c1=None, ch=(), g=(1, 1, 1), blur=0, fx=(), foc=None, split=True, ease=True, post=None, pre=None, hard=False):
    SH.append(dict(t=t0, bg=bg, c0=c0, c1=c1 or c0, ch=list(ch), g=g, blur=blur, fx=dict(fx) if not isinstance(fx, dict) else fx, foc=foc, split=split, ease=ease, post=post, pre=pre, hard=hard))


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
        if o["k"] in GAIT and "gr" not in o and o["k"] in mo.WK:
            kd, rt = GAIT[o["k"]]
            dx = abs(o["x"][1] - o["x"][0]) if isinstance(o["x"], tuple) else 0
            o["gr"] = rt or dx / max(.1, S["end"] - S["t"]) / (mo.STRIDE[kd] * Lp(o["h"], .5)) or .8
        if "cyc" in o:
            b_, n_, per_ = o.pop("cyc"); o["k"] = f"{b_}_{int((t + o.get('off', 0)) / per_) % n_ + 1}"
        k, x, y, h = o.pop("k"), Lp(o.pop("x"), e), Lp(o.pop("y"), e), Lp(o.pop("h"), e)
        for q in ("tilt", "al", "rot", "mouth", "red", "look", "mp", "smile", "fear", "ang", "sad", "turn"):
            if isinstance(o.get(q), tuple):
                o[q] = lerp(np.float32(o[q][0]), np.float32(o[q][1]), e) if q == "look" else lerp(*o[q], e)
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


# ################ KAHANI KE SHOTS
exec(open('shots.py', encoding='utf-8').read())
SH.sort(key=lambda s: s['t'])

for j, s in enumerate(SH):
    s["end"] = SH[j + 1]["t"] if j + 1 < len(SH) else D["dur"]
    s["end"] = max(s["end"], s["t"] + .05)
TS = [s["t"] for s in SH]



def render(j, t, i):
    S = SH[j]
    L_ = S["end"] - S["t"]
    n = max(1, int(np.ceil(L_ / 5.0))) if (S["split"] or L_ > 9) else 1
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
        Z = (1.3, 1.12, 1.45)[(k - 1) % 3] * (1 + .04 * q)
        ox = (0, 90, -70)[(k - 1) % 3]
        V[:] = [Z, fx_, fy_, W / 2 + ox, H * .46]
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
            A = render(max(0, j - 1), t, i) if p < .51 else np.zeros((H, W, 3), np.float32)
            B = render(j, t, i) if p > .49 else np.zeros((H, W, 3), np.float32)
            f = X.lights_out(A, B, p, *o) if kd == "lights_out" else X.ink(A, B, p)
            break
    if f is None:
        j = max(0, bisect.bisect_right(TS, t) - 1)
        f = render(j, t, i)
        c = TS[j]
        if j > 0 and t - c < .35 and not any(abs(c - v[0]) < .3 for v in SCARE) and not any(a - .1 <= c <= b + .1 for a, b in BLK) and not SH[j].get("hard"):
            f = lerp(render(j - 1, t, i), f, ss(0, .35, t - c))
    f = mo.tense(f, t, SCARE)
    for q in [v[0] for v in SCARE]:
        if 0 < q - t < 1.6:
            f = X.dread(f, q - t)
    for q, v in SCARE:
        if 0 <= t - q < .9:
            f = X.scare(f, t - q, v, int(q))
    for a, b in BLK:
        if a <= t < b:
            f = f * 0
    if t - SEG[0] < .3:
        f = f * max(0, t - SEG[0]) / .3
    if t > SEG[1] - 1.2:
        f = f * max(0, (SEG[1] - t) / 1.2)
    f = post_all(f, t)
    g = np.random.default_rng(1).integers(0, 200, 2)
    f = 255 * (np.clip(f * VG, 0, 255) / 255) ** .84
    return f + GR[g[0]:g[0] + H, g[1]:g[1] + W]


COL = dict(R=(245, 240, 228), B=(150, 200, 245), G=(200, 170, 255), A=(190, 225, 200), M=(150, 215, 240), P=(90, 90, 235), Q=(90, 90, 235), Z=(90, 90, 235), Y=(90, 90, 235))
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
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-c:v", "libx264", "-threads", "1", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", f"seg{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b):
            p.stdin.write(full(i + I0).tobytes())
        p.stdin.close()
        sys.exit(p.wait())
