"""Sadma: aankh phati, munh khula, ek qadam peeche, haath munh ki taraf."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    e = out_back((t - t0) / .25)
    return {"eyes": 1., "mouth": .55 * e, "mshape": "O", "root": (-8 * e, 0, 0, 1), "sh_r": 20 * e, "el_r": -100 * e}
