"""Kisi cheez ki taraf haath barhana (darwaza, bacha). amt 0..1."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'side', 'amt']
def _sg(side): return -1. if side == 'l' else 1.   # bazu ka bahar = l ke liye ulta zaviya

def pose(t, t0=0, t1=None, side="r", amt=1.):
    s = _sg(side); e = in_out((t - t0) / .6) * amt
    return {f"sh_{side}": s * 75 * e, f"el_{side}": s * 8 * e, "torso": -s * 2 * e}
