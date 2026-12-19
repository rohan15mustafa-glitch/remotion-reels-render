# 10 sec: sheet wala Hamza. Qanoon: kisi tasveer ko tedha mera nahi khenchna. Sirf badalna, hilana, poora ghumana, uniform naap.
_P = {}


def once(k, f):
    if k not in _P:
        _P[k] = f()
    return _P[k]


def spr(k):
    return once(k, lambda: png(k + ".png"))


def house():
    return once("house", lambda: cv2.imread("house.jpg"))


def spring(d, f=15., k=9.):
    """0 -> 1, thora aage nikal kar thehrta hai"""
    return 0. if d <= 0 else float(1 - np.exp(-k * d) * np.cos(f * d))


# ------------------------------------------------ chehra: asal drawing + munh ka hissa + palak + putli
YY, XX = np.mgrid[0:840, 0:600].astype(np.float32)
EYES = ((226., 360.), (374., 360.))


def ell(cx, cy, rx, ry, f=.12):
    return np.clip((1 - np.hypot((XX - cx) / rx, (YY - cy) / ry)) / f + .5, 0, 1)[..., None]


def head(base, mouth=None, lid=0., look=(0., 0.), bulge=0.):
    key = (base, mouth, round(lid, 2), round(look[0]), round(look[1]), round(bulge, 2))
    if key in _P:
        return _P[key]
    o = spr("h_" + base).copy()
    if mouth and mouth != base:
        m = ell(300, 553, 104, 72, .2) * (o[..., 3:] > .98)
        o = o * (1 - m) + spr("h_" + mouth) * m
    skin = np.median(o[395:415, 285:315, :3].reshape(-1, 3), 0)
    if base in ("fear", "yell", "worry"):
        E = [((504 - 522.5) * 4 + 300, 358.), ((541 - 522.5) * 4 + 300, 358.)] if base == "fear" else [((656 - 675) * 4 + 300, 358.), ((694 - 675) * 4 + 300, 358.)] if base == "yell" else [((1214.3 - 1231) * 4.56 + 300, 360.), ((1247.6 - 1231) * 4.56 + 300, 360.)]
        src = o.copy()
        for ex, ey in E:
            if look != (0., 0.):
                w = np.float32((232, 240, 246, 1.))
                iris = ell(ex, ey, 25, 25, .12)
                o = o * (1 - iris) + w * iris
                M = np.float32([[1, 0, look[0]], [0, 1, look[1]]])
                q = cv2.warpAffine(src * ell(ex, ey, 24, 24, .12), M, (600, 840))
                a = cv2.warpAffine(ell(ex, ey, 24, 24, .12)[..., 0], M, (600, 840))[..., None] * ell(ex, ey, 36, 36, .06)
                o = o * (1 - a) + q * ell(ex, ey, 36, 36, .06)
            if bulge:
                z = 1 + bulge
                q = cv2.warpAffine(o, np.float32([[z, 0, ex * (1 - z)], [0, z, ey * (1 - z)]]), (600, 840), flags=cv2.INTER_CUBIC)
                a = ell(ex, ey, 45 * z, 45 * z, .06)
                o = o * (1 - a) + q * a
    else:
        E = EYES if base == "calm" else ()
        E = [(218., 360.), (382., 360.)] if base == "calm" else E
    if lid > .02:
        for ex, ey in E:
            r = 47 * (1 + bulge)
            yl = ey - r * .8 + r * 1.35 * lid + 9 * (1 - ((XX - ex) / r) ** 2) * (lid - .3)
            a = ell(ex, ey, r * 1.04, r * .96, .06) * np.clip(yl - YY + .5, 0, 1)[..., None]
            o = o * (1 - a) + np.float32((*skin * .95, 1.)) * a
            ln = ell(ex, ey, r * .98, r * 1.1, .05) * np.clip(4.2 - np.abs(YY - yl), 0, 1)[..., None]
            o = o * (1 - ln) + np.float32((14, 16, 22, 1.)) * ln
    if len(_P) > 160:
        for k in [k for k in _P if isinstance(k, tuple) and len(k) == 6][:60]:
            del _P[k]
    _P[key] = o
    return o


def blink(t, ts):
    """band hona tez, khulna zara aahista (2 + 1 + 3 frame)"""
    v = 0.
    for q in ts:
        d = (t - q) * FPS
        if 0 <= d < 7:
            v = max(v, (.45, 1., 1., .7, .4, .15, 0)[int(d)])
    return v


def closeup(f, hd, x, y, s, rot, L, t, by=0.):
    """x,y = aankhon ke beech ki jagah. Jism alag, sar alag, gardan se ghoomta hai"""
    b = spr("p_body")
    r = 3.05 * 4 / 8 * s
    br = 3 * np.sin(t * 2.4)
    f, _ = place(f, b, x, y + by + br, r, L, anchor=((81 - 24) * 8 / b.shape[1], (39 - 8) * 8 / b.shape[0]))
    a = np.deg2rad(rot)
    px, py = x, y + (735 - 360) * s + br                    # gardan ka jor
    dx, dy = 0., -(735 - 360) * s
    X, Y = px + dx * np.cos(a) - dy * np.sin(a), py + dx * np.sin(a) + dy * np.cos(a)
    f, A = place(f, hd, X, Y, s, L, rot=rot, anchor=(.5, 360 / 840))
    return f


