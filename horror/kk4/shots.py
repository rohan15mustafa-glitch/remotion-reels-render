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
BL = (.55, .7, 1.)            # phone ki neeli roshni
def blue(x=.5, y=.6, r=.3, dark=.1):
    t_ = torch(x, y, r, dark)
    return lambda f, t, p, i: t_(f, t, p, i) * np.float32((1.1, .85, .7))
B1 = blue()
FG = (.75, .85, .65)          # gaas ki dhundh, hara peela
def fog_(x=.5, y=.55, r=.45, dark=.15):
    t_ = torch(x, y, r, dark)
    return lambda f, t, p, i: t_(f, t, p, i) * np.float32((.85, 1., .95))
F1 = fog_()
DK = (.25, .26, .3)
SCARE = [(CUE["s0"], .9), (CUE["s1"], .85), (CUE["s2"] + 2., 1.), (CUE["s3"], .85), (CUE["s4"], .8), (CUE["s5"], 1.), (CUE["s6"], 1.), (CUE["s7"], .5)]
BLK = [(CUE["s0"], CUE["title"]), (a_("6.6", -1.9), a_("6.6", -.05))]
GF = (.5, .58, .48)
G2 = (.55, .58, .7)
# ================================================================= 0 jhalak
BG(0, "fogend", P_(1.0), P_(1.2), g=(.8, .9, .75), post=F1)
G(w_("0.1", "rida"), "fogend", [("rfinal", 960, 1150, 1300, dict(light=(.85, .9, .8)))], P_(1.0), P_(1.08), g=GF, blur=5, post=F1)
G(w_("0.1", "aur"), "fogend", [("gscream", 960, 1050, 1000, dict(light=(.8, .85, .75)))], P_(1.0), P_(1.2), g=GF, blur=4, post=F1)
F(a_("0.2", -.1), "baba", "fogend", (1400, 1500), L=(.6, .65, .6), g=(.3, .35, .3), post=F1)
BG(a_("0.3", -1.4), "thumb", P_(1.0), P_(1.4), g=(.9, .9, .9), split=False)
S_(CUE["title"], None, post=txt(["KOYLA KHAAN", "PART 4: AAKHRI SAANS"], (210, 225, 240), 150), split=False, hard=True)
# ================================================================= 1 andhera
tr("ink", a_("1.1", -.4))
BG(a_("1.1", -.4), "bones", P_(1.0), P_(1.2), g=(.7, .75, .9), post=B1)
BG(w_("1.1", "baba"), "handbones", P_(1.0), P_(1.2), g=(.8, .82, .95))
BG(w_("1.1", "raza"), "slip", P_(1.0), P_(1.2), g=(.85, .85, .95))
F(a_("1.2", -.1), "rcry", "inside7", (1250, 1300), L=(.3, .32, .38), g=(.12, .12, .15))
F(a_("1.3", -.1), "rida", "inside7", (1250, 1300), L=(.35, .37, .44), g=(.14, .14, .17))
F(a_("1.4", -.1), "baba", "inside7", (1400, 1500), L=(.25, .26, .3), g=(.1, .1, .12))
F(a_("1.5", -.1), "rida", "inside7", (1300, 1380), L=(.38, .4, .46), g=(.14, .14, .17))
BG(a_("1.6", -.1), "inside7", P_(1.0), P_(1.3), g=(.3, .3, .35))
BG(a_("1.7", -.1), "phonefloor", P_(1.6), P_(1.2), g=(.9, .9, 1.))
F(a_("1.8", -.1), "rida", "inside7", (1250, 1300), L=(.4, .45, .55), g=(.15, .15, .18))
BG(a_("1.9", -.1), "wall", P_(1.3, 1344, 900), P_(1.5, 1344, 1000), g=(.5, .52, .6), post=ch_(B1, txt(["RAZA ----", "SAAD"], (60, 60, 180), 100, .55)))
F(a_("1.10", -.1), "rida", "wall", (1300, 1380), L=BL, g=G2, post=B1)
# ================================================================= 2 saya
BG(a_("2.1", -1.6), "phonefloor", P_(1.0), P_(1.1), g=(.9, .9, 1.))
G(CUE["s1"], "phonefloor", [("sayabend", 1100, 900, 800, dict(light=(.02, .02, .02)))], P_(1.0), P_(1.1), g=(1., 1., 1.1), post=blue(.5, .6, .4, .12), split=False)
F(a_("2.2", -.1), "rida", "phonefloor", (1250, 1300), L=BL, g=G2, post=B1)
BG(a_("2.3", -.1), "phone3", P_(1.0), P_(1.25), g=(1., 1., 1.))
# ================================================================= 3 khana ghar
tr("ink", a_("3.1", -.4))
BG(a_("3.1", -.4), "pole", WD, P_(1.2), g=(.85, .85, .95), post=B1)
G(w_("3.1", "aur"), "pole", [("gback", 960, 1050, 900, dict(light=(.6, .65, .78)))], P_(1.0), P_(1.08), g=G2, blur=4, post=B1)
BG(CUE["k1"] - .5, "jersey", P_(1.0), P_(1.25), post=redf(CUE["k1"], .25))
G(a_("3.3", -.1), "pole", [("sscared", 960, 1100, 1250, dict(light=BL))], P_(1.0), P_(1.06), g=G2, blur=6, post=B1)
F(a_("3.4", -.1), "rwound", "pole", (1200, 1260), L=BL, g=G2, post=B1)
F(a_("3.5", -.1), "rida", "pole", (1300, 1380), L=BL, g=G2, post=B1, blank=1)
F(a_("3.6", -.1), "sscared", "pole", (1200, 1260), L=BL, g=G2, post=B1)
BG(a_("3.7", -.1), "sparkback", P_(1.0), P_(1.25), g=(.95, .95, 1.))
G(CUE["s2"] - .2, "pole", [("gturn", 960, 1050, 1000, dict(light=(.65, .7, .8)))], P_(1.0), P_(1.15), g=G2, blur=4, post=B1)
BG(CUE["s2"] + 2., "geyeflick", P_(1.0), P_(1.3), split=False, hard=True)
G(CUE["k2"], "pole", [("rwound", 960, 1100, 1250, dict(light=BL))], P_(1.0), P_(1.15), g=G2, blur=4, post=ch_(B1, redf(CUE["k2"])), split=False, shake=(CUE["k2"] + .3,))
G(a_("3.10", -.1), "pole", [("rwound", 960, 1100, 1200, dict(light=BL))], P_(1.0), P_(1.08), g=G2, blur=5, post=B1, shake=(a_("3.10"),))
G(a_("3.11", -.1), "pole", [("gscream", 960, 1000, 950, dict(light=(.7, .72, .82)))], P_(1.0), P_(1.2), g=G2, blur=4, post=B1)
F(w_("3.11", "itni"), "rwound", "pole", (1250, 1300), L=BL, g=G2, post=B1)
F(a_("3.12", -.1), "saad", "pole", L=BL, g=G2, post=B1, nerv=1.)
BG(a_("3.13", -.1), "geyeflick", P_(1.0), P_(1.4), g=(1., 1., 1.))
BG(a_("3.14", -.1), "knotcut", P_(1.0), P_(1.25), g=(.95, .95, 1.))
F(a_("3.15", -.1), "rida", "pole", (1300, 1380), L=BL, g=G2, post=B1, nerv=1.)
# ================================================================= 4 gallery
tr("ink", a_("4.1", -.4))
G(a_("4.1", -.4), "inside7b", [("rwalk", (300, 1100), 1300, 560, dict(light=BL, bob=1, gal=1.6)), ("swalk", (150, 950), 1300, 560, dict(light=BL, bob=1, gal=1.6, off=.3)), ("gcrawl", (-300, 500), 1320, 420, dict(light=(.6, .62, .72)))], WD, P_(1.05), g=(.7, .72, .85), post=B1, split=False, ease=False)
BG(w_("4.1", "do"), "phonelow", P_(1.1), P_(1.3), post=txt(["2%"], (80, 80, 240), 80, .5, font=FONT))
F(a_("4.2", -.1), "saad", "inside7b", L=BL, g=G2, post=B1, nerv=1.)
F(a_("4.3", -.1), "rida", "inside7b", (1250, 1300), L=BL, g=G2, post=B1, nerv=1.)
BG(a_("4.4", -.1), "bones", P_(1.0), P_(1.25), g=(.85, .85, .95), post=B1)
BG(w_("4.4", "aur", 1), "threshold", P_(1.0), P_(1.25), g=(.85, .95, .8), post=F1)
BG(a_("4.5", -1.6), "threshold", P_(1.3), P_(1.4), g=(.75, .85, .7), post=F1)
G(CUE["s3"], "threshold", [("gstand", 960, 1100, 1100, dict(light=(.7, .8, .7)))], P_(1.0), P_(1.12), g=(.6, .7, .58), blur=3, post=F1, split=False, hard=True)
F(a_("4.6", -.1), "scough", "fogend", (1200, 1260), L=FG, g=GF, post=F1)
F(a_("4.7", -.1), "rida", "fogend", (1300, 1380), L=FG, g=GF, post=F1)
G(a_("4.8", -.1), "fogend", [("scough", 960, 900, 760, dict(light=FG))], P_(1.0), P_(1.08), g=GF, blur=4, post=F1)
F(a_("4.9", -.1), "saad", "fogend", L=FG, g=GF, post=F1, sad=.7)
F(a_("4.10", -.1), "rwound", "fogend", (1200, 1260), L=FG, g=GF, post=F1)
F(a_("4.11", -.1), "saad", "fogend", L=FG, g=GF, post=F1, nerv=1.)
F(a_("4.12", -.1), "rida", "fogend", (1500, 1600), L=FG, g=(.35, .4, .33), post=F1, blank=1)
BG(a_("4.13", -.1), "threshold", P_(1.2), P_(1.5, 1344, 900), g=(.6, .7, .58), post=F1)
# ================================================================= 5 Baba
tr("ink", a_("5.1", -.4))
G(a_("5.1", -.4), "bones", [("bwalk", (300, 800), 1300, 600, dict(light=(.6, .65, .75), bob=1, gal=.6)), ("gstand", 1450, 1300, 640, dict(light=(.6, .65, .75)))], WD, P_(1.06), g=(.7, .72, .85), post=B1, split=False, ease=False)
F(a_("5.2", -.1), "rida", "threshold", (1300, 1380), L=FG, g=GF, post=F1)
F(a_("5.3", -.1), "baba", "bones", (1300, 1380), L=BL, g=G2, post=B1)
BG(a_("5.4", -.1), "bonelift", P_(1.0), P_(1.25), g=(.95, .95, 1.))
BG(a_("5.5", -.1), "gdrool", P_(1.0), P_(1.3), g=(1., 1., 1.))
F(a_("5.6", -.1), "baba", "bones", (1300, 1380), L=BL, g=G2, post=B1)
F(a_("5.7", -.1), "rwound", "threshold", (1250, 1300), L=FG, g=GF, post=F1)
F(a_("5.8", -.1), "baba", "bones", (1350, 1450), L=BL, g=G2, post=B1)
BG(w_("5.8", "jis"), "bonelift", P_(1.2), P_(1.4), g=(.9, .9, 1.))
BG(a_("5.9", -.1), "geyeflick", P_(1.4), P_(1.1), g=(1., 1., 1.))
G(w_("5.9", "ek"), "bones", [("bbones", 700, 1150, 1250, dict(light=BL)), ("gstand", 1350, 1150, 1250, dict(light=(.65, .7, .8)))], P_(1.0), P_(1.05), g=G2, blur=5, post=B1)
F(a_("5.10", -.1), "saad", "threshold", L=FG, g=GF, post=F1, nerv=1.)
G(a_("5.11", -.1), "bones", [("bback", 960, 1250, 1350, dict(light=BL))], P_(1.0), P_(1.06), g=G2, blur=6, post=B1)
F(a_("5.12", -.1), "rida", "threshold", (1250, 1300), L=FG, g=GF, post=F1, look=((.8, 0), (.8, 0)))
F(a_("5.13", -.1), "baba", "bones", (1300, 1380), L=BL, g=G2, post=B1, sad=.5)
F(w_("5.13", "darwaza"), "bsad", "bones", (1250, 1300), L=BL, g=G2, post=B1)
F(a_("5.14", -.1), "rcry", "threshold", (1250, 1300), L=FG, g=GF, post=F1)
F(a_("5.15", -.1), "baba", "bones", (1450, 1550), L=BL, g=G2, post=B1, sad=.8)
G(a_("5.16", -.1), "fogend", [("bbones", (700, 1300), 1300, 700, dict(light=FG, bob=1, gal=.5))], P_(1.0), P_(1.05), g=GF, post=F1, split=False, ease=False)
BG(a_("5.17", -.1), "shoulder", P_(1.0), P_(1.25), g=(.95, 1., .95))
F(a_("5.18", -.1), "baba", "fogend", (1300, 1380), L=FG, g=GF, post=F1, sad=.6)
F(a_("5.19", -.1), "saad", "fogend", L=FG, g=GF, post=F1, sad=1.)
BG(a_("5.20", -.1), "fogend", P_(1.0), P_(1.3), g=(.75, .85, .7), post=F1)
BG(CUE["s4"], "gfoot", P_(1.0), P_(1.25), g=(1., 1., 1.), split=False, hard=True)
BG(a_("5.22", -.1), "gpass", P_(1.0), P_(1.2), g=(.95, 1., .95))
F(a_("5.23", -.1), "rida", "fogend", (1300, 1380), L=FG, g=GF, post=F1, nerv=1.)
G(a_("5.24", -.1), "inside7b", [("rwalk", (300, 1000), 1300, 560, dict(light=BL, bob=1, gal=1.4)), ("swalk", (150, 800), 1300, 560, dict(light=BL, bob=1, gal=1.4, off=.3))], WD, P_(1.06), g=(.7, .72, .85), post=B1, split=False, ease=False)
G(w_("5.24", "saad"), "inside7b", [("sground", 960, 950, 760, dict(light=BL))], P_(1.0), P_(1.1), g=G2, blur=4, post=B1)
F(a_("5.25", -.1), "rida", "inside7b", (1300, 1380), L=BL, g=G2, post=B1, nerv=1.)
BG(a_("5.26", -.1), "silspread", P_(1.0), P_(1.25), g=(.95, 1., .95))
BG(CUE["s5"], "k2tear", P_(1.0), P_(1.2), post=redf(CUE["s5"]), split=False, hard=True)
BG(a_("5.28", -.1), "bchoke", P_(1.0), P_(1.2), post=redf(a_("5.28"), .3))
F(a_("5.29", -.1), "baba", "fogend", (1500, 1600), L=(.9, .8, .75), g=(.35, .4, .33), post=F1, shake=(a_("5.29"),))
G(a_("5.30", -.1), "door7", [("rwalk", (300, 1000), 1300, 600, dict(light=BL, bob=1, gal=1.4)), ("swalk", (150, 800), 1300, 600, dict(light=BL, bob=1, gal=1.4, off=.3))], WD, P_(1.06), g=(.6, .62, .75), post=B1, split=False, ease=False)
# ================================================================= 6 aag
G(a_("6.1", -.1), "door7", [("rfinal", 960, 1150, 1300, dict(light=BL))], P_(1.0), P_(1.08), g=G2, blur=5, post=B1)
BG(w_("6.1", "andhere"), "fogend", P_(1.4), P_(1.6), g=(.65, .75, .6), post=F1)
BG(a_("6.2", -.1), "bchoke", P_(1.3), P_(1.5), g=(.8, .85, .8))
BG(a_("6.3", -.1), "silspread", P_(1.4), P_(1.6), g=(.85, .9, .85))
F(a_("6.4", -.1), "rfinal", "door7", (1250, 1300), L=(.95, .8, .6), g=G2, post=B1)
BG(a_("6.5", -.1), "fogend", P_(1.5), P_(1.7), g=(.6, .7, .55), post=F1)
BG(CUE["strike"] - .3, "thumb", P_(1.2), P_(1.5), g=(1., 1., 1.), split=False, hard=True)
BG(wd6 := w_("6.6", "darwaza"), "door7", P_(1.2), P_(1.3), g=(.7, .65, .6), shake=(w_("6.6", "band"),), split=False)
BG(a_("6.7", -.1), "inside7b", P_(1.3), P_(1.5), g=(.5, .55, .5), split=False)
BG(CUE["s6"], "firewave", P_(1.0), P_(1.3), g=(1.1, 1.05, 1.), rumble=10., split=False, hard=True)
BG(CUE["k4"], "k3burn", P_(1.0), P_(1.25), post=redf(CUE["k4"], .2), rumble=3.)
BG(w_("6.8", "phir"), "k3burn", P_(1.3, 1344, 600), P_(1.6, 1344, 600), g=(1., .95, .9), rumble=2.)
BG(a_("6.9", -.1), "humaneye", P_(1.0), P_(1.4), g=(1., 1., 1.))
BG(a_("6.10", -.1), "bfire", P_(1.0), P_(1.25), g=(1., 1., 1.))
BG(a_("6.11", -.1), "doorsmoke", P_(1.0), P_(1.15), g=(.9, .85, .8), rumble=7., post=dust)
G(w_("6.11", "rida"), "doorsmoke", [("rkneel", 700, 900, 700, dict(light=(.8, .7, .6))), ("scough", 1250, 900, 700, dict(light=(.8, .7, .6)))], P_(1.0), P_(1.06), g=(.55, .5, .45), blur=4, rumble=4., post=dust)
F(a_("6.12", -.1), "saad", "doorsmoke", L=(.85, .75, .65), g=(.5, .45, .4), post=dust, nerv=1.)
BG(a_("6.13", -.1), "doorsmoke", P_(1.3), P_(1.6), g=(.7, .65, .6))
BG(CUE["lasttik"] - .1, "doorsmoke", P_(1.6), P_(1.7), g=(.65, .6, .55), split=False)
BG(a_("6.15", -.1), "doorsmoke", P_(1.2), P_(1.0), g=(.75, .7, .65), post=dust)
F(a_("6.16", -.1), "rcry", "doorsmoke", (1250, 1300), L=(.85, .75, .65), g=(.5, .45, .4))
# ================================================================= 7 bahar
tr("ink", a_("7.1", -.4))
BG(a_("7.1", -.4), "ceillight", P_(1.0, 1344, 900), P_(1.3, 1344, 500), g=(1., 1., 1.), post=dust)
F(a_("7.2", -.1), "saad", "ceillight", L=(1.05, 1., .9), g=(.75, .72, .68), look=((0, -.8), (0, -.8)))
BG(a_("7.3", -.1), "ladder", P_(1.0, 1344, 1000), P_(1.3, 1344, 500), g=(1., 1., 1.))
G(a_("7.4", -.1), "ladder", [("saad", 960, 1100, 1250, dict(light=(1., .95, .88)))], P_(1.0), P_(1.06), g=(.8, .78, .75), blur=5)
BG(a_("7.5", -.1), "sunrise", WD, P_(1.2, 1344, 700), g=(1.05, 1.02, 1.))
BG(w_("7.5", "pahar"), "sunrise", P_(1.3, 1100, 650), P_(1.5, 1100, 600), g=(1.05, 1.02, 1.))
F(a_("7.6", -.1), "saad", "sunrise", L=(1.05, 1., .92), g=(.85, .83, .8), sad=.8)
F(a_("7.7", -.1), "rida", "sunrise", (1250, 1300), L=(1.05, 1., .92), g=(.85, .83, .8), sad=.4)
# ================================================================= 8 gate
tr("ink", a_("8.1", -.4))
BG(a_("8.1", -.4), "gatejeep", WD, P_(1.15), g=(1., 1., 1.))
BG(CUE["s7"], "burnhand", P_(1.0), P_(1.25), g=(1., 1., 1.), split=False)
F(a_("8.3", -.1), "saad", "gatejeep", L=(1., 1., 1.), g=(.8, .8, .8))
BG(a_("8.4", -.1), "burnpaper", P_(1.0), P_(1.25), g=(1., 1., 1.))
F(a_("8.5", -.1), "rpages", "gatejeep", (1200, 1260), L=(1., 1., 1.), g=(.8, .8, .8))
F(w_("8.5", "ilyas"), "rida", "gatejeep", (1300, 1380), L=(1., 1., 1.), g=(.8, .8, .8), sad=.8)
F(a_("8.6", -.1), "saad", "gatejeep", L=(1., 1., 1.), g=(.8, .8, .8), look=((.6, 0), (.6, 0)))
F(a_("8.7", -.1), "rida", "gatejeep", (1300, 1380), L=(1., 1., 1.), g=(.8, .8, .8), sad=.5)
BG(a_("8.8", -.1), "jeep", P_(1.0), P_(1.12), g=(.95, .95, .95))
F(a_("8.9", -.1), "saad", "jeep", L=(1., 1., 1.), g=(.85, .85, .85), sad=.5)
BG(a_("8.10", -.1), "memcard", P_(1.0), P_(1.3), g=(1., 1., 1.))
# ================================================================= 9 kamra
tr("lights_out", a_("9.1", -.4), (W * .5, H * .4))
BG(a_("9.1", -.4), "bedroom", WD, P_(1.2), g=(.85, .9, 1.))
G(w_("9.1", "magar"), "bedroom", [("rbed", 960, 1000, 1000, dict(light=(.7, .78, .95)))], P_(1.0), P_(1.08), g=(.55, .6, .7), blur=4)
BG(a_("9.2", -.1), "clock", P_(1.0), P_(1.3), g=(.95, .95, 1.))
F(a_("9.3", -.1), "rida", "bedroom", (1300, 1380), L=(.7, .78, .95), g=(.5, .55, .65), look=((0, -.4), (0, -.4)))
S_(a_("9.4", -.1), None, post=txt(["KOYLA KHAAN", "THE END"], (200, 210, 230), 150), split=False)


def post_all(f, t):
    return f
