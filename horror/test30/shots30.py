# 30 sec test ke shots. cine.py ise exec karta hai. Tasveer ke points 5376x3024 ke.
FLASH = [(1.9, .45), (4.15, 1.), (5.45, .9), (8.2, .8), (14.05, .35), (18.9, .5), (23.35, 1.), (28.0, .3)]
B1, B2, B3 = bolt(0, 12, 1500, 1180, 330), bolt(0, 31, 520, 830, 300), bolt(0, 44, 1250, 1420, 280)
_P = {}


def once(k, f):
    if k not in _P:
        _P[k] = f()
    return _P[k]


# ---------------------------------------------------------------- 1 bahar
ROOF = [(0, 1720), (420, 1530), (300, 1440), (470, 1170), (620, 905), (745, 835), (870, 855), (1350, 945), (1500, 995), (2000, 1072), (2390, 1112), (2570, 1250), (2700, 1370), (2830, 1440), (3190, 1640), (3080, 1670), (3080, 3024), (0, 3024)]


def house_depth():
    sh = (3024, 5376)
    d = np.zeros((378, 672), np.float32)
    for P, v, s in (([(1300, 0), (5376, 0), (5376, 2100), (1300, 2100)], .16, 160), ([(1300, 700), (5376, 300), (5376, 2300), (1300, 2300)], .3, 120), (ROOF, .5, 26), ([(3000, 1880), (5376, 1880), (5376, 2500), (3000, 2500)], .55, 40),
                    ([(3560, 1960), (4040, 1960), (4040, 2500), (3560, 2500)], .66, 24), ([(0, 2450), (5376, 2350), (5376, 3024), (0, 3024)], .72, 150), ([(3850, 2050), (5050, 2050), (5050, 2860), (3850, 2860)], .84, 30), ([(0, 2780), (5376, 2780), (5376, 3024), (0, 3024)], .92, 120),
                    ([(0, 2400), (1060, 2420), (1250, 3024), (0, 3024)], 1., 14)):
        d = np.maximum(d, soft([(x / 8, y / 8) for x, y in P], (378, 672), s / 8, 1.) * v)
    return d


def house_giant():
    """ghar ke peeche dev qamat saya: sirf bijli mein nazar aata hai"""
    h = up("house").astype(np.float32)
    k = png("kb7.png")
    s = 2050 / k.shape[1]
    o = cv2.warpAffine(k, np.float32([[s, 0, 1480 - 1025], [0, s, 60]]), (5376, 3024), flags=cv2.INTER_CUBIC)
    a = o[..., 3].clip(0, 1)
    a *= 1 - soft(ROOF, h.shape, 3, 2)
    sh = cv2.warpAffine(a, np.float32([[1, 0, 16], [0, 1, 20]]), (5376, 3024))
    rim = cv2.GaussianBlur(np.clip(a - sh, 0, 1), (0, 0), 4)[..., None]
    c = o[..., :3] * np.float32((.34, .29, .27)) + rim * np.float32((235, 190, 150))
    r = h * (1 - a[..., None]) + c * (a > 0)[..., None] * np.maximum(a, .001)[..., None] / np.maximum(o[..., 3:], .001).clip(.001, 1) * 1.0
    return np.clip(r, 0, 255).astype(np.uint8)


