"""Ek Zyada (2026-12-29): paani ki zindagi + bhoot ke jhatke. Sab screen px (camera M se C.to_screen kar ke do).
drops(f, x, y, t, per, n, s)        geeli boondein tapakti (seat/chhat/dupatta se) -> khaali manzar bhi zinda
ripple(f, x, y, t, w, per, s)       paani par gol lehrein (3 chhalle)
shimmer(f, t, y0)                   jheel ki sateh par halki chamak (y0 = paani kahan se, 0..1)
tally(f, x, y, t, t0, n, s, col)    ginti ki lakeerein ||||/ ek ek kar ke khudti
grow(t, t0, h0, h1, dur)            bhoot ka chehra 0.25s mein bara (jhatka) -> naya h"""
import cv2, numpy as np

def drops(f, x, y, t, per=1.1, n=1, s=1.):
    for k in range(n):
        q = ((t + k * .37) % per) / per; r = max(2, int(5 * s))
        cv2.ellipse(f, (int(x + k * 30 * s), int(y + q * 90 * s)), (r, int(r * 1.6)), 0, 0, 360, (150, 150, 140), -1, cv2.LINE_AA)
    return f

def ripple(f, x, y, t, w=160, per=2.2, s=1.):
    for k in range(3):
        q = ((t + k * per / 3) % per) / per
        cv2.ellipse(f, (int(x), int(y)), (int(w * q * s), int(w * q * s * .28)), 0, 0, 360, (200, 200, 190), 2, cv2.LINE_AA)
    return f

def shimmer(f, t, y0=.45):
    H, W = f.shape[:2]; h0 = int(H * y0)
    n = (np.sin(np.arange(W, dtype=np.float32)[None, :] * .035 + t * 1.7 + np.arange(H - h0, dtype=np.float32)[:, None] * .21) > .93).astype(np.float32)
    f[h0:] += n[..., None] * 14; return f

def tally(f, x, y, t, t0, n=5, s=60, col=(30, 30, 30), per=.25):
    for k in range(n):
        if t < t0 + k * per: break
        X = x + k * s * .35
        if k < 4: cv2.line(f, (int(X), int(y - s / 2)), (int(X), int(y + s / 2)), col, max(2, int(s / 10)), cv2.LINE_AA)
        else: cv2.line(f, (int(x - s * .2), int(y + s * .4)), (int(X), int(y - s * .4)), col, max(2, int(s / 10)), cv2.LINE_AA)
    return f

def grow(t, t0, h0, h1, dur=.25):
    k = min(1., max(0., (t - t0) / dur)); k = 1 - (1 - k) ** 3; return h0 + (h1 - h0) * k
