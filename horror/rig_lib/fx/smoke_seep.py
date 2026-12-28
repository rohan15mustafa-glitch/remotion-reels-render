"""Aakhri Order (2026-12-29): darwaze ki jhiri / chhat / munh se rengta kaala dhuan. Sirf noise ki tah, koi kirdar warp nahi.
from rig_lib.fx.smoke_seep import smoke   ->   act = smoke(x, y, w, hgt, t0, a, up)   (shots mein acts list ka hissa: act(f, M, t))
(x,y) = dhuen ki jarr (bg px), w chaurai, hgt unchai; up=1 upar uthta, up=0 neeche/farsh par phailta. t1 = band hona."""
import cv2, numpy as np
from ..core.ease import ss
from .. import camera as C
_SN = cv2.GaussianBlur(np.random.default_rng(11).uniform(0, 1, (384, 384)).astype(np.float32), (0, 0), 9)
_SN = (_SN - _SN.min()) / (_SN.max() - _SN.min()); _SN = np.tile(_SN, (2, 2))
def smoke(x, y, w, hgt, t0=-99., a=.85, up=1., grow=1.5, col=(26, 24, 26), t1=None):
    def act(f, M, t):
        H, W = f.shape[:2]
        k = ss(t0, t0 + grow, t) * (1 - (ss(t1, t1 + .8, t) if t1 else 0)) * a
        if k <= .01: return f
        X0, Y0 = C.to_screen(M, x - w / 2, y - hgt); X1, Y1 = C.to_screen(M, x + w / 2, y + 20)
        X0, Y0, X1, Y1 = int(max(0, X0)), int(max(0, Y0)), int(min(W, X1)), int(min(H, Y1))
        if X1 - X0 < 4 or Y1 - Y0 < 4: return f
        hh, ww = Y1 - Y0, X1 - X0; oy = int(t * 22 * up) % 384; ox = int(t * 9) % 384
        n = cv2.resize(_SN[oy:oy + 384, ox:ox + 384], (ww, hh))
        n2 = cv2.resize(_SN[(oy * 2 + 90) % 384:(oy * 2 + 90) % 384 + 384, 100:484], (ww, hh))
        yy = np.linspace(0, 1, hh, dtype=np.float32)[:, None]; xx = np.linspace(-1, 1, ww, dtype=np.float32)[None, :]
        rise = np.clip(yy * 1.6 - .5, 0, 1)
        m = np.clip((n * .65 + n2 * .5 - .35) * 1.8, 0, 1) * np.exp(-xx ** 2 * 1.6) * (yy ** .6 if up else rise) * k
        f[Y0:Y1, X0:X1] = f[Y0:Y1, X0:X1] * (1 - m[..., None]) + np.float32(col) * m[..., None]
        return f
    return act