def s1(t, i):
    d = t - TL["s1"]
    p = ss(-.6, 5.4, d)
    cx, cy, w = lerp(2950, 2000, p), lerp(1760, 775, p), lerp(4750, 3200, p)
    hx, hy = hand(t, 2.2)
    D = once("hd", house_depth)
    v = fl(t, FLASH[:3])
    big = 4.1 < t < 5.3
    im = once("hg", house_giant) if big else up("house")

    def sway(mx, my):
        m = ss(1500, 2300, mx) * (1 - ss(1500, 2000, my)) * 1.
        g = np.sin(t * 2.1 + mx / 420) + .5 * np.sin(t * 4.7 + my / 260)
        return mx + m * 17 * g, my + m * 8 * np.sin(t * 2.6 + mx / 300)
    f = shoot(im, cx + hx, cy + hy, w, D, par=(-90 * (p - .5), 34 * (p - .5)), zoomp=.10 * p, extra=sway)
    if big and v < .05:          # andhere mein saya bohat halka
        f = f * .9 + shoot(up("house"), cx + hx, cy + hy, w, D, par=(-90 * (p - .5), 34 * (p - .5)), zoomp=.10 * p, extra=sway) * .1
    g = f.mean(2, keepdims=True)
    f = f * np.float32((1.02, .86, .8)) * .82
    f = f + (g * .55 + f * .75) * np.float32((1.7, 1.45, 1.25)) * v * .92
    if big:                      # laal aankhein bijli ke baad bhi kuch der
        e = ss(4.2, 4.5, t) * (1 - ss(5.0, 5.3, t))
        s = 2050 / 2184
        for ex, ey in ((998, 399), (1169, 397)):
            X, Y = s2(cx + hx, cy + hy, w, 455 + (ex + 0) * s, 60 + ey * s)
            f = glow(f, X, Y, 15, (30, 20, 235), .8 * e)
            f = glow(f, X, Y, 4.2, (150, 130, 255), 1.2 * e)
    sky = once("sky", lambda: 1 - soft(ROOF, (3024, 5376), 30))
    for q, B in ((1.9, B2), (4.15, B1), (5.45, B3)):
        if 0 <= t - q < .34:
            ms = cv2.remap(sky, (cx + (xx - W / 2) * w / W).astype(np.float32), (cy + (yy - H / 2) * w / W).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., None]
            f = f * (1 - ms) + strike(f.copy(), t - q, B, .5 if q < 2 else 1.) * ms
    X, Y = s2(cx + hx, cy + hy, w, 2700, 1820)       # laltain
    k = flick(t)
    f = glow(f, X, Y + 8, 170 * 4000 / w, (28, 105, 235), .42 * k)
    f = glow(f, X, Y, 34 * 4000 / w, (60, 160, 255), .5 * k)
    gy = s2(cx, cy, w, 0, 2350)[1]
    f = over(f, mist(t, 42) * ss(gy - 330, gy + 60, yy) * .5, (150 + 90 * v, 118 + 80 * v, 92 + 70 * v))
    f = rain(f, t, 340, .42, lit=.4 + v * 1.4)
    if gy < H - 30:
        f = drops(f, t, max(gy, 380), H, 60, .45 + .3 * v)
    f = leaves(f, t, (-150 * (p - .2), 60 * p), dark=(8 + 22 * v, 6 + 17 * v, 5 + 13 * v))
    f = rain(f, t + 3, 60, .6, .2, 1.25, .5 + v)
    j = fl(t, [(4.15, 1.)]) * 7
    return shake(f, j * np.sin(t * 61), j * np.sin(t * 53 + 1)) * ss(0, .7, d)


# ---------------------------------------------------------------- 2 kamra
HP = [(2060, 1700), (2190, 1604), (2340, 1652), (2280, 1800), (2224, 1920), (2224, 2250), (1890, 2250), (1900, 2080), (1980, 1840)]


def bed_depth():
    d = np.zeros((378, 672), np.float32)
    for P, v, s in (([(0, 900), (5376, 900), (5376, 1750), (0, 1750)], .42, 90), ([(250, 1000), (4900, 1000), (4700, 2000), (250, 1700)], .6, 60), ([(0, 2500), (5376, 2500), (5376, 3024), (0, 3024)], .8, 160), ([(1850, 1620), (2400, 1620), (2300, 2300), (1850, 2300)], .78, 30), ([(0, 1500), (420, 1500), (420, 2700), (0, 2700)], .95, 24)):
        d = np.maximum(d, soft([(x / 8, y / 8) for x, y in P], (378, 672), s / 8, 1.) * v)
    return d


def beam(f, t, x0, y0, sc, a, col=(255, 205, 160)):
    """khirki se aati roshni ki kiranein"""
    m = np.zeros((H // 2, W // 2), np.uint8)
    for j in range(5):
        u = x0 + (j - 2) * 62 * sc
        cv2.fillPoly(m, [np.int32(np.float32([(u - 21 * sc, y0), (u + 21 * sc, y0), (u - (430 - j * 60) * sc + 90 * sc, y0 + 1000 * sc), (u - (560 - j * 60) * sc - 60 * sc, y0 + 1000 * sc)]) / 2)], 120 + 20 * (j % 2))
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 9), (W, H)).astype(np.float32) / 255
    m *= (1 - ss(y0 + 150 * sc, y0 + 950 * sc, yy)) * (.55 + .7 * mist(t, 16))
    return f + m[..., None] * np.float32(col) * a


