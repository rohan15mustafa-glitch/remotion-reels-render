"""Deewar/darwaze ke peeche se jhaankna: aadha jism dheere bahar (dx), tike, phir jhat se andar."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'dx', 'hold']
def pose(t, t0=0, t1=None, dx=90., hold=1.5):
    d = t - t0
    v = in_out(d / 1.2) if d < 1.2 + hold else 1 - ss(1.2 + hold, 1.2 + hold + .12, d)
    return {"root": (dx * v, 0, -4 * v, 1), "gaze": (-.6, 0)}
