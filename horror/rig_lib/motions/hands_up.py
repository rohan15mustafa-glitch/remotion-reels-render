"""Dono haath upar (dar kar 'ruko!' ya hathiyar daalna)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    e = out_back((t - t0) / .3)
    return {"sh_l": -140 * e, "el_l": -25 * e, "sh_r": 140 * e, "el_r": 25 * e}
