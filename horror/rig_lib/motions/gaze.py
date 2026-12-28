"""Nazar: tikti hai, phir saccade jhatka (thora kam jaa kar tikna), aaraam mein microsaccade. nerv=1 ghabraya. target=(x,y) diya to wahan dekhe."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['seed', 'nerv', 'target', 'amp']
def pose(t, seed=0, nerv=.3, target=None, amp=.7):
    if target is not None:
        return {"gaze": (float(target[0]) * amp, float(target[1]) * amp)}
    r = np.random.default_rng(int(seed * 977) + 5); T = 0.; p = q = np.zeros(2); tt = (t + seed * 3) % 60
    while True:
        hold = r.uniform(1.2, 3.2) * (1 - .6 * nerv); n = np.array([r.uniform(-1, 1), r.uniform(-.4, .4)]) * (.35 + .55 * nerv)
        if r.random() < .4: n *= 0
        if T + hold > tt:
            d = tt - T; e = out_back(min(1, d / .07)) if d < .07 else 1.
            g = p + (q - p) * e + np.array([.03 * noise1(tt * 2, seed), .02 * noise1(tt * 2, seed + 4)])
            return {"gaze": (float(g[0]) * amp, float(g[1]) * amp)}
        p, q, T = q, n, T + hold
