"""Haan mein sar: 2-3 dafa neeche-upar (head + halka torso)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'n', 'amp']
def pose(t, t0=0, t1=None, n=2, amp=7.):
    d = t - t0; L = (t1 - t0) if t1 else n * .45
    if not 0 <= d <= L: return {}
    v = np.sin(np.pi * 2 * n * d / L) * (1 - d / L) ** .5
    return {"head": 0., "root": (0, -abs(v) * 1.2, 0, 1), "gaze": (0, .25 * v)}
