"""Side ghutne par aana (dua, sadma)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    e = in_out((t - t0) / .7)
    return {"hip_l": 80 * e, "kn_l": -80 * e, "hip_r": -10 * e, "kn_r": -95 * e, "torso": 6 * e}
