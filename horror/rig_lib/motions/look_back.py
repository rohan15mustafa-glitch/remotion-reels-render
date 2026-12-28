"""Peeche mud kar dekhna (darr): nazar kinare par, sar 9 deg, kandha upar, phir wapas."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'side']
def pose(t, t0=0, t1=None, side="l"):
    s = -1 if side == "l" else 1; e = in_out((t - t0) / .35)
    return {"gaze": (s * 1., -.1), "head": -s * 9 * e, "torso": -s * 2.5 * e}