def ground(f, x, y, r, a=.55):
    return f * (1 - a * np.exp(-((xx - x) / r) ** 2 - ((yy - y) / (r * .13)) ** 2))[..., None]


WARM = lambda k: relight(np.float32((.66, .86, 1.04)) * k, np.float32((60, 130, 215)) * k, (.5, .46, .46), (-.75, -.45), 14)
COLD = lambda k: relight(np.float32((1.0, .86, .8)) * k, np.float32((215, 165, 115)) * k, (.46, .38, .37), (.75, -.5), 16)


# ------------------------------------------------ 1 charpai par baitha, chaunkta hai
def room(cx, cy, w, t):
    def ex(mx, my):                                     # sirf parda hilta hai
        m = np.exp(-((mx - 2830) / 190) ** 2 - ((my - 1480) / 420) ** 2) * ss(1050, 1700, my)
        return mx + m * 30 * np.sin(t * 2.2 + my / 170), my
    f = shoot(up("room"), cx, cy, w, extra=ex) * np.float32((.98, .86, .8)) * .92
    X, Y = s2(cx, cy, w, 1660, 1330)                    # taaq ka diya
    return glow(f, X, Y, 330 * 3600 / w, (22, 88, 200), .3 * flick(t))


def sh1(t, i):
    d = t
    p = ss(0, 2.4, d)
    cx, cy, w = lerp(1960, 1800, p), lerp(1790, 1720, p), lerp(3700, 3000, p)
    f = room(cx, cy, w, t)
    hop = spring(d - 1.5) if d > 1.5 else 0
    X, Y = s2(cx, cy, w, 1500, 2270)
    s = 1.5 * W / w
    f = ground(f, X, Y - 14, 420 * W / w, .6)
    y = Y - (26 * np.exp(-max(0, d - 1.5) * 9) * abs(np.sin((d - 1.5) * 15)) if d > 1.5 else 0)
    f, _ = place(f, spr("p_sit"), X, y, s * (1 + .004 * np.sin(d * 2.4)), WARM(flick(t)), rot=.5 * np.sin(d * 1.3) + 2.2 * hop, anchor=(.49, .985))
    return dust(f, t, 46, .4)


# ------------------------------------------------ 2 qareeb se: bolta hai, sar tedha, aankhein phatti hain
#          (kab, chehra, munh)
TALK = [(0, "worry", "worry"), (.5, "fear", "fear"), (.62, "fear", "yell"), (.75, "fear", "fear"), (.87, "fear", "worry"), (1.0, "fear", "fear"), (1.12, "fear", "yell"), (1.29, "fear", "fear"), (1.42, "fear", "worry"),
        (1.85, "yell", "fear"), (1.95, "yell", "yell"), (2.12, "yell", "fear"), (2.24, "yell", "yell"), (2.45, "yell", "fear"), (2.58, "yell", "yell")]


def sh2(t, i):
    d = t - TL["s2"]
    b, m = [(b, m) for a, b, m in TALK if d >= a - 1e-6][-1]
    rot = keys(np.array([d]), [(0, 0), (.35, 0), (.7, -7, "o"), (1.45, -7), (1.8, 9, "o"), (3.0, 10)])[0] + .6 * np.sin(d * 3)
    lx = keys(np.array([d]), [(0, 0), (.12, 0), (.2, -11, "f"), (.5, -11), (.6, 10, "f"), (1.35, 10), (1.45, -9, "f"), (1.75, -9), (1.83, 0, "f"), (3., 0)])[0]
    bu = .24 * spring(d - 1.85, 17, 8) if d > 1.85 else 0.
    tr = (1.6 if d > 1.85 else .5) * np.sin(t * 44)
    if d > 1.85:
        lx += 2.2 * np.sin(t * 50)
    p = ss(0, 3, d)
    zo = lerp(.86, .95, p) + (.14 * spring(d - 1.85, 13, 8) if d > 1.85 else 0)
    f = cv2.GaussianBlur(shoot(up("room"), 2500 - 60 * p, 1500, lerp(2500, 2300, p)), (0, 0), 9) * np.float32((.95, .8, .74)) * .72
    f = glow(f, 250, 250, 260, (24, 96, 220), .42 * flick(t))
    hd = head(b, m, blink(d, (.3, 1.4)), (lx, 0.), bu)
    f = closeup(f, hd, W / 2 + 20 + tr, 352 + 8 * np.sin(d * 1.7), zo, rot, WARM(flick(t) * 1.05), t)
    return dust(f, t, 34, .36)


