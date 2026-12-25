# Ghungroo: shot list (common helpers). anim.py ise exec karta hai.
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