def s2_(t, i):
    d = t - TL["s2"]
    p = ss(-.2, 3.7, d)
    cx, cy, w = lerp(2950, 2230, p), lerp(1290, 1790, p), lerp(4700, 2250, p)
    hx, hy = hand(t, 2.)
    v = fl(t, FLASH[3:4])

    def ex(mx, my):
        b = np.exp(-((mx - 2750) / 1500) ** 2 - ((my - 1250) / 420) ** 2)
        my = my + b * 17 * np.sin(d * 2 * np.pi * .42)
        k = np.exp(-((mx - 2100) / 170) ** 2) * ss(1800, 2120, my) * (1 - ss(2260, 2330, my))
        tw = np.exp(-((d - 2.35) / .1) ** 2) * 1.2 + np.exp(-((d - 2.75) / .09) ** 2)
        return mx + k * (9 * np.sin(d * 1.5) + 34 * tw), my + k * 26 * tw
    f = shoot(up("bedhand"), cx + hx, cy + hy, w, once("bd", bed_depth), par=(70 * (p - .5), -26 * (p - .5)), zoomp=.14 * p, extra=ex)
    g = f.mean(2, keepdims=True)
    f = f * np.float32((1.0, .8, .74)) * .98 + (g * .4 + f * .8) * np.float32((1.5, 1.3, 1.15)) * v * .9
    X, Y = s2(cx, cy, w, 3600, 150)
    f = beam(f, t, X, Y, 4200 / w, .22 + .3 * v)
    f = glow(f, -60, 520, 520, (22, 84, 190), .2 * flick(t, 2))
    f = dust(f, t, 55, .4)
    return dust(f, t + 9, 10, .55, (120, 150, 190), big=True)


# ---------------------------------------------------------------- 3 ungliyan
FING = [((2060, 470), (2480, 400), 115), ((2060, 590), (2520, 800), 110), ((2070, 720), (2350, 1050), 105), ((2060, 820), (2130, 1160), 100), ((1760, 960), (2020, 1200), 130)]


