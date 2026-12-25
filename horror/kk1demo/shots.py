# Koyla Khaan Part 1: shot list. anim.py ise exec karta hai.
from PIL import ImageFont as _IF
SCARE = [(CUE["s0"], 1.), (CUE["s1"], .8), (CUE["s2"], .85), (CUE["s3"], 1.), (CUE["s4"], 1.), (CUE["s5"], .9), (CUE["s6"] + .9, 1.), (CUE["s7"], .85)]
BLK = [(CUE["s0"] + 1.4, CUE["title"]), (e_("7.10", .3), a_("7.11", -.05)), (a_("10.12", 2.6), a_("10.12", 3.6))]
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


T1 = torch(.5, .55, .4, .22)
T2 = torch(.5, .5, .5, .3)
# ================================================================= 0 jhalak
BG(0, "tunnel", WD, P_(1.35, 1344, 900), g=(.8, .78, .8), post=torch(.5, .7, .25, .12))
F(w_("0.1", "aur", 0, -.1), "rtorch", "tunnel", (1200, 1250), x=900, L=TL, post=T1, nerv=1.)
G(a_("0.2", -.1), "tunnel", [("rida", 700, 1150, 1250, dict(light=TL)), ("sscared", 1300, 1150, 1250, dict(light=TL, fl=True))], P_(1.05), P_(1.1), g=(.4, .38, .4), post=T1, blur=6)
F(w_("0.2", "woh", 0, -.1), "rida", "tunnel", (1300, 1380), L=TL, post=T1, nerv=1.)
G(a_("0.3", -1.5), "tunnel", [("saya", 1150, 860, 740, dict(light=(.02, .02, .02)))], P_(1.1, 1344, 800), P_(1.2, 1344, 800), g=(1.05, 1., 1.), post=torch(.52, .55, .3, .15))
BG(CUE["s0"], "eye", P_(1.0), P_(1.3), g=(1.1, 1.05, 1.), split=False, hard=True)
BG(CUE["s0"] + .8, "teeth", P_(1.1), P_(1.4), g=(1., 1., 1.), split=False, hard=True)
S_(CUE["title"], None, ch=(), post=txt(["KOYLA KHAAN", "PART 1: ANDAR"], (210, 225, 240), 150), split=False, hard=True)
# ================================================================= 1 jeep
tr("ink", a_("1.1", -.4))
BG(a_("1.1", -.4), "road", WD, P_(1.12, 1400, 700), g=DAY)
G(w_("1.1", "saad"), "jeep", [("svlog", 960, 980, 1000, dict(light=DAY))], P_(1.0), P_(1.08), g=(.95, .95, .95), blur=4)
G(w_("1.1", "aur"), "jeep", [("saad", 960, 1050, 1150, dict(light=DAY))], P_(1.0), P_(1.06), g=(.9, .9, .9), blur=6, post=cam_rec)
F(a_("1.2", -.1), "saad", "jeep", L=DAY, g=(.85, .85, .85), post=cam_rec, look=((0, 0), (0, 0)))
G(w_("1.2", "log"), "jeep", [("svlog", 960, 980, 1000, dict(light=DAY))], P_(1.05), P_(1.12), g=(.95, .95, .95), blur=4)
G(a_("1.3", -.1), "jeep", [("rzswing", 960, 1000, 900, dict(light=DAY))], P_(1.0), P_(1.08), g=(.9, .9, .9), blur=6)
F(w_("1.3", "main"), "raza", "jeep", (1250, 1300), L=DAY, g=(.85, .85, .85))
F(a_("1.4", -.1), "rida", "jeep", L=DAY, g=(.85, .85, .85))
F(w_("1.4", "saad"), "rida", "jeep", (1350, 1420), L=DAY, g=(.8, .8, .8), look=((.6, 0), (.6, 0)))
BG(a_("1.5", -.15), "road", P_(1.3, 1500, 600), P_(1.0), g=DAY)
F(w_("1.5", "magar"), "rcount", "jeep", (1200, 1260), L=DAY, g=(.85, .85, .85))
BG(w_("1.5", "khaan"), "road", P_(1.5, 900, 700), P_(1.8, 800, 700), g=(.9, .88, .86))
F(a_("1.6", -.1), "saad", "jeep", L=DAY, g=(.85, .85, .85), look=((-.6, 0), (-.6, 0)))
F(a_("1.7", -.1), "rida", "jeep", L=DAY, g=(.8, .82, .86), look=((.8, 0), (.8, 0)))
F(w_("1.7", "mujhe"), "rida", "road", (1350, 1450), L=(.9, .9, .95), g=(.7, .7, .72), look=((.9, -.2), (.9, -.2)))
# ================================================================= 2 gate
tr("ink", a_("2.1", -.4))
BG(a_("2.1", -.4), "gate", WD, P_(1.15, 1300, 800), g=(.95, .9, .85))
BG(w_("2.1", "khaan"), "board", P_(1.0), P_(1.15), g=(.95, .9, .85), post=txt(["KHAAN NO. 4", "BAND: 1986"], (40, 40, 160), 110, .5))
G(a_("2.2", -.1), "gate", [("raza", 1300, 1000, 1050, dict(light=WARM))], P_(1.05, 1300, 800), P_(1.12, 1300, 800), g=(.85, .8, .75), blur=5)
BG(w_("2.2", "darwaza"), "lock", P_(1.0), P_(1.15), g=(.95, .9, .85))
BG(a_("2.3", -.1), "lock", P_(1.2), P_(1.5), g=(.8, .75, .72))
BG(w_("2.3", "jaise"), "gate", P_(1.3, 1300, 750), P_(1.9, 1310, 700), g=(.65, .6, .58))
F(a_("2.4", -1.6), "sscared", "gate", (1200, 1260), L=WARM, g=(.6, .55, .52), nerv=1.)
BG(CUE["s1"], "hand", P_(1.0), P_(1.25), g=(1.1, 1.05, 1.), split=False, hard=True)
G(CUE["s1"] + 1.1, "gate", [("sscared", 700, 1050, 1100, dict(light=WARM, fl=True)), ("blow", 1400, 1150, 1250, dict(light=(.75, .7, .66)))], P_(1.0), P_(1.08), g=(.8, .75, .7), blur=5)
F(a_("2.5", -.1), "baba", "gate", (1250, 1300), L=(.85, .8, .74), g=(.7, .65, .6))
G(a_("2.6", -.1), "gate", [("baba", 960, 1100, 1250, dict(light=(.85, .8, .74)))], P_(1.0), P_(1.06), g=(.75, .7, .66), blur=6)
BG(w_("2.6", "baayan"), "hand", P_(1.1), P_(1.3), g=(1., .96, .92))
BG(w_("2.6", "har"), "handdust", P_(1.0), P_(1.2), g=(.95, .92, .9))
F(a_("2.7", -.1), "saad", "gate", L=WARM, g=(.7, .65, .6), look=((.7, 0), (.7, 0)))
F(a_("2.8", -.1), "baba", "gate", (1250, 1300), L=(.85, .8, .74), g=(.6, .56, .52))
G(w_("2.8", "ek"), "gate", [("bpoint", 960, 1000, 1050, dict(light=(.85, .8, .74)))], P_(1.0), P_(1.08), g=(.6, .55, .5), blur=5)
F(a_("2.9", -.1), "baba", "gate", (1350, 1450), L=(.8, .74, .7), g=(.45, .4, .38), look=((0, .3), (0, .3)))
F(w_("2.9", "torch"), "rtorch", "gate", (1200, 1260), L=WARM, g=(.55, .5, .48))
F(w_("2.9", "bas"), "baba", "gate", (1450, 1550), L=(.8, .74, .7), g=(.4, .36, .34))
F(a_("2.10", -.1), "raza", "gate", L=WARM, g=(.7, .65, .6))
G(a_("2.11", -.1), "gate", [("blow", 960, 1150, 1300, dict(light=(.8, .74, .7)))], P_(1.0), P_(1.06), g=(.65, .6, .55), blur=6)
F(w_("2.11", "jaise"), "saad", "gate", (1200, 1250), L=WARM, g=(.6, .55, .52), blank=1, look=((.5, -.3), (.5, -.3)))
F(w_("2.11", "phir"), "rida", "gate", (1200, 1260), L=WARM, g=(.6, .55, .52), blank=1, look=((.6, -.3), (.6, -.3)))
F(a_("2.12", -.1), "baba", "gate", (1250, 1320), L=(.85, .8, .74), g=(.6, .56, .52))
BG(w_("2.12", "akele"), "lock", P_(1.3), P_(1.0), g=(.85, .8, .76))
# ================================================================= 3 pinjra
tr("lights_out", a_("3.1", -.4), (W * .5, H * .3))
BG(a_("3.1", -.4), "mouth", WD, P_(1.15, 1500, 800), g=(.85, .8, .78))
G(w_("3.1", "zang"), "mouth", [("rwalk", (700, 1250), 1300, 420, dict(light=WARM, bob=1, gal=1.)), ("swalk", (500, 1050), 1300, 430, dict(light=WARM, bob=1, gal=1., off=.4)), ("rzwalk", (300, 850), 1300, 450, dict(light=WARM, bob=1, gal=1., off=.8))], P_(1.2, 1500, 900), P_(1.3, 1600, 900), g=(.75, .7, .68), split=False, ease=False)
F(a_("3.2", -.1), "rida", "liftdown", L=TL, g=(.45, .42, .45), post=T2, look=((0, -.6), (0, -.6)))
F(a_("3.3", -.1), "baba", "liftdown", (1250, 1300), L=TL, g=(.45, .42, .45), post=T2)
BG(a_("3.4", -.1), "liftdown", P_(1.0, 1344, 600), P_(1.5, 1344, 400), g=(.8, .78, .8), rumble=1.5)
F(w_("3.4", "aur"), "rida", "liftdown", (1300, 1400), L=TL, g=(.35, .33, .36), post=torch(.5, .5, .35, .12), look=((.7, 0), (.7, 0)), blank=1)
G(w_("3.4", "ek", 0), "liftdown", [("blow", 960, 1150, 1350, dict(light=(.6, .58, .6)))], P_(1.0), P_(1.1), g=(.3, .3, .32), blur=6, post=torch(.5, .4, .3, .1))
F(a_("3.5", -.1), "rida", "liftdown", (1250, 1300), L=TL, g=(.35, .33, .36), post=T2)
F(a_("3.6", -.1), "baba", "liftdown", (1300, 1380), L=TL, g=(.35, .33, .36), post=torch(.45, .45, .3, .1))
F(a_("3.7", -.1), "raza", "liftdown", L=TL, g=(.4, .38, .42), post=T2, look=((.6, 0), (.6, 0)))
F(a_("3.8", -.1), "baba", "liftdown", (1250, 1320), L=TL, g=(.4, .38, .42), post=T2)
BG(w_("3.8", "mere"), "hand", P_(1.1), P_(1.25), g=(.95, .92, .9))
# ================================================================= 4 surang
tr("ink", a_("4.1", -.5))
BG(a_("4.1", -.5), "rails", WD, P_(1.2, 1344, 820), g=(.85, .82, .85), post=torch(.5, .6, .4, .2))
# ---- DEMO: surang ke andar peeth dikha kar chalna (vanishing point 1352,688; unchai = y - 688), camera saath aage
VPX, VPY = 1352, 688
def dep(x0, y0, y1):
    """surang ke farsh par seedha vanishing point ki taraf: (x, y, h) shuru aur aakhir"""
    x1 = VPX + (x0 - VPX) * (y1 - VPY) / (y0 - VPY)
    return (x0, x1), (y0, y1), ((y0 - VPY) * 1.0, (y1 - VPY) * 1.0)
