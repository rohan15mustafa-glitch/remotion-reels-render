"""Side baithna: koolha 90, ghutna -90, jism dheere neeche (kursi image mein ho, kirdar us par)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'drop']
def pose(t, t0=0, t1=None, drop=.28):
    e = in_out((t - t0) / .8)
    return {"hip_l": 88 * e, "kn_l": -90 * e, "hip_r": 84 * e, "kn_r": -88 * e, "torso": -4 * e + 10 * np.sin(np.pi * e), "root": (0, 0, 0, 1)}