def claw(t, curl, reach=0.):
    """har ungli alag murti hai. curl = 5 zaviye (degree)"""
    a = once("arm", lambda: cv2.resize(png("arm.png"), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    h, w = a.shape[:2]
    Y, X = once("armg", lambda: np.mgrid[0:h, 0:w].astype(np.float32))
    mx, my = X * 2, Y * 2
    ox, oy = mx.copy(), my.copy()
    for (b, e, r), c in zip(FING, curl):
        ux, uy = e[0] - b[0], e[1] - b[1]
        L = np.hypot(ux, uy)
        ux, uy = ux / L, uy / L
        al = (ox - b[0]) * ux + (oy - b[1]) * uy
        pe = np.abs(-(ox - b[0]) * uy + (oy - b[1]) * ux)
        m = ss(-60, 130, al) * (1 - ss(r * .75, r * 1.3, pe - np.maximum(0, al) * .06)) * (al < L + 160)
        for q, jt in ((.0, .55), (.5, .75)):            # do jor
            jx, jy = b[0] + ux * L * q, b[1] + uy * L * q
            th = np.deg2rad(-c * jt) * m * ss(L * q - 50, L * q + 90, al)
            dx, dy = mx - jx, my - jy
            mx, my = jx + dx * np.cos(th) - dy * np.sin(th), jy + dx * np.sin(th) + dy * np.cos(th)
    return cv2.remap(a, (mx / 2).astype(np.float32), (my / 2).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)


def s3(t, i):
    d = t - TL["s3"]
    p = ss(0, 3.4, d)
    cx, cy, w = lerp(2330, 2290, p), lerp(1990, 2010, p), lerp(2000, 1640, p)
    hx, hy = hand(t, 2.4)

    def ex(mx, my):
        k = ss(1850, 2180, my) * np.exp(-((mx - 2080) / 210) ** 2) * (1 - ss(2270, 2340, my))
        tw = sum(np.exp(-((d - q) / .07) ** 2) for q in (1.15, 2.3, 2.95))
        return mx + k * (8 * np.sin(d * 2) - 26 * tw), my + k * 20 * tw
    f = shoot(up("bedhand"), cx + hx, cy + hy, w, once("bd", bed_depth), par=(26 * (p - .5), 0), zoomp=.05 * p, extra=ex)
    f = f * np.float32((.98, .78, .72)) * .92
    f = glow(f, 260, -120, 560, (120, 78, 46), .42)
    K = [keys(np.array([d]), [(0, -26), (q, -30), (q + .3, 8, "o"), (2.3, 4), (3.0, 22), (3.5, 27)])[0] + 2.5 * np.sin(d * 5 + j) for j, q in enumerate((1.0, 1.22, 1.44, 1.66, .85))]
    s = lerp(1.02, 1.12, p) * 2
    c = claw(t, K)[:, ::-1]
    X = keys(np.array([d]), [(0, 2500), (.45, 2450), (1.25, 1770, "o"), (2.1, 1730), (2.9, 1440), (3.5, 1385)])[0]
    Y = lerp(700, 640, p) + 9 * np.sin(d * 1.9)
    L = relight((.62, .56, .58), (150, 108, 74), (.1, .085, .085), (-.75, -.66), 20)
    f, A = place(f, c, X, Y, s / 2, L, rot=-13 + 3 * np.sin(d * 1.1), anchor=(.28, .47))
    f = over(f, mist(t, 24) * ss(420, 800, yy) * .34, (92, 66, 50))
    return dust(f, t, 34, .34)


# ---------------------------------------------------------------- 4, 5 kirdar
def blurbg(k, s):
    def g():
        m = cv2.resize(up(k), None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
        return cv2.GaussianBlur(m, (0, 0), s)
    return once((k, s), g)


def frame(k, i):
    F = once("f" + k, lambda: sorted(glob.glob(f"fr/{k}/frame_*.png")))
    return png(F[min(max(i, 0), len(F) - 1)])


def shadow(f, spr, x, y, s, anc, off, a, bl=26):
    h, w = spr.shape[:2]
    M = np.float32([[s / 4, 0, 0], [0, s / 4, 0]])
    M[:, 2] = np.float32(((x + off[0]) / 4, (y + off[1]) / 4)) - M[:, :2] @ np.float32((w * anc[0], h * anc[1]))
    m = cv2.warpAffine(spr[..., 3], M, (W // 4, H // 4))
    m = cv2.resize(cv2.GaussianBlur(m, (0, 0), bl / 4), (W, H))
    return f * (1 - m[..., None] * a)


def s4(t, i):
    d = t - TL["s4"]
    p = ss(-.2, 4.4, d)
    v = fl(t, FLASH[4:5])
    hx, hy = hand(t, 3.)
    f = shoot(blurbg("bedhand", 7), 900 + 30 * p, 250, lerp(720, 640, p)) * np.float32((.72, .6, .56)) * .8 * (1 + 1.4 * v)
    k = flick(t, 1)
    f = glow(f, 1650 + 10 * np.sin(t * 1.6), 180, 250, (26, 104, 240), .5 * k)
    f = glow(f, 1650 + 10 * np.sin(t * 1.6), 180, 60, (70, 170, 255), .75 * k)
    spr = frame("dadi3", int(round(d * FPS)))
    s = lerp(.74, .9, p)
    x, y, an = lerp(800, 770, p) + hx, 396 + hy, (729 / spr.shape[1], 742 / spr.shape[0])
    f = shadow(f, spr, x, y, s * 1.06, an, (-130 + 14 * np.sin(t * 1.6), 30), .55)
    L = relight(np.float32((.6, .83, 1.08)) * k, np.float32((40, 120, 235)) * .8 * k + np.float32((190, 130, 80)) * v, (.36, .285, .27), (.8, -.25), 22)
    f, A = place(f, spr, x, y, s, L, anchor=an)
    f = f * (1 + np.float32((.5, .36, .26)) * v)
    f = dust(f, t, 46, .42, (120, 180, 230))
    f = breath(f, t, [TL["s4"] + .1, VO["d1"] + .25, VO["d1"] + 1.4, VO["d1"] + 2.6], x - 150 * s, y + 120 * s, -130, -46, .15)
    return dust(f, t + 4, 9, .6, (70, 130, 210), big=True)


def s5(t, i):
    d = t - TL["s5"]
    p = ss(-.1, 3.4, d)
    v = fl(t, FLASH[5:6])
    hx, hy = hand(t, 4.5)
    tr = 2.2 * np.sin(t * 47) * (.4 + p)
    f = shoot(blurbg("bedhand", 6), 800 - 16 * p, 112, lerp(500, 455, p)) * np.float32((.86, .62, .56)) * .72 * (1 + 1.5 * v)
    f = beam(f, t, 1750, -60, 1.15, .24 + .4 * v)
    spr = frame("hamz3", int(round(d * FPS)))
    s = lerp(1.0, 1.2, p)
    x, y, an = lerp(1130, 1170, p) + hx + tr, lerp(380, 400, p) + hy, (696 / spr.shape[1], 492 / spr.shape[0])
    f = shadow(f, spr, x, y, s, an, (120, 40), .5)
    L = relight((1.0, .84, .78), np.float32((215, 160, 110)) * (.75 + 1.1 * v), (.34, .26, .25), (.72, -.5), 20)
    f, A = place(f, spr, x, y, s, L, anchor=an)
    f = f * (1 + np.float32((.5, .36, .26)) * v)
    f = breath(f, t, [TL["s5"] + .3, TL["s5"] + 1.0, TL["s5"] + 1.6, TL["s5"] + 2.2, TL["s5"] + 2.75], x - 70 * s, y + 92 * s, -170, -22, .2)
    f = dust(f, t, 40, .36)
    return shake(f, 0, 0, .5 * np.sin(t * 2.1), 1.02)


# ---------------------------------------------------------------- 6 charpai ke neeche
def ub():
    m = up("underbed").astype(np.float32)
    a = soft([(2860, 1180), (2960, 950), (3180, 800), (3420, 810), (3640, 960), (3790, 1250), (3830, 1600), (3740, 2060), (3640, 2430), (3440, 2560), (3230, 2510), (3080, 2230), (2880, 1900), (2820, 1580)], m.shape, 22, 4)
    F = cv2.resize(np.dstack([m * a[..., None], a])[700:2700, 2650:4000], None, fx=.8, fy=.8, interpolation=cv2.INTER_AREA)
    z = soft([(2745, 900), (2960, 745), (3650, 745), (3960, 1000), (4010, 2540), (3400, 2640), (2745, 2560)], m.shape, 14, 4)
    return (m * (1 - z[..., None])).clip(0, 255).astype(np.uint8), F


def s6(t, i):
    d = t - TL["s6"]
    p = ss(0, 3.7, d)
    cx, cy, w = lerp(2700, 3150, p), lerp(1560, 1660, p), lerp(4100, 2350, p)
    hx, hy = hand(t, 2.5)
    v = fl(t, FLASH[6:7])
    base, F = once("ub", ub)

    def ex(mx, my):
        k = np.exp(-((mx - 2350) / 330) ** 2) * ss(1250, 2100, my)
        tw = sum(np.exp(-((d - q) / .07) ** 2) for q in (1.0, 2.3, 2.62))
        return mx + k * (6 * np.sin(d * 3) + 22 * tw), my + k * 9 * np.sin(d * 5) * .4
    f = shoot(base, cx + hx, cy + hy, w, extra=ex)
    f = f * np.float32((1.0, .82, .76)) * (.8 + .9 * v)
    # chehra
    jaw = 190 * ss(3.2, 3.42, d) + 46 * ss(2.62, 2.8, d)
    if jaw > 1:
        h_, w_ = F.shape[:2]
        Y, X = np.mgrid[0:h_, 0:w_].astype(np.float32)
        j = jaw * .8 * np.exp(-((X - 540) / 420) ** 2)
        y0 = 1085 + 26 * ((X - 540) / 300) ** 2 * -1
        q = np.where(Y < y0, Y, np.where(Y < y0 + j + 26, y0 + (Y - y0) * 26 / (j + 26), Y - j))
        F = cv2.remap(F, X, q.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    e = ss(1.15, 2.25, d)
    ro = keys(np.array([d]), [(0, 5), (2.3, 3), (2.36, -9, "f"), (2.62, -9), (2.69, -24, "f"), (3.3, -25), (3.4, -18, "f"), (3.7, -18)])[0]
    px, py = lerp(3820, 3330, e), lerp(1760, 1690, e) + 12 * np.sin(d * 2)
    sc = lerp(.84, 1.06, e) * (1 + .16 * ss(3.15, 3.6, d)) / .8 * W / w
    x, y = s2(cx + hx, cy + hy, w, px, py)
    lum = (.5 * e ** 1.5 + .24 * ss(2.9, 3.3, d)) * (1 + .25 * v)
    anc = (544 / F.shape[1], 800 / F.shape[0])
    spr = F.copy()
    spr[..., :3] *= np.float32((1.06, .9, .84)) * lum
    f, _ = place(f, spr, x, y, sc, None, rot=ro, anchor=anc)
    o = ss(.62, .78, d) * (0 if .98 < d < 1.05 else 1)          # aankhein khulti hain, ek dafa jhapakti hain
    a = np.deg2rad(ro)
    for X0, Y0 in ((3062, 1512), (3514, 1460)):
        u, q = ((X0 - 2650) * .8 - 544) * sc, ((Y0 - 700) * .8 - 800) * sc
        X, Y = x + u * np.cos(a) - q * np.sin(a), y + u * np.sin(a) + q * np.cos(a)
        f = glow(f, X, Y, 30 * sc + 6, (26, 16, 225), .9 * o)
        f = glow(f, X, Y, 6.5 * sc + 1.5, (165, 150, 255), 1.4 * o)
    f = over(f, mist(t, 20) * ss(500, 816, yy) * .3, (80, 58, 46))
    j = 12 * np.exp(-max(0, d - 2.64) * 12) * (d > 2.64) + 16 * ss(3.2, 3.6, d)
    return shake(dust(f, t, 30, .3), j * np.sin(t * 67), j * np.sin(t * 59 + 1), 0, 1.02)


# ---------------------------------------------------------------- 7 hamla
def lines(f, t, i, a, col=(20, 12, 60)):
    r = np.random.default_rng(i)
    m = np.zeros((H, W), np.uint8)
    for th in r.uniform(0, 2 * np.pi, 110):
        s, q = r.uniform(.42, .95), r.uniform(.004, .02)
        P = [(W / 2 + np.cos(th) * s * W / 2, H / 2 + np.sin(th) * s * H / 1.6)] + [(W / 2 + np.cos(th + k * q) * 1500, H / 2 + np.sin(th + k * q) * 1500) for k in (-1, 1)]
        cv2.fillPoly(m, [np.int32(P)], int(r.uniform(90, 255)), cv2.LINE_AA)
    return over(f, m.astype(np.float32) / 255 * a, col)


def zoomblur(f, a, c=(W / 2, H * .5)):
    """har dafa dugna: 16 tehein sirf 4 dafa mein, is liye lakeerein dohri nahi dikhti"""
    for j in range(4):
        f = (f + cv2.warpAffine(f, cv2.getRotationMatrix2D(c, 0, 1 + a / 2 ** (j + 1)), (W, H), borderMode=cv2.BORDER_REFLECT)) / 2
    return f


def s7(t, i):
    d = t - TL["s7"]
    k = int(round(d * FPS))
    f = np.zeros((H, W, 3), np.float32) + np.float32((10, 6, 26)) + np.exp(-((xx - W / 2) ** 2 + (yy - H / 2) ** 2) / (2 * 620 ** 2))[..., None] * np.float32((24, 14, 92)) * (1 + .5 * np.sin(t * 40))
    f = lines(f, t, i, .8, (70, 40, 190) if i % 2 else (8, 5, 14))
    if d < .62:
        q = d / .62
        spr = frame("grin", k)
        s = lerp(.55, 1.75, q ** 1.7)
        L = relight((1.12, 1.0, 1.02), (60, 40, 255), (.42, .34, .44), (-.5, -.8), 26)
        f, _ = place(f, spr, W / 2 + 60 * np.sin(d * 34), H * .46 + 40 * np.sin(d * 27), s, L, rot=6 * np.sin(d * 21), anchor=(.498, .44))
        f = zoomblur(f, .02 + .09 * q)
    else:
        q = float(np.clip((d - .62) / 1.06, 0, 1))
        spr = once("leap", lambda: png("leap.png"))
        s = lerp(.5, 1.0, ss(0, .3, q)) + 9.5 * ss(.42, 1., q) ** 2.4
        L = relight((1.15, 1.02, 1.04), (60, 40, 255), (.4, .33, .42), (.5, -.8), 24)
        f, _ = place(f, spr, W / 2 + 30 * np.sin(d * 40), H * lerp(.5, .5, q) + 24 * np.sin(d * 33), s, L, rot=5 * np.sin(d * 25), anchor=(1358 / 2688, 715 / 1512))
        f = zoomblur(f, .04 + .16 * q)
    if k in (0, 15):                      # impact frame
        g = f.mean(2, keepdims=True)
        f = np.repeat(np.where(g > 70, 8., 250.), 3, 2) * np.float32((.92, .9, 1.))
    j = 30 * (1 - .4 * min(1, d))
    return shake(f, j * np.sin(t * 91), j * np.sin(t * 77 + 2), 2.2 * np.sin(t * 63), 1.07)


# ---------------------------------------------------------------- 8 khaatma
def s8base():
    b = up("bedhand").astype(np.float32)
    m = soft(HP, b.shape, 11, 2)[..., None]
    fill = np.roll(b, -370, 1)
    k = cv2.GaussianBlur(cv2.dilate((b.max(2) > 46).astype(np.uint8) * 255, np.ones((9, 9), np.uint8)), (0, 0), 2).astype(np.float32)[..., None] / 255
    Y = np.arange(b.shape[0], dtype=np.float32)[:, None, None]
    m2 = m * np.where(Y > 1860, k, 1.)          # charpai ke neeche sirf haath, kaala dabba nahi
    h = np.dstack([b * m2, m2[..., 0]])[1560:2320, 1780:2460]
    return (b * (1 - m) + fill * m).clip(0, 255).astype(np.uint8), h


def s8(t, i):
    d = t - TL["s8"]
    p = ss(.2, 4.6, d)
    cx, cy, w = lerp(2330, 2600, p), lerp(1830, 2180, p), lerp(2500, 2150, p)
    hx, hy = hand(t, 2.)
    v = fl(t, FLASH[7:])
    base, h = once("s8", s8base)

    def ex(mx, my):
        b = np.exp(-((mx - 2300) / 520) ** 2 - ((my - 1450) / 230) ** 2)
        q = np.exp(-max(0, d - .3) * 5) * np.sin(max(0, d - .3) * 26) * (d > .3)
        br = np.sin(d * 2 * np.pi * 1.3) * (d > .5)
        return mx + b * 34 * q, my + b * (30 * q + 7 * br)
    f = shoot(base, cx + hx, cy + hy, w, extra=ex)
    if d < .52:                           # haath jhatke se andar
        q = ss(.2, .42, d) ** 1.3
        s = W / w
        x, y = s2(cx + hx, cy + hy, w, 1780 + 120 * q, 1560 - 760 * q)
        spr = h.copy()
        M = np.float32([[s, 0, x], [0, s, y]])
        o = cv2.warpAffine(spr, M, (W, H))
        if q > 0:
            o = cv2.blur(o, (1, int(1 + 60 * np.sin(np.pi * min(1, q)))))
        cl = ss(s2(cx + hx, cy + hy, w, 0, 1625)[1] - 5, s2(cx + hx, cy + hy, w, 0, 1640)[1] + 5, yy)[..., None] if q > 0 else 1.
        o = o * cl
        f = f * (1 - o[..., 3:]) + o[..., :3]
    f = f * np.float32((1.0, .8, .74)) * (.8 + .5 * v)
    f = glow(f, 1750, -150, 620, (110, 72, 42), .34)
    o = ss(1.95, 2.35, d) * (1 - ss(3.95, 4.1, d)) * (0 if 3.0 < d < 3.12 else 1)     # andhere mein do aankhein
    X, Y = s2(cx + hx, cy + hy, w, 3010, 2360)
    for q in (-1, 1):
        f = glow(f, X + q * 46, Y - q * 6, 24, (24, 15, 220), .85 * o)
        f = glow(f, X + q * 46, Y - q * 6, 5.5, (160, 145, 255), 1.4 * o)
    f = over(f, mist(t, 18) * ss(520, 816, yy) * .28, (80, 58, 46))
    return dust(f, t, 34, .32) * ss(0, .12, d) * (1 - ss(4.1, 4.55, d))


def scene(t, i):
    if TL["blk"] <= t < TL["s8"]:
        return np.zeros((H, W, 3), np.float32)
    for k, fn in (("s8", s8), ("s7", s7), ("s6", s6), ("s5", s5), ("s4", s4), ("s3", s3), ("s2", s2_), ("s1", s1)):
        if t >= TL[k] - 1e-6:
            return fn(t, i)
