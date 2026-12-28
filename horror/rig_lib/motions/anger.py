"""Gussa: sar aage, aankh tang, mutthi (bazu andar), dheema nazar."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    e = in_out((t - t0) / .4)
    return {"eyes": .72, "head": 0, "root": (0, 2 * e, 0, 1), "sh_l": 6 * e, "el_l": 25 * e, "sh_r": -6 * e, "el_r": -25 * e}
