"""Phone kaan par: kohni upar, haath sar ke paas."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'side']
def _sg(side): return -1. if side == 'l' else 1.   # bazu ka bahar = l ke liye ulta zaviya

def pose(t, t0=0, t1=None, side="r"):
    s = _sg(side); e = in_out((t - t0) / .35)
    return {f"sh_{side}": s * 40 * e, f"el_{side}": -s * 160 * e, "head": -s * 4 * e}
