# Koyla Khaan Part 2 shots
from PIL import ImageFont as _IF
TR = []
BRK = []
WD = (1344, 756, 2688)
P_ = lambda z=1.15, x=1344, y=756: (x, y, 2688 / z)
DAY, CAVE, WARM = (1., 1., 1.), (.62, .6, .64), (.95, .86, .74)
TL = (1., .9, .76)          # torch ki roshni kirdar par
G0 = (.72, .7, .74)


def ch_(post, *more):
    fs = [q for q in (post, *more) if q]
    if not fs:
        return None
    def q(f, t, p, i):
        for g in fs:
            f = g(f, t, p, i)
        return f
    return q


def torch(x=.5, y=.55, r=.34, dark=.18, fl=()):
    """andhera, bas torch ka gol daira. x,y,r screen ke hisse"""
    def q(f, t, p, i):
        d = np.exp(-(((xx - x * W) / (r * W)) ** 2 + ((yy - y * H) / (r * W * .8)) ** 2))
        v = 1.
        for u in fl:
            if 0 <= t - u < .5:
                v = min(v, .15 + .85 * ss(.08, .45, t - u) * (1 if (t - u) % .12 > .05 else .3))
        return f * ((dark + (1 - dark) * d) * v)[..., None] * (1 + .03 * np.sin(t * 17))
    return q


_FT = {}


def txt(lines, col=(235, 235, 235), size=96, y=.5, font=IMPACT, shake=0, fade=(0, 9e9)):
    def q(f, t, p, i):
        im = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1])
        dr = ImageDraw.Draw(im)
        k = (font, size)
        if k not in _FT:
            _FT[k] = ImageFont.truetype(font, size)
        a = min(1, max(0, (t - SH_T(t)) / .4))
        n = len(lines)
        for j, s in enumerate(lines):
            sz = size if j == 0 else int(size * .55)
            k2 = (font, sz)
            if k2 not in _FT:
                _FT[k2] = ImageFont.truetype(font, sz)
            yy_ = H * y + (j - (n - 1) / 2) * size * .95
            dx = shake * np.sin(t * 40 + j)
            dr.text((W / 2 + dx + 4, yy_ + 4), s, font=_FT[k2], fill=(0, 0, 0), anchor="mm")
            dr.text((W / 2 + dx, yy_), s, font=_FT[k2], fill=tuple(int(c * a) for c in col[::-1]), anchor="mm")
        return np.array(im)[..., ::-1].astype(np.float32)
    return q


def SH_T(t):
    return SH[max(0, bisect.bisect_right(TS, t) - 1)]["t"]


