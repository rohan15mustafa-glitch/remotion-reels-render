"""Bina qadam sarakna (sab se darawna): x mein seedha, jism bilkul saakit."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'x0', 'x1']
def pose(t, t0=0, t1=None, x0=0, x1=200):
    L = (t1 - t0) if t1 else 3.
    return {"root": (lerp(x0, x1, in_out((t - t0) / L)), -10, 0, 1)}
