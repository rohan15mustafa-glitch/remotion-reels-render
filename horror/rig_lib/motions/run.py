"""Side daur: bara qadam, aage jhuka jism, kohni 80 deg, hawa mein dono pair (flight)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'rate', 'amp']
def pose(t, t0=0, t1=None, rate=1.6, amp=1.):
    ph = 2 * np.pi * (t - t0) * rate; o = {}
    for sd, k in (("l", 0), ("r", np.pi)):
        p = ph + k; sw = max(0., np.sin(p + .7))
        o[f"hip_{sd}"] = 40 * amp * np.sin(p); o[f"kn_{sd}"] = -(15 + 85 * sw) * amp; o[f"an_{sd}"] = 15 * sw * amp
        o[f"sh_{sd}"] = -38 * amp * np.sin(p); o[f"el_{sd}"] = 80 * amp
    o["root"] = (0, -12 * amp * abs(np.sin(ph)), 0, 1); o["torso"] = 9 * amp
    return o
