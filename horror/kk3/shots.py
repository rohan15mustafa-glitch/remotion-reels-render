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
SCARE = [(CUE["s0"], 1.), (CUE["s1"], .85), (CUE["s2"], .9), (CUE["s3"], .95), (CUE["s4"], 1.), (CUE["s5"], .85), (CUE["s6"], .9)]
BLK = [(CUE["s0"] + 1.4, CUE["title"]), (e_("4.15", .2), a_("4.16", -.1))]
G2 = (.55, .58, .7)
# ================================================================= 0 jhalak
G(0, "railblood", [("rzbreak", 960, 1000, 950, dict(light=TL))], P_(1.0), P_(1.12), g=(.5, .48, .52), blur=3, post=T1, split=False)
BG(CUE["snap"], "batblood", P_(1.0), P_(1.2), g=(.9, .88, .9), post=T2, split=False, hard=True)
G(a_("0.2", -1.5), "railblood", [("gburn", 960, 1100, 1250, dict(light=(.8, .75, .72)))], P_(1.0), P_(1.15), g=(.45, .43, .46), blur=4, post=T1, split=False)
BG(CUE["s0"], "k3shadow", P_(1.0), P_(1.2), post=redf(CUE["s0"]), split=False, hard=True)
S_(CUE["title"], None, post=txt(["KOYLA KHAAN", "PART 3: SAUDA"], (210, 225, 240), 150), split=False, hard=True)
# ================================================================= 1 Gallery Saat
tr("ink", a_("1.1", -.4))
BG(a_("1.1", -.4), "reglines", P_(1.1), P_(1.3), g=(.8, .78, .8), post=T2)
BG(w_("1.1", "woh", 1), "tapfing", P_(1.1), P_(1.3), g=(.8, .78, .8))
BG(w_("1.1", "aur", 1), "door7", P_(1.2), P_(1.4), g=(.6, .58, .6), post=T1)
BG(a_("1.2", -.1), "inside7b", P_(1.0), P_(1.15), g=(.9, .9, .95), post=B1)
G(w_("1.2", "sirf"), "inside7b", [("sphone", 960, 1050, 1100, dict(light=BL))], P_(1.0), P_(1.06), g=(.35, .37, .45), blur=6, post=B1)
F(a_("1.3", -.1), "rida", "inside7b", (1250, 1300), L=BL, g=G2, post=B1, nerv=.8)
BG(a_("1.4", -.1), "phonelow", P_(1.0), P_(1.2), post=txt(["12%"], (240, 230, 220), 80, .5, font=FONT))
F(w_("1.4", "baarah"), "saad", "inside7b", L=BL, g=G2, post=B1, nerv=1.)
BG(a_("1.5", -.1), "inside7b", P_(1.2, 1344, 800), P_(1.5, 1344, 800), g=(.8, .8, .9), post=blue(.5, .6, .25, .06))
G(w_("1.5", "har"), "inside7b", [("rwalk", (800, 1000), 1300, 560, dict(light=BL, bob=1, gal=.5)), ("swalk", (1050, 1250), 1300, 560, dict(light=BL, bob=1, gal=.5, off=.4))], P_(1.0), P_(1.05), g=(.6, .62, .75), post=B1, ease=False)
F(a_("1.6", -.1), "saad", "inside7b", L=BL, g=G2, post=B1, sad=.8, look=((-.8, 0), (-.8, 0)))
F(a_("1.7", -.1), "rida", "inside7b", (1250, 1300), L=BL, g=G2, post=B1, sad=.5)
F(a_("1.8", -.1), "rcount", "inside7b", (1200, 1260), L=BL, g=G2, post=B1)
BG(a_("1.9", -1.6), "inside7b", P_(1.3, 1500, 760), P_(1.4, 1500, 760), g=(.9, .9, 1.), post=blue(.5, .55, .3, .08))
G(CUE["s1"], "inside7b", [("sayapoint", 1150, 840, 760, dict(light=(.02, .02, .02)))], P_(1.1), P_(1.2), g=(1.1, 1.1, 1.2), post=blue(.5, .55, .35, .12), split=False)
F(a_("1.10", -.1), "sscared", "inside7b", (1200, 1260), L=BL, g=G2, post=B1)
F(a_("1.11", -.1), "rida", "inside7b", (1250, 1300), L=BL, g=G2, post=B1, look=((.5, .5), (.5, .5)))
# ================================================================= 2 haddiyan
tr("ink", a_("2.1", -.4))
BG(a_("2.1", -.4), "bones", WD, P_(1.25), g=(.95, .95, 1.), post=blue(.5, .5, .5, .2))
F(a_("2.2", -.1), "saad", "bones", L=BL, g=G2, post=B1, nerv=1.)
F(a_("2.3", -.1), "rida", "bones", (1300, 1380), L=BL, g=G2, post=B1)
BG(a_("2.4", -.1), "bones", P_(1.4, 1100, 900), P_(1.6, 1300, 900), g=(.95, .95, 1.), post=B1)
BG(w_("2.4", "ek", 1), "handbones", P_(1.0), P_(1.3), g=(.95, .95, 1.))
F(a_("2.5", -.1), "saad", "bones", L=BL, g=G2, post=B1, look=((0, .6), (0, .6)))
F(a_("2.6", -.1), "rida", "bones", (1300, 1380), L=BL, g=G2, post=B1, nerv=1.)
BG(a_("2.7", -.1), "tinbox", P_(1.0), P_(1.25), g=(.95, .95, 1.))
F(w_("2.7", "andar"), "rpages", "bones", (1200, 1260), L=BL, g=G2, post=B1)
F(a_("2.8", -.1), "rida", "bones", (1250, 1300), L=BL, g=G2, post=B1)
BG(a_("2.9", -.1), "regpage", P_(1.0), P_(1.2), g=(.75, .8, .95), post=B1)
BG(w_("2.9", "jabbar"), "inside7b", P_(1.3), P_(1.5), g=(.9, .8, .7), post=lant(.5, .5, .3, .1))
BG(a_("2.10", -.1), "bones", P_(1.5, 1344, 900), P_(1.8, 1344, 950), g=(.7, .7, .8), post=B1)
BG(w_("2.10", "us", 1), "eye", P_(1.2), P_(1.4), g=(.7, .7, .8))
F(a_("2.11", -.1), "saad", "bones", L=BL, g=G2, post=B1)
BG(a_("2.12", -.1), "handbones", P_(1.2), P_(1.5), g=(.8, .82, .95), post=B1)
BG(w_("2.12", "main", 1), "regpage", P_(1.3), P_(1.5), g=(.7, .75, .9), post=B1)
BG(a_("2.13", -.1), "bones", P_(1.6, 1344, 900), P_(1.9, 1344, 900), g=(.7, .7, .8), post=B1)
BG(CUE["k1"], "k1wrist", P_(1.0), P_(1.25), post=redf(CUE["k1"]), split=False, hard=True)
F(a_("2.14", -.1), "rpages", "bones", (1250, 1300), L=BL, g=G2, post=B1)
F(w_("2.14", "aur"), "rcry", "bones", (1250, 1300), L=BL, g=G2, post=B1)
F(a_("2.15", -.1), "sscared", "bones", (1200, 1260), L=BL, g=G2, post=B1)
F(a_("2.16", -.1), "rpages", "bones", (1250, 1300), L=BL, g=G2, post=B1)
BG(a_("2.17", -.1), "regpage", P_(1.3), P_(1.6), g=(.75, .8, .95), post=B1)
BG(a_("2.18", -.1), "inside7b", P_(1.0), P_(1.8, 1344, 700), g=(.8, .8, .9), post=blue(.5, .5, .25, .05))
BG(w_("2.18", "gaas", 1), "meter", P_(1.1), P_(1.3), g=(.9, .9, 1.))
F(a_("2.19", -.1), "saad", "bones", L=BL, g=G2, post=B1, nerv=1.)
G(a_("2.20", -.1), "bones", [("rflint", 960, 1050, 1100, dict(light=BL))], P_(1.0), P_(1.08), g=G2, blur=6, post=B1)
BG(a_("2.21", -.1), "inside7b", P_(1.4, 900, 760), P_(1.7, 900, 760), g=(.7, .7, .8), post=blue(.5, .5, .25, .05))
BG(a_("2.22", -.1), "chute", P_(1.0), P_(1.4), g=(.6, .6, .7), post=blue(.5, .7, .25, .05))
F(a_("2.23", -.1), "saad", "inside7b", L=BL, g=G2, post=B1, nerv=1.)
# ================================================================= 3 khana ghar
tr("ink", a_("3.1", -.4))
BG(a_("3.1", -.4), "chute", WD, P_(1.25, 1344, 900), g=(.8, .8, .9), post=B1)
BG(a_("3.2", -.1), "larder", P_(1.0), P_(1.15), g=(.85, .85, .95), post=blue(.5, .5, .4, .12))
BG(a_("3.3", -1.6), "larder", P_(1.3), P_(1.45), g=(.8, .8, .9), post=blue(.5, .5, .3, .08))
BG(CUE["s2"], "k2tied", P_(1.0), P_(1.2), post=redf(CUE["s2"], .3), split=False, hard=True)
BG(w_("3.3", "jaise"), "k2tied", P_(1.4, 1500, 700), P_(1.6, 1500, 700), g=(.95, .95, 1.))
F(a_("3.4", -.1), "rzhurt", "larder", (1250, 1300), L=BL, g=G2, post=B1)
F(a_("3.5", -.1), "rida", "larder", (1250, 1300), L=BL, g=G2, post=B1, nerv=1.)
BG(a_("3.6", -.1), "knot", P_(1.0), P_(1.25), g=(.95, .95, 1.))
F(w_("3.6", "yeh", 1), "saad", "larder", L=BL, g=G2, post=B1, nerv=1.)
F(a_("3.7", -.1), "rida", "larder", (1300, 1380), L=BL, g=G2, post=B1, look=((0, -.7), (0, -.7)), blank=1)
G(a_("3.8", -.1), "chute", [("blow", 960, 1150, 1300, dict(light=BL))], P_(1.0), P_(1.08), g=G2, blur=5, post=B1)
F(w_("3.8", "woh"), "baba", "larder", (1300, 1380), L=BL, g=G2, post=B1)
F(a_("3.9", -.1), "rangry", "larder", (1250, 1300), L=BL, g=G2, post=B1)
F(a_("3.10", -.1), "baba", "larder", (1300, 1380), L=BL, g=G2, post=B1)
F(a_("3.11", -.1), "saad", "larder", L=BL, g=G2, post=B1, nerv=1.)
F(a_("3.12", -.1), "bsad", "larder", (1250, 1300), L=BL, g=G2, post=B1)
F(w_("3.12", "aur"), "baba", "larder", (1350, 1450), L=BL, g=G2, post=B1, sad=.8)
BG(a_("3.13", -.1), "choke", P_(1.0), P_(1.25), g=(.95, .95, 1.), shake=(wd_ := w_("3.13", "tik"),))
G(a_("3.14", -.1), "larder", [("rangry", 960, 1050, 1150, dict(light=BL))], P_(1.0), P_(1.1), g=G2, blur=5, post=B1)
BG(CUE["spark"] - .4, "spark", P_(1.0), P_(1.4), g=(1., 1., 1.), split=False, hard=True)
BG(a_("3.16", -.1), "larder", P_(1.2), P_(1.3), g=(.6, .6, .7), post=B1)
F(w_("3.16", "magar"), "baba", "larder", (1300, 1380), L=(.75, .8, .95), g=G2, post=B1, nerv=1.)
F(a_("3.17", -.1), "baba", "larder", (1350, 1450), L=BL, g=G2, post=B1)
F(a_("3.18", -.1), "rida", "larder", (1500, 1600), L=BL, g=G2, post=B1, look=((0, 0), (0, 0)), blank=1)
G(a_("3.19", -.1), "chute", [("gcrawl", 960, 700, 800, dict(light=(.6, .62, .7)))], P_(1.0, 1344, 600), P_(1.1, 1344, 600), g=(.6, .6, .7), post=blue(.5, .4, .35, .1))
F(a_("3.20", -.1), "rzhurt", "larder", (1250, 1300), L=BL, g=G2, post=B1)
BG(a_("3.21", -.1), "knot", P_(1.2), P_(1.0), g=(.9, .9, 1.))
# ================================================================= 4 patriyan
tr("lights_out", a_("4.1", -.4), (W * .5, H * .5))
G(a_("4.1", -.4), "railblood", [("rzwalk", (300, 800), 1300, 600, dict(light=BL, bob=1, gal=.9)), ("swalk", (150, 650), 1300, 560, dict(light=BL, bob=1, gal=.9, off=.3)), ("rwalk", (450, 950), 1300, 560, dict(light=BL, bob=1, gal=.9, off=.6))], WD, P_(1.06), g=(.6, .62, .75), post=B1, split=False, ease=False)
BG(w_("4.1", "baba"), "chute", P_(1.3), P_(1.4), g=(.5, .5, .6), post=B1)
BG(a_("4.2", -.1), "railblood", P_(1.3, 1344, 900), P_(1.6, 1500, 950), g=(.85, .85, .95), post=B1)
F(a_("4.3", -.1), "rzhurt", "railblood", (1250, 1300), L=BL, g=G2, post=B1)
F(a_("4.4", -.1), "rida", "railblood", (1250, 1300), L=BL, g=G2, post=B1)
BG(a_("4.5", -.1), "wall", P_(1.2), P_(1.4), g=(.7, .7, .8), post=B1)
BG(a_("4.6", -1.6), "railblood", P_(1.5, 1600, 760), P_(1.7, 1700, 760), g=(.6, .6, .7), post=blue(.6, .5, .25, .05))
G(CUE["s3"], "railblood", [("gburn", 1250, 1150, 1100, dict(light=(.75, .75, .85)))], P_(1.0), P_(1.12), g=(.6, .62, .72), post=B1, split=False, hard=True)
F(a_("4.7", -.1), "sscared", "railblood", (1200, 1260), L=BL, g=G2, post=B1, nerv=1.)
G(a_("4.8", -.1), "railblood", [("baba", 650, 1150, 1250, dict(light=(.5, .55, .65))), ("gburn", 1350, 1150, 1250, dict(light=(.7, .7, .8)))], P_(1.0), P_(1.05), g=G2, blur=5, post=B1)
F(a_("4.9", -.1), "rzhurt", "railblood", (1250, 1300), L=BL, g=G2, post=B1)
F(a_("4.10", -.1), "saad", "railblood", L=BL, g=G2, post=B1, sad=.8)
F(a_("4.11", -.1), "raza", "railblood", L=BL, g=G2, post=B1, sad=.6)
G(w_("4.11", "ab"), "railblood", [("rzlast", 960, 1000, 1050, dict(light=BL))], P_(1.0), P_(1.1), g=G2, blur=4, post=B1)
G(a_("4.12", -.1), "railblood", [("rzlast", 960, 1050, 1150, dict(light=BL))], P_(1.0), P_(1.08), g=G2, blur=4, post=B1)
G(w_("4.12", "magar"), "railblood", [("rzbreak", 960, 1000, 1000, dict(light=BL))], P_(1.0), P_(1.12), g=G2, blur=3, post=B1, split=False)
BG(CUE["snap2"], "batblood", P_(1.0), P_(1.2), g=(.9, .9, 1.), split=False, hard=True)
G(e_("4.13", -.6), "railblood", [("gburn", 960, 1100, 1250, dict(light=(.7, .7, .8)))], P_(1.0), P_(1.1), g=(.5, .5, .6), blur=4, post=B1, split=False)
BG(CUE["s4"], "k3shadow", P_(1.0), P_(1.2), post=redf(CUE["s4"]), split=False, hard=True)
BG(a_("4.15", -.1), "k3wall", P_(1.0), P_(1.3), post=redf(a_("4.15"), .3))
BG(a_("4.16", -.1), "batblood", P_(1.3), P_(1.0), g=(.85, .85, .95), post=B1)
F(a_("4.17", -.1), "rkneel", "railblood", (1100, 1150), L=BL, g=G2, post=B1)
F(a_("4.17", .4), "saad", "railblood", L=BL, g=G2, post=B1, sad=1.)
BG(a_("4.18", -.1), "scratch", P_(1.0), P_(1.3), g=(.85, .85, .95))
G(a_("4.19", -.1), "railblood", [("blow", 960, 1150, 1300, dict(light=(.4, .43, .5)))], P_(1.0), P_(1.05), g=(.3, .3, .35), blur=6, post=blue(.5, .4, .3, .05))
F(a_("4.20", -.1), "rangry", "railblood", (1250, 1300), L=BL, g=G2, post=B1)
BG(a_("4.21", -.1), "railblood", P_(1.0), P_(1.15), g=(.55, .55, .65), post=B1)
F(a_("4.22", -.1), "sbat", "railblood", (1200, 1260), L=BL, g=G2, post=B1)
F(a_("4.23", -.1), "rida", "railblood", (1300, 1380), L=BL, g=G2, post=B1)
# ================================================================= 5 gaari
tr("ink", a_("5.1", -.4))
BG(a_("5.1", -.4), "cartslope", WD, P_(1.2), g=(.85, .85, .95), post=B1)
F(w_("5.1", "to", 0), "rflint", "cartslope", (1200, 1260), L=BL, g=G2, post=B1)
F(a_("5.2", -.1), "saad", "cartslope", L=BL, g=G2, post=B1)
F(a_("5.3", -.1), "rida", "cartslope", (1250, 1300), L=BL, g=G2, post=B1)
BG(CUE["k3"] - .3, "k4palm", P_(1.0), P_(1.25), post=redf(CUE["k3"], .25))
F(a_("5.5", -.1), "sscared", "cartslope", (1200, 1260), L=BL, g=G2, post=B1)
F(a_("5.6", -.1), "rida", "cartslope", (1300, 1380), L=BL, g=G2, post=B1)
BG(a_("5.7", -.1), "cartslope", P_(1.3, 1344, 1000), P_(1.4, 1344, 1050), g=(.7, .7, .8), post=B1)
BG(w_("5.7", "saad"), "phonelow", P_(1.1), P_(1.3), post=txt(["6%"], (80, 80, 240), 80, .5, font=FONT))
BG(a_("5.8", -1.6), "cartslope", P_(1.5, 1344, 1100), P_(1.7, 1344, 1100), g=(.6, .6, .7), post=blue(.5, .7, .25, .05))
BG(CUE["s5"], "glick", P_(1.0), P_(1.25), split=False, hard=True)
F(a_("5.9", -.1), "rida", "cartslope", (1450, 1550), L=BL, g=G2, post=B1)
BG(CUE["cart"], "cartcrash", P_(1.0), P_(1.3), g=(1., 1., 1.), rumble=8., split=False, hard=True)
BG(a_("5.11", -.1), "rockarm", P_(1.2), P_(1.0), g=(.8, .8, .85), rumble=4., post=dust)
F(a_("5.12", -.1), "sscared", "cartslope", (1200, 1260), L=BL, g=G2, post=ch_(B1, dust))
BG(a_("5.13", -.1), "rockarm", P_(1.0), P_(1.25), g=(.9, .9, .95), post=dust)
G(w_("5.13", "rida"), "cartslope", [("rida", 700, 1100, 1250, dict(light=(.75, .8, .9))), ("saad", 1300, 1100, 1250, dict(light=(.75, .8, .9)))], P_(1.0), P_(1.06), g=(.5, .5, .6), blur=5, post=B1)
F(a_("5.14", -.1), "rida", "cartslope", (1250, 1300), L=(.8, .85, .95), g=G2, post=B1, sad=.6)
F(a_("5.15", -.1), "saad", "cartslope", L=(.8, .85, .95), g=G2, post=B1)
BG(a_("5.16", -.1), "rockarm", P_(1.3), P_(1.5), g=(.85, .85, .9))
BG(w_("5.16", "ungli"), "rockfinger", P_(1.0), P_(1.3), g=(.9, .9, .95), split=False)
F(a_("5.17", -.1), "rida", "cartslope", (1300, 1380), L=BL, g=G2, post=B1, nerv=1.)
BG(a_("5.18", -.1), "hand", P_(1.0), P_(1.2), g=(.75, .8, .95), post=B1)
BG(CUE["s6"], "choke", P_(1.0), P_(1.2), g=(.9, .9, 1.), split=False, hard=True)
F(w_("5.19", "chalees"), "baba", "cartslope", (1300, 1380), L=BL, g=G2, post=B1)
BG(a_("5.20", -.1), "rockarm", P_(1.0), P_(1.2), g=(.8, .8, .85), rumble=2.)
G(w_("5.20", "jaise"), "cartslope", [("gcrawl", 960, 900, 900, dict(light=(.7, .72, .8)))], P_(1.0), P_(1.1), g=(.5, .5, .6), blur=4, post=B1)
F(a_("5.21", -.1), "sbat", "cartslope", (1200, 1260), L=BL, g=G2, post=B1)
BG(a_("5.22", -.1), "hand", P_(1.2), P_(1.4), g=(.8, .82, .95), post=B1, shake=(w_("5.22", "bat"),))
BG(w_("5.22", "lekin"), "sdrag", P_(1.0), P_(1.2), g=(.95, .95, 1.))
G(a_("5.23", -.1), "cartslope", [("sground", 960, 950, 760, dict(light=BL))], P_(1.0), P_(1.1), g=G2, blur=4, post=B1)
BG(a_("5.24", -.1), "slip", P_(1.0), P_(1.3), g=(.95, .95, 1.))
BG(a_("5.25", -.1), "sdrag", P_(1.2), P_(1.6, 900, 700), g=(.8, .8, .9))
BG(w_("5.25", "neeche"), "chute", P_(1.0), P_(1.5), g=(.5, .5, .6), post=blue(.5, .7, .25, .05))
G(a_("5.26", -.1), "cartslope", [("rkneel", 960, 900, 760, dict(light=BL))], P_(1.0), P_(1.12), g=G2, blur=3, post=B1)
BG(a_("5.27", -.1), "inside7", P_(1.0), P_(1.2), g=(.25, .25, .3))
F(w_("5.27", "aur", 1), "rcry", "inside7", (1250, 1300), L=(.3, .32, .38), g=(.15, .15, .18))
F(a_("5.28", -.1), "baba", "inside7", (1500, 1600), L=(.3, .32, .38), g=(.12, .12, .15))
F(a_("5.29", -.1), "rida", "inside7", (1250, 1300), L=(.35, .37, .44), g=(.15, .15, .18), nerv=1.)
F(a_("5.30", -.1), "baba", "inside7", (1350, 1450), L=(.3, .32, .38), g=(.12, .12, .15))
BG(a_("5.31", -.1), "flintdark", P_(1.0), P_(1.25), g=(1., 1., 1.))
F(a_("5.32", -.1), "rflint", "inside7", (1250, 1300), L=(.4, .38, .4), g=(.12, .12, .15))
# ================================================================= 6 aakhir
tr("lights_out", a_("6.1", -.4), (W * .5, H * .5))
BG(a_("6.1", -.4), "flintdark", P_(1.3), P_(1.6), g=(.7, .7, .7), post=txt(["SAAD KO BACHAYEGI?"], (200, 200, 220), 100, .2))
BG(w_("6.1", "aur"), "hand", P_(1.2), P_(1.4), g=(.4, .4, .45))
S_(a_("6.2", -.1), None, post=txt(["AAKHRI HISSA", "AAKHRI SAANS"], (200, 210, 230), 130), split=False)
BG(CUE["eye"], "eye", P_(1.6), P_(1.0), g=(1., 1., 1.), split=False)
S_(a_("6.3", -.1), None, post=txt(["KOYLA KHAAN 4", "JALD"], (60, 120, 230), 140), split=False)


def post_all(f, t):
    return f
