"""Dhund (2026-12-29): sadak/gaari wale manzar. Sab f float32 BGR (screen) + M (camera matrix) manzar px mein.
fog_tile: seam ke BAGHAIR dhund (fog_layer np.roll par seedhi lakeer deta tha, tez dhund mein dikhti thi).
car_lights: gaari ki do battiyan (laal peechli / safed headlight / peeli truck) dhund mein chamak ke saath.
lights_in_box: battiyan sirf ek dabbe (side mirror) ke andar.
sink: paani mein doobna (sateh se neeche ka hissa chhupa)."""
import numpy as np, cv2
from ..core.ease import ss, lerp
_T = {}
RED, WHITE, YEL = (40, 40, 255), (255, 250, 245), (90, 200, 255)

def fog_tile(f, t, a=.25, y0=.55, sp=20, col=(120, 110, 100), seed=1):
    h, w = f.shape[:2]; key = (h, w, seed)
    if key not in _T:
        r = np.random.default_rng(seed); n = np.zeros((h, w), np.float32); amp = 1.
        for k in (4, 8, 16, 32):
            n += amp * cv2.resize(r.random((k, 2 * k)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); amp *= .5
        wt = np.sin(np.pi * np.arange(w, dtype=np.float32) / w)[None, :] ** 2
        n = n * wt + np.roll(n, w // 2, 1) * (1 - wt)          # dono kinare mil jate hain: roll par lakeer nahi
        _T[key] = (n - n.min()) / (n.max() - n.min())
    n = np.roll(_T[key], int(t * sp) % w, 1); Y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    m = np.clip(n * 1.4 - .35, 0, 1) * ss(y0 - .15, y0 + .25, Y) * a
    return f * (1 - m[..., None]) + np.float32(col) * m[..., None]

def _glow(f, X, Y, r, col, a):
    h, w = f.shape[:2]; x0, x1, y0, y1 = int(max(0, X - 3 * r)), int(min(w, X + 3 * r)), int(max(0, Y - 3 * r)), int(min(h, Y + 3 * r))
    if x1 <= x0 or y1 <= y0: return f
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); f = f.copy()
    f[y0:y1, x0:x1] += np.exp(-((xx - X) ** 2 + (yy - Y) ** 2) / (2 * r * r))[..., None] * np.float32(col) * a
    return f

def car_lights(f, M, x, y, gap, r, col=RED, a=1.):
    """manzar px (x, y) par do battiyan, gap faasla. Beech tez, gird halka gola (dhund mein phaili roshni)"""
    if a <= .01: return f
    s = float(np.hypot(M[0, 0], M[1, 0]))
    for dx in (-gap / 2, gap / 2):
        X = M[0, 0] * (x + dx) + M[0, 1] * y + M[0, 2]; Y = M[1, 0] * (x + dx) + M[1, 1] * y + M[1, 2]
        f = _glow(f, X, Y, r * 3.2 * s, col, .35 * a); f = _glow(f, X, Y, r * s, WHITE if col[0] > 200 else col, 1.1 * a)
    return f

def box_mask(M, x0, y0, x1, y1, shape, blur=4):
    m = np.zeros(shape[:2], np.float32)
    a = (M[0, 0] * x0 + M[0, 1] * y0 + M[0, 2], M[1, 0] * x0 + M[1, 1] * y0 + M[1, 2]); b = (M[0, 0] * x1 + M[0, 1] * y1 + M[0, 2], M[1, 0] * x1 + M[1, 1] * y1 + M[1, 2])
    cv2.rectangle(m, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 1., -1); return cv2.GaussianBlur(m, (0, 0), blur)

def lights_in_box(f, M, box, x, y, gap, r, col=WHITE, a=1., blink=None, t=0.):
    """side mirror ke andar battiyan; blink = palak ka waqt (0.22s band)"""
    if blink is not None and 0 <= t - blink < .22: a *= .05
    g = car_lights(np.zeros_like(f), M, x, y, gap, r, col, a)
    return f + g * box_mask(M, *box, f.shape)[..., None]

def water_mask(M, water_y, shape):
    """paani ki sateh (manzar px y) se upar 1, neeche 0: doobti cheez ka clip"""
    m = np.zeros(shape[:2], np.float32); Y = M[1, 1] * water_y + M[1, 2]; m[:max(0, int(Y))] = 1.; return cv2.GaussianBlur(m, (0, 0), 3)
