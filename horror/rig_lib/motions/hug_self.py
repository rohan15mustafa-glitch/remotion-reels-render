"""Khud ko baahon mein lena (sardi, darr)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    e = in_out((t - t0) / .4)
    return {"sh_l": 18 * e, "el_l": 95 * e, "sh_r": -18 * e, "el_r": -95 * e}
