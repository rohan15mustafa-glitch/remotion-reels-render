"""Behosh ho kar girna: ghutne nahi (rigid), pairon ke gird 88 deg, gravity ease + 2 halke uchhaal."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'dir']
def pose(t, t0=0, t1=None, dir=1):
    d = t - t0
    if d <= 0: return {}
    p = min(1, d / .7) ** 2.2; b = (np.exp(-(d - .7) * 7) * abs(np.sin((d - .7) * 18)) * 4 if d > .7 else 0)
    return {"root": (0, 0, dir * (88 * p - b), 1), "eyes": 0.}