def walkers(spec, gr=.95):
    o = []
    for k, x0, y0, y1, off in sorted(spec, key=lambda q: q[2]):
        x, y, h = dep(x0, y0, y1)
        o.append(C(k, x, y, h, light=TL, gr=gr, off=off))
    return o
S_(w_("4.1", "zameen", 0, -.2), "rails", P_(1.0, 1344, 800), P_(1.32, 1352, 760),
   walkers([("bback", 1380, 1150, 880, 0.), ("rback", 1660, 1300, 960, .3), ("sback", 1060, 1360, 1000, .55), ("rzback", 1420, 1500, 1060, .8)]),
   g=(.62, .6, .64), post=torch(.5, .6, .45, .2), fog=.35, fcol=(70, 62, 58), split=False, ease=False)
# ---- DEMO: deewar ke saath side se chalna, camera side tracking (tangen alag: walk.py rig)
S_(w_("4.1", "deewaron", 0, -.1), "wall", P_(1.3, 1040, 1060), P_(1.3, 1650, 1060),
   [C("swalk", (420, 1320), 1450, 650, light=TL, off=.45), C("rwalk", (700, 1600), 1440, 630, light=TL)],
   g=(.6, .56, .55), post=torch(.5, .58, .5, .25), fog=.3, fcol=(70, 62, 58), split=False, ease=False)
