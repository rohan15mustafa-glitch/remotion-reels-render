"""Jhapatna: 0.3s peeche (anticipation), 0.12s mein aage + bara (camera ki taraf), haath aage."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'dist', 'grow']
def pose(t, t0=0, t1=None, dist=180., grow=.35):
    d = t - t0
    if d < 0: return {}
    b = -.15 * in_out(d / .3) if d < .3 else -.15 + 1.15 * out_cubic((d - .3) / .12)
    return {"root": (dist * b, 0, 6 * b, 1 + grow * max(0, b)), "sh_l": -75 * max(0, b), "sh_r": 75 * max(0, b), "mouth": max(0, b), "mshape": "O"}
