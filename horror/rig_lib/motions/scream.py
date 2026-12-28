"""Cheekh: munh poora O, sar peeche 6 deg, aankh phati, kandhe upar."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    e = out_back((t - t0) / .18)
    return {"mouth": 1. * e, "mshape": "O", "head": 0, "root": (0, -2 * e, 0, 1), "eyes": 1., "sh_l": 12 * e, "sh_r": -12 * e}