BG(w_("4.1", "jaise"), "tunnel", P_(1.1), P_(1.3), g=(.7, .68, .72), post=T1)
G(a_("4.2", -.1), "rails", [("svlog", 960, 980, 1000, dict(light=TL))], P_(1.0), P_(1.06), g=(.45, .43, .46), blur=6, post=T2)
G(w_("4.2", "raza"), "rails", [("raza", 960, 1050, 1150, dict(light=TL))], P_(1.0), P_(1.06), g=(.45, .43, .46), blur=6, post=ch_(T2, cam_rec))
F(a_("4.3", -.1), "raza", "rails", (1250, 1300), L=TL, g=(.45, .43, .46), post=T2)
G(w_("4.3", "himmat"), "rails", [("rzswing", 960, 1000, 950, dict(light=TL))], P_(1.0), P_(1.1), g=(.45, .43, .46), blur=4, post=T2, shake=(w_("4.3", "himmat", 0, .3),))
BG(a_("4.4", -.1), "tunnel", P_(1.0), P_(1.8, 1344, 700), g=(.7, .68, .72), post=torch(.5, .5, .3, .12))
F(w_("4.4", "jaise"), "rtorch", "tunnel", (1200, 1260), L=TL, g=(.35, .33, .36), post=T1, nerv=1.)
BG(a_("4.5", -1.6), "tunnel", P_(1.2, 1500, 800), P_(1.3, 1550, 800), g=(.55, .53, .56), post=torch(.45, .55, .28, .1))
G(CUE["s2"], "tunnel", [("saya", 1180, 860, 760, dict(light=(.02, .02, .02)))], P_(1.15, 1344, 760), P_(1.25, 1344, 760), g=(1.1, 1.05, 1.05), post=torch(.55, .55, .3, .15), split=False)
G(w_("4.5", "chhat"), "tunnel", [("saya", 960, 1100, 1250, dict(light=(.03, .03, .03)))], P_(1.0), P_(1.15), g=(.55, .53, .56), blur=3, post=torch(.5, .5, .4, .15))
F(a_("4.6", -.1), "rzscared", "tunnel", (1200, 1260), L=TL, g=(.45, .43, .46), post=T1, nerv=1.)
BG(a_("4.7", -.1), "tunnel", P_(1.3, 1500, 800), P_(1.35, 1500, 800), g=(.9, .88, .92), post=torch(.55, .5, .3, .15))
F(a_("4.8", -.1), "baba", "tunnel", (1300, 1380), L=TL, g=(.35, .33, .36), post=T1)
F(a_("4.9", -.1), "rida", "tunnel", (1250, 1300), L=TL, g=(.35, .33, .36), post=T1, look=((.7, 0), (.7, 0)))
# ---- DEMO: Baba aage chal pada; Rida rukti hai aur mud kar peeche dekhti hai
S_(a_("4.10", -.1), "rails", P_(1.05, 1344, 820), P_(1.22, 1352, 790),
   walkers([("bback", 1380, 1240, 940, 0.), ("rback", 1050, 1400, 1250, .3), ("sback", 1560, 1380, 1180, .55), ("rzback", 1760, 1470, 1240, .8)], gr=.9),
   g=(.55, .53, .56), post=T1, fog=.35, fcol=(70, 62, 58), split=False, ease=False)
_rx, _ry = dep(1050, 1400, 1250)[0][1], 1250
S_(w_("4.10", "aur", 0, -1.0), "rails", P_(1.22, 1352, 790), P_(1.34, 1180, 850),
   [C("bback", dep(1380, 1240, 940)[0][1], (940, 900), (940 - VPY, 900 - VPY), light=TL, gr=.9),
    C("sback", dep(1560, 1380, 1180)[0][1], (1180, 1150), (1180 - VPY, 1150 - VPY), light=TL, gr=.9, off=.55),
    C("rzback", dep(1760, 1470, 1240)[0][1], (1240, 1210), (1240 - VPY, 1210 - VPY), light=TL, gr=.9, off=.8),
    C("rback", _rx, _ry, _ry - VPY, light=TL, al=(1., -14.)), C("rwalk", _rx, _ry, (_ry - VPY) * 1.02, light=TL, fl=True, al=(-.3, 14.))],
   g=(.55, .53, .56), post=T1, fog=.35, fcol=(70, 62, 58), split=False, ease=False, hard=True)
