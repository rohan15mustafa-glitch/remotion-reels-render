"""Frame effects (research: grain, vignette, halka chromatic aberration, dhool sirf roshni mein, dhuan gehraiyon ke beech, VHS sirf jab kahani mein ghalti ho).
Grain STATIC (user: video-quality-fix). Sab: f float32 BGR -> f."""
import numpy as np, cv2
from ..core.ease import ss, noise1
_C = {}
def _vg(h, w, k):
    key = ("vg", h, w, k)
    if key not in _C:
        Y, X = np.mgrid[0:h, 0:w].astype(np.float32); r = np.hypot((X - w / 2) / (w / 2), (Y - h / 2) / (h / 2) * .85)
        _C[key] = (1 - k * ss(.45, 1.2, r))[..., None]
    return _C[key]
def vignette(f, k=.6): return f * _vg(f.shape[0], f.shape[1], k)
def grain(f, a=4., static=True, t=0.):
    h, w = f.shape[:2]; key = ("gr", h, w)
    if key not in _C: _C[key] = np.random.default_rng(1).normal(0, 1, (h + 64, w + 64, 1)).astype(np.float32)
    o = 0 if static else int(t * 24) * 7 % 64
    return f + _C[key][o:o + h, o:o + w] * a
def chroma(f, px=2):
    """kinaron par rang ka halka phatna (lens). Jhatke par 6-9"""
    if px < 1: return f
    return np.dstack([np.roll(f[..., 0], px, 1), f[..., 1], np.roll(f[..., 2], -px, 1)])
def letterbox(f, frac=.1): h = int(f.shape[0] * frac); f[:h] = 0; f[-h:] = 0; return f
def motes(f, t, n=40, seed=3, a=.5, light=None):
    """hawa mein dhool; light=(x,y,r) diya to sirf roshni ke andar dikhe"""
    h, w = f.shape[:2]; r = np.random.default_rng(seed); m = np.zeros((h, w), np.float32)
    for i in range(n):
        x = (r.uniform(0, w) + t * r.uniform(-16, 22)) % w; y = (r.uniform(0, h) - t * r.uniform(3, 14)) % h; s = r.uniform(1.2, 3.8)
        cv2.circle(m, (int(x), int(y)), int(s), .4 + .6 * abs(np.sin(t * r.uniform(.4, 1.1) + i)), -1, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)
    if light:
        Y, X = np.mgrid[0:h, 0:w].astype(np.float32); m *= np.exp(-((X - light[0]) ** 2 + (Y - light[1]) ** 2) / (2 * light[2] ** 2))
    return f + (m * a * 140)[..., None] * np.float32((.85, 1, 1.1))
def rain(f, t, n=260, seed=5, a=.35, ang=8, sp=1900, z=1.):
    h, w = f.shape[:2]; r = np.random.default_rng(seed); m = np.zeros((h, w), np.uint8)
    dx = np.tan(np.radians(ang))
    for i in range(n):
        zz = r.uniform(.4, 1.) * z; L = 30 * zz; y = (r.uniform(0, h) + t * sp * zz) % (h + 60) - 30; x = (r.uniform(0, w) + y * dx) % w
        cv2.line(m, (int(x), int(y)), (int(x + L * dx), int(y + L)), int(120 + 120 * zz), 1, cv2.LINE_AA)
    return f + (m.astype(np.float32) / 255 * a * 255)[..., None] * np.float32((.95, 1, 1.05))
