"""Zinda scene aur darr ke asar. anim.py ise `import motion as mo` se leta hai. Sab kuch CPU, 1920x816 float32 BGR."""
import glob, os, re
import cv2, numpy as np
W, H, FPS = 1920, 816, 24
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
ss = lambda a, b, x: (lambda q: q * q * (3 - 2 * q))(np.clip((x - a) / (b - a), 0, 1))

# ---------------- chalna: walk.py ke frames
WK = {}
for p in glob.glob("w_*_*.npy"):
    k, i = re.match(r"w_(.+)_(\d+)\.npy", os.path.basename(p)).groups(); WK[k] = max(WK.get(k, 0), int(i) + 1)
STRIDE = dict(man=.62, horse=1.35)                 # ek chakkar mein fasla / kirdar ki unchai

def gait(k, t, rate, off=0.):
    n = WK[k]; return f"w_{k}_{int(((t * rate + off) % 1) * n) % n:02d}"

# ---------------- aankhein: nazar ka idhar udhar jaana (palak engine mein hai)
def gaze(t, off=0., nerv=.5):
    """nazar kuch der tikti hai, phir jhat se hilti hai. nerv 0 = pur sukoon, 1 = ghabraya"""
    T, i = 0., 0; r = np.random.default_rng(int(off * 977) + 5); p = q = np.zeros(2); t = (t + off * 3) % 40
    while True:
        hold = r.uniform(1.7, 3.0) * (1 - .62 * nerv); n = np.array([r.uniform(-1, 1), r.uniform(-.35, .35)]) * (.45 + .55 * nerv)
        if r.random() < .35: n *= 0
        if T + hold > t:
            return p + (q - p) * ss(0, .09, t - T) + np.array([.04 * np.sin(t * 31), .03 * np.sin(t * 27)]) * nerv
        p, q, T = q, n, T + hold

def lookwarp(mx, my, eyes, g, amp):
    """sirf putli khiske, aankh ka kinara apni jagah. eyes = [(x, y, aadhi chaurai, aadhi unchai)]"""
    for x, y, a, b in eyes:
        d = np.sqrt(((mx - x) / a) ** 2 + ((my - y) / b) ** 2); w = 1 - ss(.45, 1.0, d)
        mx = mx - g[0] * amp * a * w; my = my - g[1] * amp * b * w
    return mx, my