F(w_("4.10", "aur"), "rcount", "rails", (1200, 1260), L=TL, g=(.35, .33, .36), post=T1)
# ================================================================= 5 khoon 1
BG(a_("5.1", -.3), "rails", P_(1.3, 1100, 900), P_(1.5, 1000, 950), g=(.75, .72, .76), post=T1)
G(w_("5.1", "aur"), "rails", [("rzhand", 960, 1050, 1050, dict(light=TL))], P_(1.0), P_(1.08), g=(.45, .43, .46), blur=6, post=T2)
BG(CUE["k1"], "palm", P_(1.0), P_(1.3), g=(1., .96, .95), post=redf(CUE["k1"]), split=False, hard=True)
BG(a_("5.3", -.1), "drops", P_(1.0), P_(1.35), g=(1., 1., 1.))
F(w_("5.3", "jaise"), "rzhand", "rails", (1150, 1200), L=TL, g=(.4, .38, .42), post=T2)
F(a_("5.4", -.1), "rida", "rails", (1250, 1300), L=TL, g=(.4, .38, .42), post=T2, look=((-.6, .4), (-.6, .4)))
BG(a_("5.5", -.1), "tunnel", P_(1.0), P_(1.7, 1344, 720), g=(.6, .58, .62), post=torch(.5, .5, .26, .08))
F(w_("5.5", "jaise"), "sscared", "rails", (1200, 1260), L=TL, g=(.35, .33, .36), post=T1, nerv=1.)
F(a_("5.6", -.1), "saad", "rails", L=TL, g=(.35, .33, .36), post=T1, nerv=1.)
F(a_("5.7", -.1), "baba", "rails", (1350, 1450), L=TL, g=(.3, .28, .3), post=T1, look=((0, 0), (0, 0)))
# ================================================================= 6 helmet
tr("ink", a_("6.1", -.5))
BG(a_("6.1", -.5), "helmets", WD, P_(1.15), g=(.85, .82, .85), post=torch(.5, .5, .45, .25))
BG(w_("6.1", "aur"), "helmets2", P_(1.2, 1000, 700), P_(1.2, 1700, 700), g=(.9, .88, .9), post=T2, ease=False)
BG(w_("6.1", "saaf"), "helmrow", P_(1.0), P_(1.15), g=(.95, .92, .95))
G(a_("6.2", -.1), "helmets2", [("rcount", 1100, 1150, 1250, dict(light=TL))], P_(1.0), P_(1.06), g=(.45, .43, .46), blur=6, post=T2)
F(w_("6.2", "baarah"), "rida", "helmets2", (1250, 1300), L=TL, g=(.4, .38, .42), post=T2)
G(a_("6.3", -.1), "helmets", [("bback", 960, 1250, 1400, dict(light=TL))], P_(1.0), P_(1.06), g=(.4, .38, .42), blur=6, post=T2)
F(a_("6.4", -.1), "rida", "helmets", (1300, 1380), L=TL, g=(.4, .38, .42), post=T2, look=((-.7, 0), (-.7, 0)))
BG(a_("6.5", -.1), "hand", P_(1.1), P_(1.3), g=(.9, .88, .9), post=T2)
F(w_("6.5", "aur"), "baba", "helmets", (1300, 1380), L=TL, g=(.35, .33, .36), post=T1, blank=1)
G(a_("6.6", -.1), "helmets2", [("svlog", 960, 980, 1000, dict(light=TL))], P_(1.0), P_(1.06), g=(.45, .43, .46), blur=6, post=T2)
F(w_("6.6", "comment"), "saad", "helmets2", L=TL, g=(.4, .38, .42), post=ch_(T2, cam_rec))
BG(a_("6.7", -.1), "nvscreen", P_(1.0), P_(1.15), g=(1., 1., 1.), post=nv)
BG(w_("6.7", "raza"), "helmets", P_(1.2, 1100, 800), P_(1.2, 1600, 800), g=(.4, 1.1, .45), post=nv, ease=False)
BG(w_("6.7", "rida", 1), "nvscreen", P_(1.15), P_(1.35), g=(1., 1., 1.), post=nv)
BG(CUE["s3"], "nvghoul", P_(1.0), P_(1.25, 1500, 700), g=(1.05, 1.1, 1.05), post=nv, split=False, hard=True)
F(a_("6.9", -.1), "sscared", "helmets", (1250, 1320), L=TL, g=(.4, .38, .42), post=T2, nerv=1., shake=(a_("6.9"),))
G(a_("6.10", -.1), "helmets2", [("rtorch", 1000, 1100, 1250, dict(light=TL, fl=True))], P_(1.0), P_(1.08), g=(.45, .43, .46), blur=5, post=T2)
BG(w_("6.10", "aur"), "helmrow", P_(1.1), P_(1.3), g=(.9, .88, .9))
F(a_("6.11", -.1), "rida", "helmets2", (1300, 1380), L=TL, g=(.4, .38, .42), post=T2, nerv=1.)
F(a_("6.12", -.1), "raza", "helmets", L=TL, g=(.4, .38, .42), post=T2, nerv=1.)
F(a_("6.13", -.1), "saad", "helmets", L=TL, g=(.4, .38, .42), post=T2, nerv=1.)
F(a_("6.14", -.1), "rida", "helmets", (1250, 1300), L=TL, g=(.4, .38, .42), post=T2, look=((.6, 0), (.6, 0)))
F(a_("6.15", -.1), "baba", "helmets", (1300, 1380), L=TL, g=(.35, .33, .36), post=T1)
G(w_("6.15", "ab"), "helmets", [("bback", (960, 1150), 1200, 1300, dict(light=TL, bob=1, gal=.8))], P_(1.0), P_(1.08), g=(.4, .38, .42), blur=6, post=T2, ease=False)
# ================================================================= 7 daraar
tr("lights_out", a_("7.1", -.4), (W * .5, H * .5))
G(a_("7.1", -.4), "rails", [("rzwalk", (2100, 1300), 1300, 600, dict(light=TL, bob=1, gal=1.4, fl=True)), ("swalk", (2350, 1550), 1300, 580, dict(light=TL, bob=1, gal=1.4, fl=True, off=.4)), ("rwalk", (2600, 1800), 1300, 560, dict(light=TL, bob=1, gal=1.4, fl=True, off=.8))], P_(1.0), P_(1.05), g=(.6, .58, .62), post=T1, split=False, ease=False)
G(w_("7.1", "magar"), "tunnel", [("rzscared", 960, 1050, 1150, dict(light=TL))], P_(1.0), P_(1.06), g=(.4, .38, .42), blur=6, post=T1)
F(a_("7.2", -.1), "saad", "crack", L=TL, g=(.4, .38, .42), post=T1, look=((-.7, 0), (-.7, 0)))
F(a_("7.3", -.1), "baba", "crack", (1300, 1380), L=TL, g=(.35, .33, .36), post=T1)
G(a_("7.4", -.1), "vent", [("bwalk", (1300, 1500), 1300, 600, dict(light=TL, bob=1, gal=.8)), ("rzwalk", (1050, 1250), 1310, 620, dict(light=TL, bob=1, gal=.8, off=.3)), ("rwalk", (800, 1000), 1320, 580, dict(light=TL, bob=1, gal=.8, off=.6)), ("swalk", (550, 750), 1330, 600, dict(light=TL, bob=1, gal=.8, off=.9))], P_(1.0), P_(1.05), g=(.5, .48, .52), post=T1, split=False, ease=False)
G(w_("7.4", "aur"), "vent", [("sback", 960, 1200, 1250, dict(light=TL))], P_(1.0), P_(1.08), g=(.4, .38, .42), blur=5, post=T1)
BG(a_("7.5", -.1), "crack", P_(1.0), P_(1.3, 1500, 700), g=(.75, .72, .76), post=torch(.55, .5, .35, .15))
G(w_("7.5", "saad"), "crack", [("swalk", (700, 1100), 1350, 900, dict(light=TL, bob=1, gal=.9))], P_(1.2, 1300, 800), P_(1.3, 1300, 800), g=(.55, .53, .56), post=T1, split=False, ease=False)
BG(a_("7.6", -1.6), "crack", P_(1.6, 1500, 700), P_(1.9, 1500, 700), g=(.6, .58, .62), post=torch(.5, .5, .25, .1))
BG(CUE["s4"], "calfnails", P_(1.0), P_(1.3), g=(1., .97, .96), post=redf(CUE["s4"], .4), split=False, hard=True)
G(a_("7.7", -.1), "crack", [("sground", 960, 950, 760, dict(light=TL))], P_(1.0), P_(1.12), g=(.5, .48, .52), blur=4, post=T1, shake=(a_("7.7", .2),), split=False)
BG(CUE["k2"], "calfwound", P_(1.0), P_(1.25), g=(1., .97, .96), post=redf(CUE["k2"], .35))
BG(w_("7.8", "aur"), "fingers", P_(1.1), P_(1.4), g=(.85, .82, .85), post=T2)
G(a_("7.9", -.1), "crack", [("rzswing", 960, 1000, 950, dict(light=TL))], P_(1.0), P_(1.15), g=(.5, .48, .52), blur=4, post=T2, shake=(CUE["bat"],), split=False, hard=True)
BG(w_("7.10", "aur"), "fingers", P_(1.4), P_(1.0), g=(.7, .68, .72), post=T1)
F(a_("7.11", -.05), "rida", "crack", (1250, 1300), L=TL, g=(.35, .33, .36), post=T1, nerv=1., look=((0, .5), (0, .5)), hard=True)
F(a_("7.12", -.1), "sscared", "crack", (1250, 1300), L=TL, g=(.35, .33, .36), post=T1, nerv=1.)
F(w_("7.12", "deewar"), "saad", "crack", L=TL, g=(.35, .33, .36), post=T1, nerv=1., sad=.8)
BG(a_("7.13", -.1), "battooth", P_(1.0), P_(1.3), g=(.95, .93, .95))
G(w_("7.13", "aur"), "crack", [("rzhand", 960, 1050, 1050, dict(light=TL))], P_(1.0), P_(1.06), g=(.4, .38, .42), blur=6, post=T2)
F(a_("7.14", -.1), "raza", "crack", L=TL, g=(.4, .38, .42), post=T2, nerv=1., sad=.5)
F(a_("7.15", -.1), "baba", "crack", (1300, 1380), L=TL, g=(.35, .33, .36), post=T1)
# ================================================================= 8 pinjra toota
tr("ink", a_("8.1", -.5))
BG(a_("8.1", -.5), "cage2", WD, P_(1.15), g=(.85, .82, .85), post=torch(.5, .5, .45, .25))
BG(w_("8.1", "magar"), "cage", P_(1.0), P_(1.2), g=(.85, .82, .85), post=T2)
BG(w_("8.1", "aur"), "cage2", P_(1.3, 1344, 400), P_(1.6, 1344, 300), g=(.85, .82, .85), post=T2)
F(a_("8.2", -.1), "rida", "cage", (1250, 1300), L=TL, g=(.4, .38, .42), post=T2, look=((0, -.5), (0, -.5)))
BG(CUE["k3"], "cable", P_(1.0), P_(1.25), g=(1., .97, .96), post=redf(CUE["k3"], .3))
BG(w_("8.3", "aur"), "cabledrip", P_(1.0), P_(1.3), g=(1., .97, .96))
G(a_("8.4", -.1), "cage", [("saad", 960, 1050, 1150, dict(light=TL, nerv=1.))], P_(1.0), P_(1.06), g=(.4, .38, .42), blur=6, post=T2)
BG(w_("8.4", "signal"), "phone", P_(1.0), P_(1.2), g=(.95, .95, 1.), post=txt(["NO SIGNAL"], (230, 230, 230), 60, .2, font=FONT))
F(a_("8.5", -.1), "raza", "cage", (1250, 1300), L=TL, g=(.4, .38, .42), post=T2, nerv=1.)
F(w_("8.5", "baba"), "rzscared", "cage", (1200, 1260), L=TL, g=(.4, .38, .42), post=T2)
F(a_("8.6", -.1), "baba", "cage", (1300, 1380), L=TL, g=(.35, .33, .36), post=T2)
F(a_("8.7", -.1), "rida", "cage", (1250, 1300), L=TL, g=(.35, .33, .36), post=T2, sad=.6)
G(a_("8.8", -.1), "cage", [("raza", 960, 1080, 1200, dict(light=TL, nerv=1.))], P_(1.0), P_(1.08), g=(.4, .38, .42), blur=6, post=T2)
# ================================================================= 9 hawa surang
tr("lights_out", a_("9.1", -.4), (W * .5, H * .5))
G(a_("9.1", -.4), "vent", [("swalk", (900, 1150), 1350, 560, dict(light=TL, bob=1, gal=.6)), ("rzwalk", (700, 950), 1340, 600, dict(light=TL, bob=1, gal=.6, off=.3)), ("bwalk", (1150, 1400), 1330, 560, dict(light=TL, bob=1, gal=.6, off=.6)), ("rwalk", (400, 650), 1360, 560, dict(light=TL, bob=1, gal=.6, off=.9))], P_(1.0), P_(1.06), g=(.45, .43, .46), post=torch(.35, .6, .4, .12), split=False, ease=False)
G(w_("9.1", "torch"), "vent", [("rtorch", 960, 1080, 1200, dict(light=TL))], P_(1.0), P_(1.06), g=(.35, .33, .36), blur=6, post=T1)
G(a_("9.2", -.1), "vent", [("rback", 960, 1250, 1300, dict(light=TL))], P_(1.0), P_(1.08), g=(.35, .33, .36), blur=5, post=T1)
BG(w_("9.2", "har"), "vent", P_(1.3, 1000, 760), P_(1.6, 1000, 760), g=(.5, .48, .52), post=torch(.5, .5, .3, .08))
F(a_("9.3", -.1), "rida", "vent", (1250, 1300), L=TL, g=(.3, .28, .3), post=T1, nerv=1.)
BG(a_("9.4", -.1), "vent", P_(1.6, 1000, 760), P_(1.9, 1000, 760), g=(.4, .38, .42), post=torch(.5, .5, .25, .06))
F(w_("9.4", "phir"), "rtorch", "vent", (1200, 1260), L=TL, g=(.3, .28, .3), post=T1, nerv=1.)
FL = CUE["fl"]
BG(a_("9.5", -.1), "vent", P_(1.2, 1100, 760), P_(1.25, 1100, 760), g=(.9, .86, .9), post=torch(.5, .5, .35, .1, FL))
G(FL[1] - .2, "vent", [("saya", 1150, 800, 560, dict(light=(.03, .03, .03)))], P_(1.2, 1100, 760), P_(1.22, 1100, 760), g=(.9, .86, .9), post=torch(.5, .5, .35, .1, FL), split=False)
G(FL[2] - .2, "vent", [("saya", 1050, 900, 900, dict(light=(.03, .03, .03)))], P_(1.2, 1100, 760), P_(1.22, 1100, 760), g=(.9, .86, .9), post=torch(.5, .5, .35, .1, FL), split=False, hard=True)
G(CUE["s5"], "vent", [("sayabend", 960, 1300, 1700, dict(light=(.03, .03, .03)))], P_(1.0), P_(1.1), g=(.5, .48, .52), post=torch(.5, .5, .45, .1), split=False, hard=True)
F(a_("9.8", -.1), "rcry", "vent", (1250, 1300), L=TL, g=(.3, .28, .3), post=T1)
G(a_("9.9", -.1), "vent", [("rtorch", 900, 1100, 1250, dict(light=TL))], P_(1.0), P_(1.06), g=(.3, .28, .3), blur=6, post=torch(.45, .6, .35, .1))
G(w_("9.9", "aur", 1), "vent", [("rcry", 800, 1150, 1300, dict(light=TL)), ("sayabend", 1400, 1300, 1700, dict(light=(.03, .03, .03), al=.85))], P_(1.0), P_(1.06), g=(.3, .28, .3), blur=6, post=torch(.4, .5, .4, .08))
F(a_("9.10", -.1), "saad", "vent", L=TL, g=(.35, .33, .36), post=T1, look=((.7, 0), (.7, 0)))
F(a_("9.11", -.1), "rcry", "vent", (1250, 1300), L=TL, g=(.3, .28, .3), post=T1)
F(a_("9.12", -.1), "raza", "vent", L=TL, g=(.35, .33, .36), post=T1, look=((.7, 0), (.7, 0)))
F(a_("9.13", -.1), "rida", "vent", (1250, 1300), L=TL, g=(.3, .28, .3), post=T1, sad=1., blank=0)
# ================================================================= 10 roshni
tr("ink", a_("10.1", -.5))
BG(a_("10.1", -.5), "sunlight", WD, P_(1.15, 1344, 700), g=(1.05, 1., .95), post=dust)
G(w_("10.1", "surang"), "sunlight", [("rwalk", 1000, 1300, 560, dict(light=(1., .95, .85))), ("rzwalk", 760, 1310, 600, dict(light=(1., .95, .85))), ("swalk", 1250, 1300, 560, dict(light=(1., .95, .85)))], P_(1.05, 1344, 850), P_(1.12, 1344, 850), g=(.95, .92, .9), post=dust)
F(a_("10.2", -.1), "raza", "sunlight", L=(1.05, .98, .88), g=(.75, .72, .7))
G(a_("10.3", -.1), "sunlight", [("swalk", (700, 1100), 1300, 900, dict(light=(1., .95, .85), bob=1, gal=1.4))], P_(1.0), P_(1.06), g=(.85, .82, .8), blur=3, split=False, ease=False)
G(a_("10.4", -.1), "sunlight", [("rzwalk", (300, 1000), 1320, 600, dict(light=(1., .95, .85), bob=1, gal=1.5)), ("swalk", (150, 850), 1320, 560, dict(light=(1., .95, .85), bob=1, gal=1.5, off=.3)), ("rwalk", (0, 700), 1330, 560, dict(light=(1., .95, .85), bob=1, gal=1.5, off=.6))], P_(1.0), P_(1.06), g=(.9, .88, .86), post=dust, split=False, ease=False)
F(w_("10.4", "baba"), "baba", "tunnel", (1300, 1380), L=(.7, .66, .64), g=(.35, .33, .36), blank=1)
BG(w_("10.4", "aur", 1), "hand", P_(1.1), P_(1.25), g=(.8, .78, .8))
F(a_("10.5", -.1), "rida", "sunlight", (1250, 1300), L=(1.05, .98, .88), g=(.75, .72, .7), look=((-.8, 0), (-.8, 0)))
F(a_("10.6", -.1), "baba", "tunnel", (1350, 1450), L=(.6, .56, .55), g=(.25, .23, .25), post=torch(.5, .45, .35, .15))
G(a_("10.7", -1.6), "sunlight", [("rback", 800, 1350, 700, dict(light=(.4, .38, .36))), ("sback", 1100, 1350, 700, dict(light=(.4, .38, .36))), ("rzback", 1400, 1360, 740, dict(light=(.4, .38, .36)))], P_(1.1, 1344, 800), P_(1.15, 1344, 780), g=(.95, .92, .9), post=dust, split=False)
G(CUE["s6"] + .9, "sunlight", [("ghang", 1344, 900, 1100, dict(light=(.85, .82, .8)))], P_(1.0), P_(1.1), g=(.85, .82, .8), post=dust, split=False, hard=True)
G(a_("10.8", -.1), "sunlight", [("gstand", 1000, 1300, 1150, dict(light=(.8, .78, .76)))], P_(1.0), P_(1.15, 1100, 700), g=(.8, .78, .76), post=dust)
G(w_("10.8", "pasliyan"), "tunnel", [("gstand", 960, 1250, 1500, dict(light=(.8, .78, .76)))], P_(1.0), P_(1.1), g=(.5, .48, .5), blur=5)
BG(w_("10.8", "ek"), "eye", P_(1.0), P_(1.3), g=(1., 1., 1.))
G(w_("10.8", "munh"), "tunnel", [("gscream", 960, 1050, 1000, dict(light=(.85, .82, .8)))], P_(1.0), P_(1.25), g=(.45, .43, .46), blur=5)
BG(w_("10.8", "kaan"), "teeth", P_(1.0), P_(1.25), g=(1., 1., 1.))
G(a_("10.9", -.1), "sunlight", [("rzscared", 900, 1050, 1150, dict(light=(1., .95, .85))), ("glunge", 1550, 900, 600, dict(light=(.8, .78, .76)))], P_(1.0), P_(1.06), g=(.7, .68, .66), blur=4, shake=(a_("10.9", .1),))
G(CUE["scr"], "tunnel", [("gscream", 960, 1000, 950, dict(light=(.9, .86, .84)))], P_(1.0), P_(1.2), g=(.5, .48, .5), blur=3, rumble=6., split=False, hard=True)
BG(w_("10.10", "aur", 1), "boulders", P_(1.2), P_(1.0), g=(.8, .78, .76), rumble=9., post=dust)
G(a_("10.11", -.1), "sunlight", [("sscared", 960, 1100, 1250, dict(light=(.9, .86, .8)))], P_(1.0), P_(1.08), g=(.5, .48, .46), blur=6, rumble=7., post=dust)
BG(a_("10.12", -.1), "boulders", WD, P_(1.2), g=(.75, .72, .7), rumble=8., post=dust)
BG(a_("10.12", 3.6), "boulders", P_(1.1), P_(1.25), g=(.55, .53, .55), post=torch(.5, .5, .4, .2))
F(w_("10.12", "aur", 1), "rcry", "boulders", (1250, 1300), L=TL, g=(.35, .33, .36), post=T1)
F(a_("10.13", -.1), "rcry", "boulders", (1300, 1380), L=TL, g=(.35, .33, .36), post=T1)
G(a_("10.14", -.1), "boulders", [("rzswing", 960, 1000, 950, dict(light=TL))], P_(1.0), P_(1.08), g=(.45, .43, .46), blur=4, post=T1, shake=tuple(a_("10.14", .3 + k * .7) for k in range(4)))
G(a_("10.15", -.1), "boulders", [("rzhand", 960, 1050, 1050, dict(light=TL))], P_(1.0), P_(1.06), g=(.4, .38, .42), blur=5, post=T1)
F(w_("10.15", "aur"), "rzscared", "boulders", (1200, 1260), L=TL, g=(.35, .33, .36), post=T1, sad=1.)
# ================================================================= 11 deewar
tr("ink", a_("11.1", -.5))
F(a_("11.1", -.5), "sscared", "tunnel", (1200, 1260), L=TL, g=(.35, .33, .36), post=T1, nerv=1.)
F(a_("11.2", -.1), "raza", "tunnel", L=TL, g=(.35, .33, .36), post=T1, nerv=1.)
BG(a_("11.3", -.1), "tunnel", P_(1.2, 1100, 760), P_(1.2, 1600, 760), g=(.5, .48, .52), post=torch(.5, .5, .3, .08), ease=False)
G(w_("11.3", "baba"), "tunnel", [("baba", 960, 1150, 1300, dict(light=(.45, .42, .42), blank=1))], P_(1.0), P_(1.08), g=(.3, .28, .3), blur=6, post=torch(.5, .4, .35, .08))
F(a_("11.4", -.1), "rida", "tunnel", (1300, 1380), L=TL, g=(.35, .33, .36), post=T1, look=((.7, 0), (.7, 0)))
F(a_("11.5", -.1), "baba", "tunnel", (1300, 1380), L=TL, g=(.3, .28, .3), post=T1)
G(w_("11.5", "neeche"), "tunnel", [("bpoint", 960, 1000, 1050, dict(light=TL))], P_(1.0), P_(1.08), g=(.35, .33, .36), blur=5, post=T1)
BG(a_("11.6", -.1), "wall", WD, P_(1.2), g=(.85, .82, .85), post=torch(.5, .5, .4, .15))
BG(a_("11.7", -.1), "wall", P_(1.3, 1100, 650), P_(1.5, 1100, 650), g=(.9, .88, .9), post=ch_(torch(.5, .5, .4, .15), txt(["1986", "13 ANDAR GAYE  -  1 BAHAR AAYA"], (150, 150, 150), 90, .45)))
BG(a_("11.8", -.1), "wall", P_(1.3, 1344, 900), P_(1.6, 1344, 1000), g=(.8, .78, .8), post=ch_(torch(.5, .6, .35, .12), dust))
BG(a_("11.9", -1.6), "wall", P_(1.7, 1344, 1000), P_(2., 1344, 1000), g=(.8, .78, .8), post=torch(.5, .55, .3, .1))
BG(CUE["s7"], "wall", P_(1.8, 1344, 1000), P_(2.1, 1344, 1000), g=(.85, .82, .85), post=ch_(torch(.5, .55, .35, .1), txt(["SAAD   RIDA   RAZA"], (60, 60, 200), 120, .55, shake=1.5)), split=False, hard=True)
F(w_("11.9", "raza"), "rcry", "wall", (1250, 1300), L=TL, g=(.35, .33, .36), post=T1)
F(a_("11.10", -.1), "raza", "wall", L=TL, g=(.35, .33, .36), post=T1, nerv=1.)
F(a_("11.11", -.1), "rtorch", "wall", (1200, 1260), L=TL, g=(.35, .33, .36), post=T1)
BG(w_("11.11", "aur"), "handdust", P_(1.0), P_(1.3), g=(.95, .92, .95), post=torch(.5, .5, .45, .2))
F(a_("11.12", -.1), "saad", "wall", L=TL, g=(.35, .33, .36), post=T1, nerv=1., sad=.7)
BG(a_("11.13", -.1), "hand", P_(1.0), P_(1.25), g=(.9, .88, .9), post=T2)
G(w_("11.13", "aur"), "wall", [("baba", 960, 1150, 1300, dict(light=TL, blank=1, look=((-.7, 0), (.7, 0))))], P_(1.0), P_(1.06), g=(.3, .28, .3), blur=6, post=T1)
F(w_("11.13", "jaise", 1), "baba", "wall", (1450, 1550), L=TL, g=(.25, .23, .25), post=torch(.5, .45, .3, .08))
F(a_("11.14", -.1), "baba", "wall", (1600, 1700), L=TL, g=(.2, .18, .2), post=torch(.5, .4, .28, .05))
# ================================================================= 12 aakhir
tr("lights_out", a_("12.1", -.4), (W * .5, H * .4))
BG(a_("12.1", -.4), "wall", P_(1.2), P_(1.4), g=(.5, .48, .5), post=ch_(torch(.5, .5, .35, .05), txt(["13 ANDAR GAYE", "1 BAHAR AAYA"], (110, 110, 110), 110, .5)))
BG(w_("12.1", "hamare"), "wall", P_(1.6, 1344, 1000), P_(1.8, 1344, 1000), g=(.45, .43, .45), post=ch_(torch(.5, .55, .3, .05), txt(["SAAD   RIDA   RAZA"], (60, 60, 180), 110, .55)))
F(w_("12.1", "aur", 0), "blow", "wall", (1250, 1300), L=(.5, .48, .48), g=(.2, .18, .2), post=torch(.5, .4, .3, .05))
S_(a_("12.2", -.1), None, post=txt(["AGLA HISSA", "GALLERY SAAT"], (200, 210, 230), 130), split=False)
BG(CUE["eye"], "eye", P_(1.6), P_(1.0), g=(1., 1., 1.), split=False)
S_(a_("12.3", -.1), None, post=txt(["KOYLA KHAAN 2", "JALD"], (60, 120, 230), 140), split=False)


def post_all(f, t):
    return f
