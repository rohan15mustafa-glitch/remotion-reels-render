"""Chaunk jaana (startle): 0.1s mein kandhe upar, sar peeche, haath andar, aankh band/khuli, phir dheere wapas."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    d = t - t0
    if d < 0: return {}
    e = ss(0, .08, d) * (1 - ss(.5, 1.4, d))
    return {"root": (0, 6 * e, 0, 1), "head": 0, "sh_l": 22 * e, "el_l": 60 * e, "sh_r": -22 * e, "el_r": -60 * e, "eyes": 1 - .9 * ss(0, .05, d) * (1 - ss(.08, .2, d)), "gaze": (0, -.3 * e)}
