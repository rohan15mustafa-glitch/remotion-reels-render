"""Haath upar (sawal/ruko): bazu bahar-upar 150 deg, kohni halki. Anticipation + tikna."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'side', 'ang']
def _sg(side): return -1. if side == 'l' else 1.   # bazu ka bahar = l ke liye ulta zaviya

def pose(t, t0=0, t1=None, side="r", ang=150.):
    s = _sg(side); e = out_back((t - t0) / .45)
    return {f"sh_{side}": s * ang * e, f"el_{side}": s * 10 * e, f"wr_{side}": s * 5 * e}
