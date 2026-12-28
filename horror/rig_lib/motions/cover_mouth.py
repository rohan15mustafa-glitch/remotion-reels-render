"""Munh par haath (cheekh dabana, sadma). Kohni mod kar haath munh tak."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'side']
def _sg(side): return -1. if side == 'l' else 1.   # bazu ka bahar = l ke liye ulta zaviya

def pose(t, t0=0, t1=None, side="r"):
    s = _sg(side); e = in_out((t - t0) / .25)
    return {f"sh_{side}": s * 25 * e, f"el_{side}": -s * 150 * e, f"wr_{side}": -s * 15 * e, "eyes": 1 - .15 * e}