# ------------------------------------------------ 3 khara, phir peeche hatta hai
def sh3(t, i):
    d = t - TL["s3"]
    p = ss(0, 1.7, d)
    cx, cy, w = lerp(3350, 3250, p), lerp(2010, 1990, p), lerp(4100, 3700, p)
    f = room(cx, cy, w, t)
    s = 1.5 * W / w
    k = d - .72
    if k < 0:                                           # sahma hua, halki kapkapi; aakhri 3 frame tayyari (neeche jhukna)
        an = ss(-.13, 0, k)
        X, Y = s2(cx, cy, w, 3560, 2860)
        f = ground(f, X, Y - 8, 250 * W / w)
        f, A = place(f, spr("p_clasp"), X + 1.5 * np.sin(t * 46), Y + 12 * an, s, WARM(flick(t)), rot=3 * an, anchor=(.52, .985))
    else:
        e = spring(k, 11, 8)
        X, Y = s2(cx, cy, w, lerp(3560, 3180, e), 2860)
        f = ground(f, X, Y - 8, 330 * W / w)
        hp = 34 * np.sin(np.pi * np.clip(k / .2, 0, 1))
        n = spr("p_back")
        if k < .09:                                     # 2 frame ki raftaar wali lakeer
            n = once("bk_smear", lambda: cv2.blur(spr("p_back"), (90, 1)))
        f, A = place(f, n, X + 1.6 * np.sin(t * 50), Y - hp, s, WARM(flick(t)), rot=-7 * np.exp(-k * 6), anchor=(.55, .985))
    return dust(f, t, 40, .38)


# ------------------------------------------------ 4 bhaagta hai
def sh4(t, i):
    d = t - TL["s4"]
    wx = 1250 + 1500 * d                                # zameen par us ki jagah
    cx = wx + lerp(620, 120, ss(0, 1.7, d))
    w = 3000
    cy = 2330 + 9 * np.sin(d * 19)
    f = shoot(house(), cx, cy, w) * np.float32((1.05, .9, .84)) * .95
    sp = 1500 / 24 * W / w
    f = cv2.blur(f, (int(sp * .45), 1))                 # camera ki raftaar
    c = int(d * FPS) // 4                               # har pose 4 frame
    u = (d * FPS % 4) / 4
    k = ("p_runb", "p_runa")[c % 2]
    hop = (26 * u if c % 2 == 0 else 26 + 44 * np.sin(np.pi * u) - 26 * u)
    X, Y = s2(cx, cy, w, wx, 2890)
    s = 1.0 * W / w
    f = ground(f, X, Y - 6, 300 * W / w * (1 - .25 * (c % 2)), .55)
    f, A = place(f, spr(k), X, Y - hop * W / w * 1.4, s, COLD(1.), rot=(1.5 if c % 2 else -1), anchor=((.5, .985) if c % 2 == 0 else (.44, .985)))
    for j in range(5):                                  # qadam ki dhool
        q = (d * FPS / 8 - j * .25) % 1
        f = over(f, np.exp(-((xx - (X - 130 - 420 * q)) / (40 + 90 * q)) ** 2 - ((yy - (Y - 20 - 34 * q)) / (14 + 34 * q)) ** 2) * .2 * (1 - q), (120, 118, 122))
    f = rain(f, t, 260, .34, .3)
    # samne se guzarte kaale khambe/patte: gehrai
    for j in range(3):
        x = (j * 1500 + 2600 - d * 3300) % 4500 - 900
        f = over(f, np.exp(-np.abs((xx - x - 30 * np.sin(yy / 160)) / 62) ** 4) * .93, (9, 7, 6))
    return f


# ------------------------------------------------ 5 cheekh
def sh5(t, i):
    d = t - TL["s5"]
    b = "fear" if d < .22 else "yell"
    m = "worry" if d < .22 else ("yell" if int(d * 12) % 5 else "fear")
    k = spring(d - .22, 15, 8)
    f = cv2.GaussianBlur(shoot(house(), 3500 + 90 * d, 1300, 2300), (0, 0), 10) * np.float32((1.1, .9, .82)) * .75
    v = fl(d, [(.25, .9)])
    f = f * (1 + 1.6 * v)
    rot = lerp(-5, 12, k) + .9 * np.sin(t * 38)
    z = .84 + .16 * k + .16 * ss(.3, 1.4, d)
    f = closeup(f, head(b, m, blink(d, (0.02,)), (3 * np.sin(t * 47) if k else 10, 0.), .3 * k), W / 2 - 10 + 3 * np.sin(t * 61), 372 + 3 * np.sin(t * 53), z, rot, COLD(1 + .5 * v), t)
    return rain(f, t, 200, .3, .3) * (1 - ss(1.28, 1.36, d))


def scene(t, i):
    for k, fn in (("s5", sh5), ("s4", sh4), ("s3", sh3), ("s2", sh2), ("s1", sh1)):
        if t >= TL[k] - 1e-6:
            return fn(t, i)
