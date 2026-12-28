"""Peeche hatna (darr se): root peeche khiske + jism peeche jhuke, ek qadam."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'dist', 'dir']
def pose(t, t0=0, t1=None, dist=40., dir=-1):
    e = out_cubic((t - t0) / .5)
    return {"root": (dir * dist * e, 0, -dir * 3 * e * (1 - ss(.5, 1.2, t - t0)), 1)}
