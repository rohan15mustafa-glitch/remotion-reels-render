"""Saakit (jhatke se pehle): nazar tiki, palak band nahi, saans ruki. Doosri harkaton ko dabane ke liye wazan."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    return {"eyes": 1., "gaze": (0, 0)}
