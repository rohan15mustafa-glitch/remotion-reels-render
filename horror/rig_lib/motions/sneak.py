"""Dabe paon (chhupna): jhuka jism, chhote dheeme qadam, haath aage."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'rate']
def pose(t, t0=0, t1=None, rate=.55):
    ph = 2 * np.pi * (t - t0) * rate; o = {}
    for sd, k in (("l", 0), ("r", np.pi)):
        p = ph + k; sw = max(0., np.sin(p + .9))
        o[f"hip_{sd}"] = 14 + 16 * np.sin(p); o[f"kn_{sd}"] = -(25 + 40 * sw); o[f"an_{sd}"] = 8 * sw
        o[f"sh_{sd}"] = 30; o[f"el_{sd}"] = 45
    o["torso"] = 14; o["root"] = (0, 10 - 3 * abs(np.cos(ph)), 0, 1)
    return o