def fog_layer(f, t, a=.25, y0=.55, sp=20, col=(120, 110, 100), seed=1):
    """zameen ke paas dhuan, dheere chalta (kirdar ke peeche ya aage, layer order se)"""
    h, w = f.shape[:2]; key = ("fog", h, w, seed)
    if key not in _C:
        r = np.random.default_rng(seed); n = np.zeros((h, w), np.float32); amp = 1.
        for k in (4, 8, 16, 32):
            n += amp * cv2.resize(r.random((k, 2 * k)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); amp *= .5
        _C[key] = (n - n.min()) / (n.max() - n.min())
    n = np.roll(_C[key], int(t * sp) % w, 1)
    Y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    m = np.clip(n * 1.4 - .35, 0, 1) * ss(y0 - .15, y0 + .25, Y) * a
    return f * (1 - m[..., None]) + np.float32(col) * m[..., None]
def breath_vapor(f, t, x, y, period=3.2, a=.5):
    """sardi mein munh se bhaap (bolne/saans par)"""
    d = t % period
    if d > 1.4: return f
    h, w = f.shape[:2]; r = 10 + 55 * (1 - np.exp(-d * 2)); cx, cy = x + 40 * d, y - 18 * d
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    m = np.exp(-((X - cx) ** 2 / (1.6 * r * r) + (Y - cy) ** 2 / (r * r))) * a * ss(0, .15, d) * (1 - ss(.5, 1.4, d))
    return f * (1 - m[..., None]) + np.float32((235, 230, 225)) * m[..., None]
def blood_drip(f, t, t0, x, y, n=3, col=(10, 10, 120), seed=0):
    """khoon ki boondein neeche behti hain (khooni lamhe par)"""
    if t < t0: return f
    r = np.random.default_rng(seed); u = f.clip(0, 255).astype(np.uint8)
    for i in range(n):
        xx = int(x + r.uniform(-30, 30)); L = (t - t0) * r.uniform(60, 140); ww = int(r.uniform(4, 9))
        cv2.line(u, (xx, int(y)), (xx, int(y + L)), col, ww, cv2.LINE_AA); cv2.circle(u, (xx, int(y + L)), ww, col, -1, cv2.LINE_AA)
    return u.astype(np.float32)
def vhs(f, t, a=1., seed=0):
    """VHS / CCTV: rang ka behna, scan lines, kabhi tracking band"""
    h, w = f.shape[:2]; o = f.copy()
    o[..., 2] = np.roll(o[..., 2], int(3 * a), 1); o[..., 0] = np.roll(o[..., 0], -int(2 * a), 1)
    o[::3] *= 1 - .12 * a
    r = np.random.default_rng(int(t * 24) + seed)
    if r.random() < .06 * a:
        y = r.integers(0, h - 30); o[y:y + 24] = np.roll(o[y:y + 24], r.integers(-40, 40), 1) + 30
    return o
def cctv_stamp(f, t, text="CAM 03"):
    u = f.clip(0, 255).astype(np.uint8); s = f"{text}  02:{13 + int(t // 60):02d}:{int(t % 60):02d}"
    cv2.putText(u, s, (40, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (230, 230, 230), 2, cv2.LINE_AA)
    if int(t * 2) % 2: cv2.circle(u, (f.shape[1] - 60, 50), 12, (30, 30, 230), -1, cv2.LINE_AA)
    return u.astype(np.float32)
def glitch(f, t, a=1., seed=0):
    r = np.random.default_rng(int(t * 24) + seed); o = f.copy(); h = f.shape[0]
    for _ in range(int(6 * a)):
        y = r.integers(0, h - 20); hh = r.integers(4, 30); o[y:y + hh] = np.roll(o[y:y + hh], r.integers(-80, 80), 1)
    return chroma(o, int(5 * a))
def speed_lines(f, t, a=1., seed=0, c=(.5, .47)):
    """jhatke ke frame: kinaron se beech ki taraf lakeerein (manga)"""
    h, w = f.shape[:2]; r = np.random.default_rng(int(t * 12) + seed); m = np.zeros((h // 2, w // 2), np.uint8)
    cx, cy = c[0] * w / 2, c[1] * h / 2
    for th in r.uniform(0, 2 * np.pi, 120):
        s = r.uniform(.55, .95); q = r.uniform(.004, .014)
        P = [(cx + np.cos(th) * s * w / 4, cy + np.sin(th) * s * h / 4)] + [(cx + np.cos(th + k * q) * w, cy + np.sin(th + k * q) * w) for k in (-1, 1)]
        cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA)
    m = cv2.resize(m, (w, h)).astype(np.float32)[..., None] / 255 * a
    return f * (1 - m) + np.float32((240, 240, 245)) * m
def iris(f, p, c=(.5, .45)):
    """gol iris band/khulna (purani film / jhatka aankh par). p 0 khula, 1 band"""
    h, w = f.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); r = np.hypot(X - c[0] * w, Y - c[1] * h)
    R = (1 - p) * np.hypot(w, h) * .6
    return f * (1 - ss(R - 3, R + 3, r))[..., None]
def smear(f, prev, a=.5):
    """tez harkat par motion blur (pichhle frame ke saath)"""
    return f * (1 - a) + prev * a
def dip_black(f, t, t0, dur=.6):
    """scene ke beech kaala (0.3-1s)"""
    d = abs(t - t0) / (dur / 2); return f * min(1, d) if d < 1 else f
def flash(f, d, a=.6):
    """safed chamak sirf jhatke par (1 sec mein max 3)"""
    return f + (255 - f) * a * max(0, 1 - d / .09) if 0 <= d < .09 else f
def sharpen(f, a=.35):
    b = cv2.GaussianBlur(f, (0, 0), 1.2); return f + (f - b) * a
def finish(f, t=0., grade="night", vig=.6, gr=4., ch=1):
    """har frame ka aakhri pass (ek hi jagah se, taake poori video ek jaisi lage)"""
    from .. import light
    f = light.grade(f, grade); f = chroma(f, ch); f = vignette(f, vig); f = sharpen(f, .25)
    f = 255 * (np.clip(f, 0, 255) / 255) ** .9
    return grain(f, gr)
