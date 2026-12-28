"""Haath hilana (salaam/bulana): bazu upar, kohni se forearm 3 dafa."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'side']
def _sg(side): return -1. if side == 'l' else 1.   # bazu ka bahar = l ke liye ulta zaviya

def pose(t, t0=0, t1=None, side="r"):
    s = _sg(side); d = t - t0; e = in_out(d / .3)
    return {f"sh_{side}": s * 120 * e, f"el_{side}": s * (25 + 22 * np.sin(d * 9)) * e}
