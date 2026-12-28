"""Baat ke beat gestures: zor wale lafz par kohni se haath aage (sirf jab line mein ishara/zor ho)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'side', 'beats', 'amp']
def _sg(side): return -1. if side == 'l' else 1.   # bazu ka bahar = l ke liye ulta zaviya

def pose(t, t0=0, t1=None, side="r", beats=(), amp=1.):
    s = _sg(side); v = sum(np.exp(-((t - b) / .18) ** 2) for b in beats)
    base = window(t, t0, t1, .3, .3) * 14
    return {f"sh_{side}": s * (base + 10 * v) * amp, f"el_{side}": -s * (base * 3 + 30 * v) * amp}
