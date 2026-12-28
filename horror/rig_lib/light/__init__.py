"""Roshni (research: ek wajah wali roshni, aadha chehra andhere mein; neeche se roshni kam; peeche ki roshni = saya; roshni ka daira aur us ke gird andhera).
Sab: f = frame float32 BGR, return f."""
import numpy as np, cv2
from ..core.ease import ss, noise1
_G = {}
def _grid(h, w):
    if (h, w) not in _G: _G[(h, w)] = np.mgrid[0:h, 0:w].astype(np.float32)
    return _G[(h, w)]

def tube_flicker(t, seed=0, bad=.6):
    """tube light ka atakna: 0..1 taqat. bad 0 theek, 1 kharab (lambi bujh)"""
    r = np.random.default_rng(int(t * 12) + seed * 1000)
    v = 1 - bad * (r.random() < .08 * bad) * r.uniform(.5, 1)
    return float(v * (1 - .04 * abs(noise1(t * 30, seed))))
def candle(t, seed=0): return float(1 + .09 * noise1(t * 6, seed) + .05 * noise1(t * 17, seed + 3))
def lightning(t, hits=()):
    """bijli: 2 tez chamak 0.15s mein"""
    v = 0.
    for h in hits:
        d = t - h
        if 0 <= d < .5: v = max(v, np.exp(-d * 18) + .6 * np.exp(-((d - .14) / .03) ** 2))
    return float(v)

def pool(f, x, y, r, col=(60, 140, 255), a=.9, dark=.55):
    """ek roshni ka daira (lalten/bulb): andar garam, bahar andhera (darr ki line)"""
    h, w = f.shape[:2]; Y, X = _grid(h, w)
    g = np.exp(-((X - x) ** 2 + ((Y - y) * 1.3) ** 2) / (2 * r * r))[..., None]
    return f * ((1 - dark) + dark * g) + g * np.float32(col) * a * .25
def torch(f, x, y, ang, spread=22, length=900, a=1.):
    """torch ki sheh: ang deg (0 = daayen), baqi andhera"""
    h, w = f.shape[:2]; Y, X = _grid(h, w)
    d = np.degrees(np.arctan2(Y - y, X - x)) - ang; d = (d + 180) % 360 - 180
    dist = np.hypot(X - x, Y - y)
    m = (1 - ss(spread * .6, spread, np.abs(d))) * (1 - ss(length * .5, length, dist))
    m = cv2.GaussianBlur(m, (0, 0), 6)[..., None] * a
    return f * (.18 + .82 * m) + m * np.float32((40, 80, 120)) * .2
def under_light(f, x, y, r=260, a=.7):
    """neeche se (phone/torch) chehre par: kam istemal"""
    h, w = f.shape[:2]; Y, X = _grid(h, w)
    g = np.exp(-((X - x) ** 2 + (np.maximum(0, y - Y) * 1.8) ** 2 + (np.maximum(0, Y - y) * .5) ** 2) / (2 * r * r))[..., None]
    return f * (.6 + .4 * g) + g * np.float32((180, 200, 230)) * a * .25
def rim(f, mask, col=(255, 200, 140), side=1, w=4, a=.6):
    """peeche se roshni: kirdar ke kinare par patli lakeer (mask = kirdar ka alpha screen par)"""
    e = np.clip(mask - np.roll(mask, side * w, 1), 0, 1)[..., None]
    return f + e * np.float32(col) * a
def dim(f, v): return f * v
def window_light(f, poly, col=(150, 190, 255), a=.35, blur=25):
    """khidki se aati roshni ka tukda farsh/deewar par"""
    m = np.zeros(f.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(poly)], 1.); m = cv2.GaussianBlur(m, (0, 0), blur)[..., None]
    return f + m * np.float32(col) * a

# ---- rang (grade)
def grade(f, kind="night"):
    """poori video ka ek rang: night (saaye neele, roshni garam), sepia (flashback), blood (khooni lamha), sick (hara peela hospital)"""
    l = (f.mean(2, keepdims=True) / 255).clip(0, 1)
    if kind == "night": return f * .95 + np.float32((16, 4, -4)) * (1 - l) + np.float32((-8, 3, 12)) * l
    if kind == "sepia": g = f.mean(2, keepdims=True); return g * np.float32((.72, .9, 1.12)) * .95 + 6
    if kind == "blood": return f * np.float32((.75, .78, 1.15))
    if kind == "sick": return f * np.float32((.9, 1.06, .96)) + np.float32((0, 6, -4)) * (1 - l)
    if kind == "cold": return f * np.float32((1.1, .98, .86))
    return f
