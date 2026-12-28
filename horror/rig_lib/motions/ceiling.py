"""Chhat par ulta latakna/rengna: root 180 deg (anim mein flip_v), halka jhool."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    return {"root": (0, 0, 180 + 2 * np.sin(t * 1.3), 1)}
