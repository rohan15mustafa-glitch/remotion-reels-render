"""Na mein sar: sar idhar udhar (tilt + nazar ulti)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'n', 'amp']
def pose(t, t0=0, t1=None, n=3, amp=6.):
    d = t - t0; L = (t1 - t0) if t1 else n * .4
    if not 0 <= d <= L: return {}
    v = np.sin(np.pi * 2 * n * d / L) * np.sin(np.pi * d / L)
    return {"head": amp * v, "gaze": (-.5 * v, 0)}
