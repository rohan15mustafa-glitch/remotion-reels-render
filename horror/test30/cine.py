"""30 sec ka cinematic test: gehrai wala camera, roshni, barish, bijli, rig wale kirdar.
python cine.py test out.jpg <sec>..   |   python cine.py <k> <n>"""
import glob, json, os, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from act import TL, VO, FPS, ss, keys

cv2.setNumThreads(1)
W, H, BAR = 1920, 816, 132
N = int(TL["end"] * FPS)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
lerp = lambda a, b, p: a + (b - a) * p
FONT = os.environ.get("CAPFONT", "C:/Windows/Fonts/segoeuib.ttf")
_I = {}


def up(k, w=None):
    key = (k, w)
    if key not in _I:
        m = cv2.imread(f"up/{k}.jpg")
        if w:
            m = cv2.resize(m, (w, int(m.shape[0] * w / m.shape[1])), interpolation=cv2.INTER_AREA)
        _I[key] = m
    return _I[key]


def soft(poly, shape, s, k=8.):
    """naram kinare wala mask. s = dhundlapan px (poori tasveer ke px)"""
    h, w = int(shape[0] / k), int(shape[1] / k)
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [np.int32(np.float32(poly) / k)], 255)
    m = cv2.GaussianBlur(m, (0, 0), max(.6, s / k))
    return cv2.resize(m, (shape[1], shape[0]), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255


# ------------------------------------------------ gehrai wala camera
def shoot(im, cx, cy, w, depth=None, par=(0, 0), zoomp=0., extra=None, interp=cv2.INTER_LINEAR):
    """cx,cy = dekhne ki jagah (tasveer px), w = kitni chaurai. depth 0 = door, 1 = qareeb; par = qareeb wali cheez kitne screen px sarke"""
    s = w / W
    mx, my = cx + (xx - W / 2) * s, cy + (yy - H / 2) * s
    if depth is not None:
        dh, dw = depth.shape
        kx, ky = dw / im.shape[1], dh / im.shape[0]
        qx, qy = mx, my
        for _ in range(2):
            d = cv2.remap(depth, (qx * kx).astype(np.float32), (qy * ky).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            z = 1 / (1 + zoomp * d)
            qx = cx + (xx - W / 2) * s * z - par[0] * s * d
            qy = cy + (yy - H / 2) * s * z - par[1] * s * d
        mx, my = qx, qy
    if extra:
        mx, my = extra(mx, my)
    if s > 1.6:
        key = (id(im), "half")
        if key not in _I:
            _I[key] = cv2.resize(im, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
        return cv2.remap(_I[key], (mx * .5 - .25).astype(np.float32), (my * .5 - .25).astype(np.float32), interp, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    return cv2.remap(im, mx.astype(np.float32), my.astype(np.float32), interp, borderMode=cv2.BORDER_REFLECT).astype(np.float32)


def s2(cx, cy, w, x, y):
    """tasveer px -> screen px"""
    return W / 2 + (x - cx) * W / w, H / 2 + (y - cy) * W / w


def place(f, spr, x, y, s, light=None, al=1., rot=0., anchor=(.5, 1.)):
    """spr = premultiplied BGRA float. x,y anchor ki jagah"""
    h, w = spr.shape[:2]
    a = np.deg2rad(rot)
    M = np.float32([[s * np.cos(a), -s * np.sin(a), 0], [s * np.sin(a), s * np.cos(a), 0]])
    M[:, 2] = np.float32((x, y)) - M[:, :2] @ np.float32((w * anchor[0], h * anchor[1]))
    o = cv2.warpAffine(spr, M, (W, H), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR)
    if light is not None:
        o[..., :3] = light(o)
    A = o[..., 3:] * al
    return f * (1 - A) + o[..., :3] * al, A[..., 0]


def png(p):
    m = cv2.imread(p, -1).astype(np.float32)
    m[..., 3] /= 255
    m[..., :3] *= m[..., 3:]
    return m


def relight(key, rim, amb, L, rw=26, t=0.):
    """kirdar par roshni: andaruni gol pan + ek taraf ki roshan lakeer. L = roshni ki simt"""
    def g(o):
        a = o[..., 3]
        sm = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        b1, b2 = cv2.GaussianBlur(sm, (0, 0), rw / 4), cv2.GaussianBlur(sm, (0, 0), 26)
        hgt = b1 * .5 + b2
        gx, gy = cv2.Sobel(hgt, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(hgt, cv2.CV_32F, 0, 1, ksize=3)
        nd = cv2.resize(-(gx * L[0] + gy * L[1]), (W, H), interpolation=cv2.INTER_LINEAR)
        side = np.clip(nd * 2.2 + .5, 0, 1)[..., None]
        M = np.float32([[1, 0, -L[0] * rw * .42], [0, 1, -L[1] * rw * .42]])
        sh = cv2.warpAffine(a, M, (W, H))
        ed = cv2.GaussianBlur(np.clip(a - sh, 0, 1), (0, 0), 2.2)[..., None] * a[..., None]
        c = o[..., :3] * (np.float32(amb) * (1 - side) + np.float32(key) * side)
        return c + ed * np.float32(rim)
    return g


def over(f, m, col):
    m = m[..., None]
    return f * (1 - m) + np.float32(col) * m


def glow(f, x, y, r, col, a=1.):
    return f + np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r))[..., None] * np.float32(col) * a


# ------------------------------------------------ mahol
def fbm(seed, h=816, w=1920, n0=3):
    r = np.random.default_rng(seed)
    o, a = np.zeros((h, w), np.float32), 1.
    for n in (n0, n0 * 2, n0 * 4, n0 * 8, n0 * 16):
        g = np.pad(r.random((n, 2 * n), np.float32), 2, mode="wrap")
        q = cv2.resize(g, (w + 4 * w // (2 * n), h + 4 * h // n), interpolation=cv2.INTER_CUBIC)
        o += a * q[2 * h // n:2 * h // n + h, w // n:w // n + w]
        a *= .55
    return (o - o.min()) / (o.max() - o.min())


NA, NB = fbm(1), fbm(7)


def mist(t, sp=30.):
    a = np.roll(NA, int(t * sp), 1)
    b = np.roll(NB, -int(t * sp * .6), 1)
    return np.clip(a * b * 3.2 - .45, 0, 1)


RR = np.random.default_rng(5).random((900, 5))


def rain(f, t, n=420, a=.5, slant=.17, sp=1., lit=1.):
    """teen gehrai ki barish"""
    m = np.zeros((H, W), np.uint8)
    for i in range(n):
        x, y, z, p, q = RR[i]
        z = .35 + z ** 2 * 1.3
        L = 46 * z + 14
        Y = (y * (H + 300) + t * 2300 * sp * z * (.85 + .3 * p)) % (H + 300) - 150
        X = (x * (W + 500) - 250 + Y * slant + p * 60)
        cv2.line(m, (int(X * 8), int(Y * 8)), (int((X - L * slant) * 8), int((Y - L) * 8)), int(40 + 120 * min(1, z)), 1 if z < .9 else 2, cv2.LINE_AA, 3)
    return over(f, m.astype(np.float32) / 255 * a * (.55 + .45 * lit), (235, 215, 190))


def drops(f, t, y0, y1, n=60, a=.5):
    """zameen par chheente"""
    m = np.zeros((H, W), np.uint8)
    for i in range(n):
        p = (t * 3.1 + RR[i, 3] * 7) % 1
        c = int(t * 3.1 + RR[i, 3] * 7)
        r = np.random.default_rng(i * 977 + c)
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        s = .5 + (y - y0) / max(1, y1 - y0)
        cv2.ellipse(m, (int(x), int(y)), (int(3 + 17 * p * s), int(1 + 5 * p * s)), 0, 0, 360, int(150 * (1 - p)), 1, cv2.LINE_AA)
        if p < .35:
            for d in (-1, 1):
                cv2.line(m, (int(x), int(y)), (int(x + d * 9 * p * 3 * s), int(y - 16 * s * np.sin(p / .35 * np.pi))), 150, 1, cv2.LINE_AA)
    return over(f, m.astype(np.float32) / 255 * a, (240, 225, 205))


def bolt(t0, seed, x0, x1, y1):
    r = np.random.default_rng(seed)
    P = [(x0, -20.)]
    while P[-1][1] < y1:
        k = (P[-1][1] + 20) / (y1 + 20)
        P.append((lerp(x0, x1, k) + r.normal() * 46, P[-1][1] + r.uniform(22, 58)))
    B = []
    for i in range(2, len(P) - 2):
        if r.random() < .38:
            q, d = [P[i]], r.choice((-1, 1))
            for _ in range(r.integers(3, 7)):
                q.append((q[-1][0] + d * r.uniform(14, 60), q[-1][1] + r.uniform(14, 44)))
            B.append(q)
    return P, B


def strike(f, d, B, a=1.):
    """aasmani bijli ki lakeer"""
    if not 0 <= d < .34:
        return f
    v = a * (1 if d < .09 else .25 if d < .14 else 1 if d < .2 else max(0, 1 - (d - .2) / .14))
    m = np.zeros((H, W), np.uint8)
    cv2.polylines(m, [np.int32(B[0])], False, 255, 6, cv2.LINE_AA)
    for q in B[1]:
        cv2.polylines(m, [np.int32(q)], False, 190, 2, cv2.LINE_AA)
    m = m.astype(np.float32) / 255
    g = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 9), (W, H)) * 3.2
    f = f + g[..., None].clip(0, 1) * np.float32((255, 190, 130)) * v
    return f * (1 - m[..., None] * v) + m[..., None] * v * 255


def fl(t, ts):
    """bijli ki roshni: do jhatke, phir dheere bujhna"""
    v = 0.
    for q, g in ts:
        d = t - q
        if 0 <= d < 1.3:
            v = max(v, g * (1. if d < .085 else .22 if d < .15 else .95 if d < .22 else .95 * np.exp(-(d - .22) * 4.2)))
    return v


def flick(t, s=0.):
    return 1 + .08 * np.sin(t * 13 + s) + .06 * np.sin(t * 23.7 + s * 2) + .05 * np.sin(t * 5.3 + s)


def dust(f, t, n=60, a=.5, col=(170, 205, 230), big=False):
    m = np.zeros((H, W), np.float32)
    for i in range(n):
        x, y, z, p, q = RR[i + 200]
        X, Y = (x * W + t * (q - .4) * 46) % W, (y * H - t * (6 + 22 * p)) % H
        s = (9 + 24 * z) if big else (1.1 + 2.6 * z)
        g = (.12 if big else .5) * (.35 + .65 * abs(np.sin(t * (.5 + p) + i)))
        x0, x1, y0, y1 = int(max(0, X - 3 * s)), int(min(W, X + 3 * s + 1)), int(max(0, Y - 3 * s)), int(min(H, Y + 3 * s + 1))
        if x1 > x0 and y1 > y0:
            m[y0:y1, x0:x1] += g * np.exp(-((xx[y0:y1, x0:x1] - X) ** 2 + (yy[y0:y1, x0:x1] - Y) ** 2) / (2 * s * s))
    return f + (m * a)[..., None] * np.float32(col)


def breath(f, t, ts, x, y, dx, dy, a=.5):
    """thand mein munh ki bhaap"""
    for q in ts:
        d = t - q
        if 0 < d < 1.5:
            r = 16 + 105 * (1 - np.exp(-d * 1.7))
            cx, cy = x + dx * (1 - np.exp(-d * 1.5)), y + dy * d
            m = np.exp(-(((xx - cx) / (r * 1.4)) ** 2 + ((yy - cy) / r) ** 2)) * (.25 + 1.2 * mist(d * 2 + q * 5, 90)) * ss(0, .18, d) * (1 - ss(.5, 1.5, d)) * a
            f = over(f, m.clip(0, .8), (235, 222, 205))
    return f


LEAF = [(-70, 760, 520, 74, -.5), (-50, 860, 560, 80, -.12), (1990, 800, 600, 84, .42), (1980, 900, 520, 76, .1), (1900, -60, 420, 60, -.95)]


def leaves(f, t, off, dark=(9, 7, 6)):
    """samne kone ke kele ke patte: beech ki dandi, kate hue kinare, hawa mein jhoolte hue"""
    m = np.zeros((H, W), np.uint8)
    u = np.linspace(0, 1, 60)
    for i, (bx, by, L, wd, an) in enumerate(LEAF):
        sd = 1 if bx < W / 2 else -1
        a = (an if sd > 0 else -an) + .05 * np.sin(t * 1.7 + i * 1.3) - sd * 0
        th = a + sd * (.75 * u ** 1.6 + .07 * u * np.sin(t * 2.6 + i))
        x = bx + off[0] + np.cumsum(np.cos(th)) * L / 60 * sd
        y = by + off[1] + np.cumsum(np.sin(th) * sd) * L / 60 - 0
        nx, ny = -np.sin(th) * sd, np.cos(th)
        w_ = wd * np.sin(np.pi * np.clip(u * .95 + .05, 0, 1)) ** .6
        for q in (-1, 1):
            cut = 1 - .5 * (np.sin(u * 47 + i * 2 + q) > .93)
            P = np.r_[np.c_[x, y], np.c_[x + nx * q * w_ * cut + 10 * np.cos(th), y + ny * q * w_ * cut + 10][::-1]]
            cv2.fillPoly(m, [np.int32(P * 8)], 255, cv2.LINE_AA, 3)
    m = cv2.GaussianBlur(m, (0, 0), 3.6).astype(np.float32) / 255
    return over(f, m * .98, dark)


def shake(f, dx, dy, a=0., z=1.):
    M = cv2.getRotationMatrix2D((W / 2, H / 2), a, z)
    M[:, 2] += (dx, dy)
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def hand(t, a=3.):
    """haath mein pakre camera ki halki harkat"""
    return a * (np.sin(t * 1.3) + .5 * np.sin(t * 2.9 + 1)), a * (np.sin(t * 1.7 + 2) + .5 * np.sin(t * 3.3))


exec(open("shots30.py", encoding="utf-8").read())

# ------------------------------------------------ rang, dana, captions
VG = 1 - .5 * ss(.5, 1.2, np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2) * .78))[..., None]
GR = np.random.default_rng(1).normal(0, 1, (H + 160, W + 160)).astype(np.float32)
GR = cv2.GaussianBlur(GR, (0, 0), .8) * 6.5
CAP = [(VO["n1"], VO["n1"] + 2.0, "Us raat...", 0), (VO["n1"] + 2.0, VO["n1"] + 4.75, "hamare ghar ke peeche, koi khara tha.", 0), (VO["n2"], VO["n2"] + 2.9, "Aur mera haath, razai se bahar tha.", 0),
       (VO["d1"], VO["d1"] + 1.15, "Hamza...", 1), (VO["d1"] + 1.15, VO["d1"] + 3.1, "haath andar kar.", 1), (VO["h1"], VO["h1"] + 1.05, "Dadi?", 2), (VO["h1"] + 1.05, VO["h1"] + 2.6, "Neeche kaun hai?", 2),
       (VO["n3"], VO["n3"] + 1.6, "Aaj raat...", 0), (VO["n3"] + 1.6, VO["n3"] + 3.9, "haath, andar rakhna.", 0)]
CC = [(245, 240, 228), (190, 235, 215), (255, 206, 150)]
_c = {}


def finish(f, t, i):
    f = np.clip(f, 0, 400)
    b = cv2.resize(np.clip(f - 150, 0, 255), (W // 8, H // 8), interpolation=cv2.INTER_AREA)      # roshan jagah ki chamak
    f = f + cv2.resize(cv2.GaussianBlur(b, (0, 0), 7), (W, H)) * .55
    l = (f @ np.float32((.11, .59, .3)))[..., None] / 255                                           # saaye neele, roshni garam
    f = f * (1 + (np.float32((.16, .02, -.1)) * (1 - l) ** 2 + np.float32((-.1, .01, .08)) * np.clip(l, 0, 1)))
    f = 255 * (1 - np.exp(-np.clip(f, 0, None) / 255 * 1.42)) / (1 - np.exp(-1.42)) * VG
    g = np.random.default_rng(i // 2).integers(0, 160, 2)
    return f + GR[g[0]:g[0] + H, g[1]:g[1] + W, None]


def full(i):
    t = i / FPS
    o = np.zeros((1080, W, 3), np.uint8)
    o[BAR:BAR + H] = finish(scene(t, i), t, i).clip(0, 255).astype(np.uint8)
    for a, b, s, c in CAP:
        if a <= t < b:
            if s not in _c:
                im = Image.new("RGB", (W, BAR))
                ImageDraw.Draw(im).text((W / 2, 56), s, font=ImageFont.truetype(FONT, 50), fill=CC[c], anchor="mm")
                _c[s] = np.array(im)[..., ::-1]
            o[BAR + H:] = (_c[s] * min(1, (t - a) / .14, (b - t) / .1 + .1)).clip(0, 255).astype(np.uint8)
    return o


if __name__ == "__main__":
    if sys.argv[1] == "test":
        T = []
        z = float(os.environ.get("Z", ".333"))
        for x in sys.argv[3:]:
            try:
                m = full(int(round(float(x) * FPS)))
            except Exception:
                import traceback
                traceback.print_exc()
                m = np.zeros((1080, W, 3), np.uint8)
            m = cv2.resize(m, None, fx=z, fy=z, interpolation=cv2.INTER_AREA)
            cv2.putText(m, x, (5, 16), 0, .5, (0, 255, 255), 1, cv2.LINE_AA)
            T.append(m)
        c = int(os.environ.get("COLS", "3"))
        T += [T[0] * 0] * (-len(T) % c)
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[a:a + c]) for a in range(0, len(T), c)]), [1, 92])
    else:
        k, n = int(sys.argv[1]), int(sys.argv[2])
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-c:v", "libx264", "-threads", "2", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", f"seg{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(N * k // n, N * (k + 1) // n):
            p.stdin.write(full(i).tobytes())
        p.stdin.close()
        sys.exit(p.wait())
