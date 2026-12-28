"""Side chaal (4 pose: contact, down, passing, up), 1 qadam = 0.5s. Kaam: side kathputli. Pair farsh par sarakne na dein: root ki raftaar = stride/period (anim mein x is ke saath)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'rate', 'amp']
def pose(t, t0=0, t1=None, rate=1., amp=1.):
    ph = 2 * np.pi * (t - t0) * rate
    o = {}
    for sd, k in (("l", 0), ("r", np.pi)):
        p = ph + k; sw = max(0., np.sin(p + .9))
        o[f"hip_{sd}"] = 24 * amp * np.sin(p)
        o[f"kn_{sd}"] = -(6 + 48 * sw ** 1.4) * amp
        o[f"an_{sd}"] = (10 * sw - 6 * max(0, -np.sin(p))) * amp
        o[f"sh_{sd}"] = -16 * amp * np.sin(p); o[f"el_{sd}"] = 10 * amp + 8 * amp * max(0, -np.sin(p))
    o["root"] = (0, -5 * amp * abs(np.cos(ph)), 0, 1); o["torso"] = 2 * amp
    return o
