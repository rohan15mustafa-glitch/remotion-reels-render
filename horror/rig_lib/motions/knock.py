"""Darwaza khatkhatana: haath upar aur 3 jhatke (sfx ke saath)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'side', 'n']
def _sg(side): return -1. if side == 'l' else 1.   # bazu ka bahar = l ke liye ulta zaviya

def pose(t, t0=0, t1=None, side="r", n=3):
    s = _sg(side); d = t - t0; e = in_out(d / .25); k = sum(np.exp(-((d - .35 - i * .28) / .05) ** 2) for i in range(n))
    return {f"sh_{side}": s * (80 + 8 * k) * e, f"el_{side}": -s * (60 - 25 * k) * e}
