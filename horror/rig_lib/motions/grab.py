"""Dono haath aage pakadne ko (bhoot ka jhapatna, kisi ko rokna)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    e = anticip((t - t0) / .4)
    return {"sh_l": -70 * e, "el_l": -10 * e, "sh_r": 70 * e, "el_r": 10 * e, "torso": 0}