# ---------------- mahol
def sway(b, t, regs):
    """background ke darakht, kapra, ghaas: regs = [(cx, cy, rx, ry, kitna px, raftaar)] background ke px mein"""
    o = b.copy()
    for k, (cx, cy, rx, ry, a, sp) in enumerate(regs):
        x0, x1, y0, y1 = int(max(0, cx - rx)), int(min(b.shape[1], cx + rx)), int(max(0, cy - ry)), int(min(b.shape[0], cy + ry))
        Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        w = np.clip(1 - ((X - cx) / rx) ** 2, 0, 1) * np.clip(1 - ((Y - cy) / ry) ** 2, 0, 1)
        g = np.sin(t * sp + X / 240 + k) + .45 * np.sin(t * sp * 2.3 + Y / 120 + k * 2)
        o[y0:y1, x0:x1] = cv2.remap(b, X - w * a * g, Y - w * a * .3 * np.sin(t * sp * 1.4 + X / 170), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return o

def flame(f, x, y, s, t, seed=0.):
    """cartoon mashaal: 3 parat, kaali lakeer, roshni. x,y = jarh (screen px), s = unchai"""
    if not (-200 < x < W + 200): return f
    fl = 1 + .13 * np.sin(t * 13 + seed) + .09 * np.sin(t * 23 + seed * 2)
    for r, c, a in ((s * 3.4, (20, 70, 150), .42), (s * 1.3, (40, 130, 235), .5)):
        x0, x1, y0, y1 = int(max(0, x - 3 * r)), int(min(W, x + 3 * r)), int(max(0, y - 3 * r)), int(min(H, y + 3 * r))
        if x1 > x0 and y1 > y0: f[y0:y1, x0:x1] += (np.exp(-((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y + s * .4) ** 2) / (2 * r * r)) * a * fl)[..., None] * np.float32(c)
    u = np.linspace(0, 1, 16); u8 = f.clip(0, 255).astype(np.uint8); done = False
    for k, (h, w, c) in enumerate(((1., .36, (28, 92, 240)), (.72, .24, (50, 170, 255)), (.42, .13, (170, 240, 255)))):
        hh = s * h * fl; sw = s * .16 * u ** 1.5 * np.sin(t * 11 + seed + u * 5); ww = s * w * np.sin(np.pi * np.clip(u * .86 + .14, 0, 1)) ** .9 * (1 - u) ** .35
        wob = 1 + .16 * np.sin(u * 13 - t * 17 + seed + k); P = np.r_[np.c_[x + sw - ww * wob, y - u * hh], np.c_[x + sw + ww * wob, y - u * hh][::-1]]
        if k == 0 and s > 26: cv2.polylines(u8, [np.int32(P * 16)], True, (14, 24, 70), max(2, int(s / 22)), cv2.LINE_AA, 4)
        cv2.fillPoly(u8, [np.int32(P * 16)], c, cv2.LINE_AA, 4)
    x0, x1, y0, y1 = int(max(0, x - s)), int(min(W, x + s)), int(max(0, y - 1.6 * s)), int(min(H, y + .3 * s))
    if x1 > x0 and y1 > y0: f[y0:y1, x0:x1] = u8[y0:y1, x0:x1]
    return f

def bats(f, t, n=6, seed=1, sp=230., y0=120, size=1.):
    r = np.random.default_rng(seed); u8 = f.clip(0, 255).astype(np.uint8); m = np.zeros((H, W), np.uint8)
    for i in range(n):
        z = r.uniform(.5, 1.1) * size; x = (r.uniform(0, W + 600) + t * sp * z * r.uniform(.8, 1.2)) % (W + 600) - 300; y = y0 + r.uniform(-70, 120) + 26 * np.sin(t * 2.1 + i * 2)
        q = np.sin(t * 15 + i * 1.7); w = 30 * z; d = 17 * z * q
        P = [(x, y - 4 * z), (x + w * .5, y - d - 7 * z), (x + w, y - d * .4), (x + w * .55, y - d * .25 + 4 * z), (x, y + 8 * z), (x - w * .55, y - d * .25 + 4 * z), (x - w, y - d * .4), (x - w * .5, y - d - 7 * z)]
        cv2.fillPoly(m, [np.int32(np.float32(P) * 16)], 255, cv2.LINE_AA, 4)
    a = (m / 255.)[..., None].astype(np.float32); return f * (1 - a) + np.float32((16, 10, 8)) * a

_G = {}
def grass(f, t, h=150, n=90, seed=2, col=(10, 9, 7), wind=1.):
    """samne ki kaali ghaas, hawa mein"""
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.uint8)
    for i in range(n):
        x, l, b, w = r.uniform(-20, W + 20), h * r.uniform(.35, 1) * (.45 + .55 * abs(r.uniform(-1, 1))), r.uniform(-.35, .35), r.uniform(3, 8)
        tip = x + l * b + l * .16 * wind * (np.sin(t * 1.7 + x / 260) + .4 * np.sin(t * 4.1 + i)); mid = (x + (tip - x) * .35, H - l * .55)
        cv2.fillPoly(m, [np.int32(np.float32([(x - w, H + 4), (mid[0] - w * .5, mid[1]), (tip, H - l), (mid[0] + w * .5, mid[1]), (x + w, H + 4)]) * 16)], 255, cv2.LINE_AA, 4)
    a = (m / 255.)[..., None].astype(np.float32); return f * (1 - a) + np.float32(col) * a

