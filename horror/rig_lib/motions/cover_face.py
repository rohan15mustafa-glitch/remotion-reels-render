"""Dono haathon se chehra dhakna (rona, darr)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    e = in_out((t - t0) / .35)
    return {"sh_l": -28 * e, "el_l": 150 * e, "sh_r": 28 * e, "el_r": -150 * e, "head": 0, "root": (0, 3 * e, 0, 1)}
