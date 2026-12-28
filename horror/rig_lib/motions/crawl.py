"""Rengna (zakhmi insaan / bhoot): side kathputli ko 80 deg aage jhuka kar, bazu-taang baari baari."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'rate']
def pose(t, t0=0, t1=None, rate=.7):
    ph = 2 * np.pi * (t - t0) * rate; o = {"root": (0, 0, -80, 1)}
    for sd, k in (("l", 0), ("r", np.pi)):
        p = ph + k
        o[f"sh_{sd}"] = 70 + 25 * np.sin(p); o[f"el_{sd}"] = -20 * max(0, np.sin(p + 1))
        o[f"hip_{sd}"] = 70 + 20 * np.sin(p + np.pi); o[f"kn_{sd}"] = -70 - 20 * max(0, np.sin(p))
    return o