def motes(f, t, n=46, seed=3, a=.5):
    """kamre ki hawa mein tairti dhool, taake khaali kamra jama hua na lage"""
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(n):
        x = (r.uniform(0, W) + t * r.uniform(-16, 22)) % W; y = (r.uniform(0, H) - t * r.uniform(3, 14)) % H; s = r.uniform(1.2, 4.2); g = .35 + .65 * abs(np.sin(t * r.uniform(.4, 1.1) + i))
        x0, x1, y0, y1 = int(max(0, x - 4 * s)), int(min(W, x + 4 * s + 1)), int(max(0, y - 4 * s)), int(min(H, y + 4 * s + 1))
        m[y0:y1, x0:x1] += g * np.exp(-((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y) ** 2) / (2 * s * s))
    return f + (m * a)[..., None] * np.float32((120, 175, 205))

def dimflick(f, t, a=.1):
    """laltain ki roshni ka saans lena: dheema, jhatkedar nahi"""
    return f * (1 - a * (.5 + .5 * np.sin(t * 2.3)) * (.6 + .4 * np.sin(t * 5.1 + 1)))

# ---------------- DARR ka lamha
def tense(f, t, ts):
    """jhatke se pehle 1.6 sec: kinare andhere hote jaate hain, dhadkan ki tarah"""
    for t0, *_ in ts:
        d = t0 - t
        if 0 < d < 1.6:
            p = (1 - d / 1.6) ** 1.3; b = .5 + .5 * np.sin((t0 - t) * 2 * np.pi * 1.6)
            f = f * (1 - p * (.5 + .2 * b) * ss(.25, 1.05, np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2) * .9)))[..., None]
    return f

_A = np.arctan2(yy - H * .47, xx - W / 2); _R = np.hypot((xx - W / 2) / (W / 2), (yy - H * .47) / (H / 2))
def scare(f, t, ts):
    """ts = [(waqt, taqat 0-1)]. screen kaanpti hai, jhatka zoom, kinaron se lakeeron wali roshni, ek chamak"""
    for t0, g in ts:
        d = t - t0
        if not 0 <= d < 1.15: continue
        e = np.exp(-d * 3.4) * g; i = int(t * FPS); z = 1 + .17 * np.exp(-d * 7) * g + .03 * e
        dx = e * (30 * np.sin(d * 71) + 13 * np.sin(d * 113 + 1)); dy = e * (24 * np.sin(d * 83 + 2) + 11 * np.sin(d * 127)); a = e * 1.3 * np.sin(d * 59)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), a, z); M[:, 2] += (dx, dy); f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        c = int(9 * e)
        if c: f = np.dstack([np.roll(f[..., 0], c, 1), f[..., 1], np.roll(f[..., 2], -c, 1)])
        # lakeerein: har 2 frame baad nayi (haath se bani lagti hain)
        r = np.random.default_rng(i // 2 + 71); n = 150; th = np.sort(r.uniform(-np.pi, np.pi, n)); wd = r.uniform(.003, .021, n); st = r.uniform(.5, .98, n) + .3 * (1 - np.exp(-d * 2.2)); kind = r.random(n)
        L = np.zeros((H, W), np.uint8); B = L.copy()
        for q, w, s, k in zip(th, wd, st, kind):
            P = [(W / 2 + np.cos(q) * s * W / 2, H * .47 + np.sin(q) * s * H / 2 * 1.15)] + [(W / 2 + np.cos(q + j * w) * 1500, H * .47 + np.sin(q + j * w) * 1500) for j in (-1, 1)]
            cv2.fillPoly(L if k < .5 else B, [np.int32(np.float32(P) * 16)], 255, cv2.LINE_AA, 4)
        v = (ss(0, .04, d) * np.exp(-d * 2.6) * g); lb = (B / 255.)[..., None].astype(np.float32) * min(1, v * 1.5); lw = (L / 255.)[..., None].astype(np.float32) * min(1, v * 1.25) * ss(.45, 1.1, _R)[..., None]
        f = f * (1 - lb) + np.float32((8, 5, 6)) * lb; f = f * (1 - lw) + np.float32((250, 240, 232)) * lw
        sd = ss(.62, 1.0, np.abs(xx - W / 2) / (W / 2))[..., None] * v; f = f + sd * np.float32((70, 60, 215))       # dono taraf se laal roshni
        if d < .085: f = f + (255 - f) * .5 * g * (1 - d / .085)                                                  # ek hi chamak, baar baar nahi
    return f