def nv(f, t, p, i):
    u = f.clip(0, 255).astype(np.uint8).copy()
    if t % 1 < .6:
        cv2.circle(u, (120, 70), 15, (40, 40, 225), -1, cv2.LINE_AA)
    cv2.putText(u, "REC", (150, 84), cv2.FONT_HERSHEY_DUPLEX, 1.2, (200, 255, 200), 2, cv2.LINE_AA)
    cv2.putText(u, "NIGHT", (1650, 84), cv2.FONT_HERSHEY_DUPLEX, 1.1, (200, 255, 200), 2, cv2.LINE_AA)
    return u.astype(np.float32) * (.93 + .07 * ((yy // 3) % 2))[..., None]


def cam_rec(f, t, p, i):
    u = f.clip(0, 255).astype(np.uint8).copy()
    if t % 1 < .6:
        cv2.circle(u, (120, 70), 15, (40, 40, 225), -1, cv2.LINE_AA)
    cv2.putText(u, "REC", (150, 84), cv2.FONT_HERSHEY_DUPLEX, 1.2, (235, 235, 235), 2, cv2.LINE_AA)
    for x, y_, a, b in ((60, 40, 1, 1), (1860, 40, -1, 1), (60, 776, 1, -1), (1860, 776, -1, -1)):
        cv2.line(u, (x, y_), (x + 60 * a, y_), (220, 220, 220), 3)
        cv2.line(u, (x, y_), (x, y_ + 60 * b), (220, 220, 220), 3)
    return u.astype(np.float32)


def redf(t0, a=.5):
    def q(f, t, p, i):
        v = a * np.exp(-max(0, t - t0) * 3) if t >= t0 else 0
        return f * (1 - v * .3) + np.float32((10, 10, 180)) * v * .5
    return q


def dust(f, t, p, i):
    return mo.motes(f, t, 30, a=.25)


def tr(kind, t, *o):
    TR.append((t - X.DUR[kind] / 2, kind, *o))


def S_(t0, bg, c0=WD, c1=None, ch=(), g=G0, post=None, **o):
    fx = {q: o.pop(q) for q in ("fog", "lamp", "dim", "rumble", "shake", "amp", "fogb", "fcol") if q in o}
    shot(t0, bg, c0, c1 or P_(1.1, c0[0], c0[1]), ch, g=g, post=post, fx=fx, **o)


def F(t0, k, bg, h=(1150, 1220), x=960, L=TL, g=(.45, .43, .46), post=None, by=1100, blur=8, **o):
    """chehra qareeb se, peeche dhundla manzar"""
    kw = {q: o.pop(q) for q in ("split", "foc", "rumble", "shake", "hard", "dim") if q in o}
    S_(t0, bg, (1344, 760, 1700), (1390, 760, 1560), [B_(k, x, by, h, light=L, **o)], g=g, blur=blur, post=post, **kw)


def _fy(y, h):
    if h <= 800:
        return tuple(_fy(v, h) for v in y) if isinstance(y, tuple) else (760 + (y - 1250) * .5 if y > 1150 else y)
    return y


def G(t0, bg, chs, c0=WD, c1=None, g=G0, post=None, blur=0, **o):
    S_(t0, bg, c0, c1, [B_(k, x, _fy(y, max(h) if isinstance(h, tuple) else h), h, **q) for k, x, y, h, q in chs], g=g, post=post, blur=blur, **o)


def BG(t0, bg, c0=WD, c1=None, g=(1, 1, 1), post=None, **o):
    S_(t0, bg, c0, c1, (), g=g, post=post, **o)



LT = (1., .82, .6)           # lalten ki garam roshni
def lant(x=.5, y=.55, r=.42, dark=.2):
    return torch(x, y, r, dark)
T1 = torch(.5, .55, .4, .22)
T2 = torch(.5, .5, .5, .3)
L1 = lant()
SCARE = [(CUE["s0"], 1.), (CUE["s1"], .85), (CUE["s2"], .85), (CUE["s3"], 1.), (CUE["s4"], .8), (CUE["s5"], 1.)]
BLK = [(CUE["s0"] + 1.6, CUE["title"]), (a_("7.1", -.1), a_("7.1", 2.5))]
# ================================================================= 0 jhalak
G(0, "restroom", [("rzsleep", 960, 790, 430, dict(light=LT))], WD, P_(1.15), g=(.7, .62, .55), post=L1)
G(w_("0.1", "aur"), "restroom", [("gceil", 960, 700, 900, dict(light=(.7, .66, .62)))], P_(1.0, 1344, 500), P_(1.15, 1344, 500), g=(.55, .5, .45), post=lant(.5, .4, .4, .15))
BG(CUE["s0"], "k1bite", P_(1.0), P_(1.25), post=redf(CUE["s0"]), split=False, hard=True)
F(a_("0.3", -.05), "rida", "restroom", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1, nerv=1., hard=True)
S_(CUE["title"], None, post=txt(["KOYLA KHAAN", "PART 2: GALLERY SAAT"], (210, 225, 240), 150), split=False, hard=True)
# ================================================================= 1 deewar
tr("ink", a_("1.1", -.4))
BG(a_("1.1", -.4), "crack", P_(1.0), P_(1.2), g=(.8, .78, .8), post=T1)
BG(w_("1.1", "pinjre"), "vent", P_(1.1), P_(1.3), g=(.8, .78, .8), post=T1)
BG(w_("1.1", "aur"), "wall", P_(1.0), P_(1.3, 1344, 900), g=(.85, .82, .85), post=ch_(T1, txt(["SAAD   RIDA   RAZA"], (60, 60, 190), 110, .58)))
BG(a_("1.2", -.1), "handdust", P_(1.0), P_(1.25), g=(.95, .92, .95), post=T2)
F(a_("1.3", -.1), "rida", "wall", (1250, 1300), post=T1, look=((.7, 0), (.7, 0)))
F(a_("1.4", -.1), "baba", "wall", (1300, 1380), post=T1)
F(a_("1.5", -.1), "baba", "wall", (1350, 1450), g=(.35, .33, .36), post=T1, look=((-.6, 0), (-.6, 0)))
BG(w_("1.5", "taake"), "wall", P_(1.4, 1100, 700), P_(1.4, 1600, 700), g=(.85, .82, .85), post=T1, ease=False)
BG(a_("1.6", -.1), "wall", P_(1.2, 1344, 650), P_(1.5, 1344, 1000), g=(.85, .82, .85), post=T1)
F(w_("1.6", "har"), "rcount", "wall", (1200, 1260), post=T1)
F(a_("1.7", -.1), "saad", "wall", post=T1, nerv=1., sad=.6)
F(a_("1.8", -.1), "raza", "wall", post=T1, nerv=1.)
G(w_("1.8", "bas"), "wall", [("rzswing", 960, 1000, 950, dict(light=TL))], P_(1.0), P_(1.1), g=(.45, .43, .46), blur=4, post=T2)
BG(a_("1.9", -.1), "wall", P_(1.0), P_(1.15), g=(.8, .78, .8), post=T1, shake=tuple(CUE["thak"]))
BG(a_("1.10", -1.6), "crack", P_(1.6, 1344, 700), P_(1.9, 1344, 700), g=(.6, .58, .6), post=torch(.5, .5, .25, .08))
BG(CUE["s1"], "eye", P_(1.2), P_(1.5), split=False, hard=True)
G(a_("1.11", -.1), "wall", [("bpoint", 960, 1000, 1050, dict(light=TL))], P_(1.0), P_(1.1), g=(.4, .38, .42), blur=5, post=T1)
# ================================================================= 2 dhalaan
tr("ink", a_("2.1", -.4))
BG(a_("2.1", -.4), "stairs", WD, P_(1.2, 1344, 900), g=(.85, .82, .85), post=T1)
G(w_("2.1", "har"), "stairs", [("swalk", (900, 1100), 1300, 700, dict(light=TL, bob=1, gal=.6))], P_(1.0), P_(1.05), g=(.6, .58, .62), post=T1, ease=False)
F(a_("2.2", -.1), "rida", "stairs", (1250, 1300), post=T1, look=((0, .5), (0, .5)))
F(a_("2.3", -.1), "saad", "stairs", post=T1, sad=.5)
G(a_("2.4", -.1), "stairs", [("bback", 960, 1250, 1350, dict(light=TL))], P_(1.0), P_(1.06), g=(.4, .38, .42), blur=6, post=T1)
# ================================================================= 3 almaari
tr("ink", a_("3.1", -.4))
BG(a_("3.1", -.4), "cupboard", WD, P_(1.2), g=(.85, .82, .85), post=T1)
G(w_("3.1", "baba"), "cupboard", [("bpoint", 960, 1000, 1050, dict(light=TL))], P_(1.0), P_(1.06), g=(.45, .43, .46), blur=6, post=T1)
F(a_("3.2", -.1), "rzscared", "cupboard", (1200, 1260), post=T1)
F(w_("3.2", "aag"), "raza", "cupboard", post=T1, nerv=1.)
F(a_("3.3", -.1), "baba", "cupboard", (1300, 1380), post=T1)
BG(CUE["spark"][0] - .3, "flint", P_(1.0), P_(1.2), split=False)
BG(a_("3.4", -.1), "lantern", P_(1.0), P_(1.25), g=(1.05, 1., .95), post=lant(.5, .5, .5, .3))
G(w_("3.4", "aur"), "cupboard", [("rida", 960, 1050, 1150, dict(light=LT))], P_(1.0), P_(1.06), g=(.6, .52, .45), blur=6, post=L1)
F(a_("3.5", -.1), "saad", "cupboard", L=LT, g=(.55, .48, .42), post=L1)
# ================================================================= 4 lambi gallery
tr("ink", a_("4.1", -.4))
BG(a_("4.1", -.4), "gallery", WD, P_(1.2), g=(.9, .85, .8), post=L1)
G(w_("4.1", "aur"), "gallery", [("slantern", 960, 1050, 1100, dict(light=LT))], P_(1.0), P_(1.08), g=(.6, .52, .45), blur=5, post=L1)
F(a_("4.2", -.1), "rida", "gallery", (1250, 1300), L=LT, g=(.5, .44, .38), post=L1)
BG(w_("4.2", "itni"), "handprint", P_(1.0), P_(1.25), g=(.95, .9, .85))
G(a_("4.3", -.1), "gallery", [("bback", 960, 1250, 1350, dict(light=LT))], P_(1.0), P_(1.06), g=(.5, .44, .38), blur=6, post=L1)
F(a_("4.4", -.1), "rida", "gallery", (1300, 1380), L=LT, g=(.45, .4, .35), post=L1, look=((.7, 0), (.7, 0)))
BG(w_("4.4", "matlab"), "handprint", P_(1.2), P_(1.5), g=(.85, .8, .75), post=L1)
BG(a_("4.5", -1.6), "lantern", P_(1.3), P_(1.5), g=(.9, .85, .8), post=lant(.5, .5, .4, .2))
G(CUE["s2"], "gallery", [("sayabend", 1300, 900, 760, dict(light=(.02, .02, .02)))], P_(1.1), P_(1.2), g=(.95, .9, .85), post=lant(.45, .55, .35, .15), split=False)
F(a_("4.6", -.1), "rzscared", "gallery", (1200, 1260), L=LT, g=(.4, .35, .3), post=L1)
F(w_("4.6", "nahi", 1), "raza", "gallery", L=LT, g=(.4, .35, .3), post=L1, nerv=1., blank=1)
F(a_("4.7", -.1), "baba", "gallery", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1)
# ================================================================= 5 aaram ghar
tr("ink", a_("5.1", -.4))
BG(a_("5.1", -.4), "restroom", WD, P_(1.15), g=(.95, .88, .8), post=L1)
BG(w_("5.1", "calendar"), "calendar", P_(1.0), P_(1.3), g=(1., .95, .9), post=txt(["NOVEMBER 1986"], (40, 40, 40), 70, .15))
F(a_("5.2", -.1), "saad", "restroom", L=LT, g=(.55, .48, .42), post=L1)
BG(a_("5.3", -.1), "camscreen", P_(1.3), P_(1.4), g=(.5, .5, .5), post=txt(["3 NOVEMBER"], (240, 220, 200), 110, .5, font=FONT))
F(w_("5.3", "aaj"), "rida", "restroom", (1250, 1300), L=LT, g=(.5, .44, .38), post=L1, nerv=1.)
F(a_("5.4", -.1), "rida", "restroom", (1300, 1380), L=LT, g=(.45, .4, .35), post=L1, look=((.7, 0), (.7, 0)), blank=1)
F(w_("5.4", "rida"), "btired", "restroom", (1300, 1380), L=LT, g=(.45, .4, .35), post=L1)
F(a_("5.5", -.1), "raza", "restroom", L=LT, g=(.5, .44, .38), post=L1, sad=.8)
F(a_("5.6", -.1), "rida", "restroom", (1250, 1300), L=LT, g=(.5, .44, .38), post=L1)
BG(a_("5.7", -.1), "restroom", P_(1.2, 1344, 900), P_(1.3, 1344, 900), g=(.9, .82, .75), post=L1)
G(w_("5.7", "baba"), "restroom", [("bback", 960, 1250, 1350, dict(light=LT))], P_(1.0), P_(1.06), g=(.5, .44, .38), blur=6, post=L1)
G(w_("5.7", "aur"), "restroom", [("rzsleep", 960, 800, 520, dict(light=LT))], P_(1.0), P_(1.08), g=(.55, .48, .42), blur=5, post=L1)
F(a_("5.8", -.1), "saad", "restroom", L=LT, g=(.5, .44, .38), post=L1, sad=.5)
F(a_("5.9", -.1), "rida", "restroom", (1250, 1300), L=LT, g=(.5, .44, .38), post=L1)
F(a_("5.10", -.1), "rida", "restroom", (1300, 1380), L=LT, g=(.45, .4, .35), post=L1, look=((0, -.8), (0, -.8)), blank=1)
BG(w_("5.10", "wahan"), "restroom", P_(1.4, 1344, 450), P_(1.7, 1344, 400), g=(.6, .55, .5), post=lant(.5, .9, .4, .1))
G(a_("5.11", -1.6), "restroom", [("gceil", 960, 650, 900, dict(light=(.5, .47, .44)))], P_(1.0, 1344, 450), P_(1.1, 1344, 450), g=(.5, .45, .4), post=lant(.5, .8, .45, .1))
G(w_("5.11", "us"), "restroom", [("gceil", 960, 800, 1200, dict(light=(.6, .56, .52)))], P_(1.0, 1344, 450), P_(1.12, 1344, 450), g=(.5, .45, .4), post=lant(.5, .7, .45, .12))
F(a_("5.12", -.1), "rida", "restroom", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1, nerv=1.)
G(a_("5.13", -.1), "restroom", [("rzsleep", 960, 820, 640, dict(light=LT))], P_(1.0), P_(1.12), g=(.4, .35, .3), blur=5, post=L1)
BG(CUE["s3"], "k1bite", P_(1.0), P_(1.2), post=redf(CUE["s3"]), split=False, hard=True)
BG(w_("5.15", "khoon"), "k1wall", P_(1.0), P_(1.3), post=redf(w_("5.15", "khoon"), .3))
G(a_("5.16", -.1), "restroom", [("rzhurt", 960, 1100, 1200, dict(light=LT))], P_(1.0), P_(1.1), g=(.5, .44, .38), blur=5, post=L1, shake=(a_("5.16", .1),))
F(a_("5.17", -.1), "rida", "restroom", (1300, 1380), L=LT, g=(.45, .4, .35), post=L1, nerv=1.)
BG(a_("5.18", -.1), "k2lantern", P_(1.0), P_(1.25), split=False, shake=(w_("5.18", "sheesha"),))
BG(CUE["k2"], "k2burn", P_(1.0), P_(1.3), post=redf(CUE["k2"], .3), rumble=3.)
G(w_("5.19", "aur", 1), "restroom", [("gburn", 960, 1100, 1250, dict(light=(1., .85, .7)))], P_(1.0), P_(1.1), g=(.6, .5, .42), blur=4, post=L1, rumble=4.)
BG(a_("5.20", -.1), "restroom", P_(1.3, 1344, 450), P_(1.1, 1344, 450), g=(.85, .75, .65), post=L1)
F(a_("5.21", -.1), "slantern", "restroom", (1200, 1260), L=LT, g=(.5, .44, .38), post=L1)
F(w_("5.21", "dekha"), "saad", "restroom", L=LT, g=(.5, .44, .38), post=L1, nerv=1.)
G(a_("5.22", -.1), "restroom", [("baba", 960, 1150, 1300, dict(light=(.45, .4, .36)))], P_(1.0), P_(1.06), g=(.35, .3, .27), blur=6, post=lant(.5, .4, .35, .1))
F(a_("5.23", -.1), "rangry", "restroom", (1250, 1300), L=LT, g=(.45, .4, .35), post=L1)
F(w_("5.23", "woh"), "rida", "restroom", (1300, 1380), L=LT, g=(.45, .4, .35), post=L1, nerv=1.)
F(a_("5.24", -.1), "baba", "restroom", (1300, 1400), L=LT, g=(.35, .3, .27), post=L1)
F(a_("5.25", -.1), "rida", "restroom", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1, look=((.7, 0), (.7, 0)), blank=1)
F(w_("5.25", "magar"), "btired", "restroom", (1300, 1380), L=LT, g=(.35, .3, .27), post=L1)
F(a_("5.26", -.1), "rzhurt", "restroom", (1200, 1260), L=LT, g=(.45, .4, .35), post=L1)
BG(a_("5.27", -.1), "k3tie", P_(1.0), P_(1.25), post=redf(a_("5.27"), .25))
G(w_("5.27", "rida"), "restroom", [("rzhurt", 960, 1100, 1200, dict(light=LT))], P_(1.0), P_(1.06), g=(.5, .44, .38), blur=6, post=L1)
F(a_("5.28", -.1), "rida", "restroom", (1250, 1300), L=LT, g=(.5, .44, .38), post=L1, sad=.5)
F(a_("5.29", -.1), "rzhurt", "restroom", (1250, 1300), L=LT, g=(.45, .4, .35), post=L1)
F(w_("5.29", "bas"), "raza", "restroom", L=LT, g=(.45, .4, .35), post=L1, sad=1.)
G(a_("5.30", -.1), "restroom", [("rzhurt", 960, 1100, 1250, dict(light=(.8, .66, .5)))], P_(1.0), P_(1.1), g=(.35, .3, .27), blur=6, post=lant(.5, .5, .35, .1))
BG(a_("5.31", -.1), "restroom", P_(1.3, 1000, 1000), P_(1.5, 1000, 1000), g=(.9, .82, .75), post=L1)
BG(w_("5.31", "us", 1), "regcover", P_(1.0), P_(1.25), g=(1., .95, .9))
F(a_("5.32", -.1), "sreg", "restroom", (1200, 1260), L=LT, g=(.5, .44, .38), post=L1)
F(a_("5.33", -.1), "rida", "restroom", (1250, 1300), L=LT, g=(.5, .44, .38), post=L1, look=((-.6, .4), (-.6, .4)))
BG(a_("5.34", -.1), "reglines", P_(1.0), P_(1.3), g=(1., .95, .9))
F(a_("5.35", -.1), "saad", "restroom", L=LT, g=(.45, .4, .35), post=L1, nerv=1.)
BG(w_("5.35", "ilyas", 1), "reglines", P_(1.4, 1700, 1000), P_(1.8, 1700, 1050), g=(1., .95, .9), shake=(CUE["ilyas"],))
G(a_("5.36", -.1), "restroom", [("bback", 960, 1250, 1350, dict(light=LT))], P_(1.0), P_(1.08), g=(.4, .35, .3), blur=6, post=L1)
F(a_("5.37", -.1), "rida", "restroom", (1300, 1380), L=LT, g=(.45, .4, .35), post=L1, look=((.7, 0), (.7, 0)))
F(a_("5.38", -.1), "baba", "restroom", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1)
BG(w_("5.38", "aadha"), "hand", P_(1.1), P_(1.3), g=(.95, .85, .75))
F(a_("5.39", -.1), "saad", "restroom", L=LT, g=(.45, .4, .35), post=L1, sad=.6)
F(a_("5.40", -.1), "btired", "restroom", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1)
F(w_("5.40", "bina"), "baba", "restroom", (1350, 1450), L=LT, g=(.35, .3, .27), post=L1, sad=.7)
BG(a_("5.41", -.1), "restroom", P_(1.15), P_(1.25), g=(.75, .68, .6), post=lant(.5, .55, .35, .12))
F(a_("5.42", -.1), "rida", "restroom", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1, nerv=1.)
F(a_("5.43", -.1), "baba", "restroom", (1550, 1650), L=LT, g=(.3, .26, .24), post=lant(.5, .45, .3, .08))
BG(a_("5.44", -.1), "reglines", P_(1.2), P_(1.5), g=(.9, .85, .8), post=L1)
BG(w_("5.44", "woh"), "handprint", P_(1.0), P_(1.2), g=(.9, .85, .8), post=L1)
F(a_("5.45", -.1), "saad", "restroom", L=LT, g=(.45, .4, .35), post=L1, look=((.7, 0), (.7, 0)))
F(a_("5.46", -.1), "baba", "restroom", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1)
BG(a_("5.47", -.1), "regpage", P_(1.0), P_(1.3), g=(1., .95, .9))
F(a_("5.48", -.1), "rpage", "restroom", (1250, 1300), L=LT, g=(.45, .4, .35), post=L1)
F(a_("5.49", -.1), "rida", "restroom", (1300, 1380), L=LT, g=(.4, .35, .3), post=L1, look=((.7, 0), (.7, 0)), blank=1)
# ================================================================= 6 darwaza
tr("lights_out", a_("6.1", -.4), (W * .5, H * .5))
G(a_("6.1", -.4), "door7", [("rzwalk", (300, 800), 1300, 560, dict(light=LT, bob=1, gal=.6)), ("swalk", (500, 1000), 1300, 540, dict(light=LT, bob=1, gal=.6, off=.4))], WD, P_(1.08), g=(.8, .78, .8), post=L1, split=False, ease=False)
BG(w_("6.1", "us"), "door7", P_(1.4, 1344, 700), P_(1.6, 1344, 700), g=(.9, .85, .85), post=ch_(L1, txt(["GALLERY 7", "GAAS - KHATRA"], (30, 30, 190), 120, .45)))
BG(a_("6.2", -.1), "meter", P_(1.0), P_(1.25), g=(1., .97, .95))
F(a_("6.3", -.1), "slantern", "door7", (1200, 1260), L=LT, g=(.5, .45, .42), post=L1)
F(a_("6.4", -.1), "baba", "door7", (1300, 1380), L=LT, g=(.45, .4, .38), post=L1)
BG(w_("6.4", "aur"), "lantern", P_(1.2), P_(1.4), g=(.9, .85, .8), post=L1)
F(a_("6.5", -.1), "rzhurt", "door7", (1200, 1260), L=LT, g=(.45, .4, .38), post=L1)
F(w_("6.5", "baba"), "raza", "door7", L=LT, g=(.45, .4, .38), post=L1, nerv=1.)
F(a_("6.6", -.1), "baba", "door7", (1300, 1380), L=LT, g=(.45, .4, .38), post=L1)
BG(a_("6.7", -.1), "latch", P_(1.0), P_(1.25), g=(.95, .9, .88), post=L1)
F(a_("6.8", -.1), "rida", "door7", (1300, 1380), L=LT, g=(.4, .36, .34), post=L1, nerv=1.)
BG(a_("6.9", -1.6), "door7", P_(1.5, 600, 800), P_(1.8, 500, 800), g=(.5, .48, .48), post=lant(.7, .5, .3, .05))
BG(CUE["s4"], "tapfing", P_(1.0), P_(1.3), split=False, hard=True)
F(a_("6.10", -.1), "sscared", "door7", (1200, 1260), L=LT, g=(.4, .36, .34), post=L1, nerv=1.)
BG(a_("6.11", -.1), "latch", P_(1.2), P_(1.4), g=(.85, .8, .78), post=L1)
BG(w_("6.11", "aur", 1), "tapfing", P_(1.2), P_(1.5), g=(.9, .88, .88))
F(a_("6.12", -.1), "rangry", "door7", (1250, 1300), L=LT, g=(.45, .4, .38), post=L1)
F(w_("6.12", "aap", 2), "rida", "door7", (1300, 1380), L=LT, g=(.45, .4, .38), post=L1)
F(a_("6.13", -.1), "baba", "door7", (1350, 1450), L=LT, g=(.35, .32, .3), post=L1)
BG(a_("6.14", -.1), "regpage", P_(1.2), P_(1.5), g=(.85, .8, .75), post=L1)
F(a_("6.15", -.1), "rpage", "door7", (1250, 1300), L=LT, g=(.45, .4, .38), post=L1)
F(w_("6.15", "teen"), "rida", "door7", (1300, 1380), L=LT, g=(.45, .4, .38), post=L1)
F(a_("6.16", -.1), "btired", "door7", (1300, 1380), L=LT, g=(.4, .36, .34), post=L1)
F(w_("6.16", "thakan"), "btired", "door7", (1500, 1600), L=LT, g=(.35, .32, .3), post=L1)
G(a_("6.17", -.1), "door7", [("rzlast", 960, 1000, 1000, dict(light=LT))], P_(1.0), P_(1.08), g=(.45, .4, .38), blur=5, post=L1)
F(w_("6.17", "hamein", 1), "raza", "door7", L=LT, g=(.45, .4, .38), post=L1, nerv=1.)
F(a_("6.18", -.1), "baba", "door7", (1300, 1380), L=LT, g=(.4, .36, .34), post=L1)
BG(a_("6.19", -.1), "camscreen", P_(1.0), P_(1.25), g=(1., 1., 1.), post=cam_rec)
F(w_("6.19", "woh"), "saad", "door7", L=LT, g=(.4, .36, .34), post=L1, sad=1., blank=1)
BG(a_("6.20", -.1), "meter", P_(1.2), P_(1.6), g=(1., .95, .95), shake=(w_("6.20", "dhakka"),))
BG(w_("6.20", "kyunke"), "door7", P_(1.3, 1344, 760), P_(1.5, 1344, 760), g=(.8, .75, .75), post=L1, rumble=3.)
BG(a_("6.21", -1.6), "door7", P_(1.6, 1344, 760), P_(1.9, 1344, 760), g=(.7, .65, .65), post=lant(.5, .5, .3, .1))
BG(CUE["s5"], "doorgap", P_(1.0), P_(1.3), split=False, hard=True)
F(a_("6.22", -.1), "baba", "door7", (1300, 1380), L=LT, g=(.45, .4, .38), post=L1, rumble=2.)
F(a_("6.23", -.1), "rida", "door7", (1300, 1380), L=LT, g=(.45, .4, .38), post=L1, nerv=1.)
BG(a_("6.24", -.1), "gdoor", P_(1.0), P_(1.2), g=(.95, .9, .88))
G(w_("6.24", "lalten", 0), "door7", [("gburn", 960, 1100, 1300, dict(light=(.9, .8, .7)))], P_(1.0), P_(1.1), g=(.5, .45, .42), blur=4, post=L1)
F(a_("6.25", -.1), "slantern", "door7", (1200, 1260), L=LT, g=(.45, .4, .38), post=L1)
F(a_("6.26", -.1), "baba", "door7", (1300, 1380), L=LT, g=(.45, .4, .38), post=L1)
BG(a_("6.27", -.1), "gdoor", P_(1.2), P_(1.4), g=(.9, .85, .82))
G(w_("6.27", "aur"), "door7", [("rzlast", 960, 1000, 1050, dict(light=LT))], P_(1.0), P_(1.12), g=(.45, .4, .38), blur=4, post=L1)
F(a_("6.28", -.1), "rzhurt", "door7", (1250, 1300), L=LT, g=(.45, .4, .38), post=L1)
F(w_("6.28", "raza"), "raza", "door7", (1300, 1380), L=LT, g=(.45, .4, .38), post=L1, sad=1.)
F(a_("6.29", -.1), "rcry", "door7", (1250, 1300), L=LT, g=(.45, .4, .38), post=L1)
BG(a_("6.30", -.1), "door7", P_(1.2), P_(1.4), g=(.8, .75, .75), post=L1, shake=(CUE["door"],))
# ================================================================= 7 andar
BG(a_("7.1", 2.5), "inside7", P_(1.0), P_(1.2), g=(.5, .5, .5))
BG(w_("7.1", "phir", 1), "door7", P_(1.3, 1344, 700), P_(1.5, 1344, 700), g=(.25, .25, .25), shake=(w_("7.1", "bat"),))
F(a_("7.2", -.1), "sscared", "inside7", (1200, 1260), L=(.4, .42, .45), g=(.3, .3, .3))
BG(a_("7.3", -.1), "inside7", P_(1.2), P_(1.5), g=(.4, .4, .4))
BG(w_("7.3", "aur"), "door7", P_(1.6, 1344, 760), P_(1.9, 1344, 760), g=(.2, .2, .2))
F(a_("7.4", -.1), "rcry", "inside7", (1250, 1300), L=(.4, .42, .45), g=(.3, .3, .3))
# ================================================================= 8 aakhir
tr("lights_out", a_("8.1", -.4), (W * .5, H * .4))
BG(a_("8.1", -.4), "inside7", P_(1.1), P_(1.3), g=(.35, .35, .35), post=txt(["RAZA ZINDA HAI?"], (200, 200, 220), 110))
BG(w_("8.1", "kyunke"), "eye", P_(2.), P_(1.4), g=(.6, .6, .6))
S_(a_("8.2", -.1), None, post=txt(["AGLA HISSA", "SAUDA"], (200, 210, 230), 130), split=False)
S_(a_("8.3", -.1), None, post=txt(["KOYLA KHAAN 3", "JALD"], (60, 120, 230), 140), split=False)


def post_all(f, t):
    return f
