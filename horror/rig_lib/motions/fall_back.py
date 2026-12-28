"""Peeche girna (dhakka/jhatka): root peeche ghoome, bazu upar uchhlen."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    d = t - t0
    if d <= 0: return {}
    p = min(1, d / .55) ** 2
    return {"root": (-30 * p, 0, -80 * p, 1), "sh_l": -60 * p, "sh_r": 60 * p, "eyes": 1.}
