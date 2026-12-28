"""Ghaseeta jaana (bhoot kheench raha): kirdar peeche ki taraf zameen par, haath aage phaile."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'dist']
def pose(t, t0=0, t1=None, dist=-400.):
    L = (t1 - t0) if t1 else 1.5; p = np.clip((t - t0) / L, 0, 1)
    return {"root": (dist * in_cubic(p), 0, -82, 1), "sh_l": -160, "sh_r": 160, "mouth": .8, "mshape": "O"}
