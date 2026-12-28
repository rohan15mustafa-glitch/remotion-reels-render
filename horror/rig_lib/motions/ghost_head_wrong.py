"""Sar dheere dheere ghalat zaviye tak (90-130 deg), aankh tiki rahe."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'ang', 'speed']
def pose(t, t0=0, t1=None, ang=110., speed=3.):
    return {"head": ang * in_cubic((t - t0) / speed), "gaze": (0, 0), "eyes": 1.}
