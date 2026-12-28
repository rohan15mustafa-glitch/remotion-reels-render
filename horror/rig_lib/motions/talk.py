"""Baat: lip (0..1 aawaz ki taqat) se munh khule; shakal A/E/O/M aawaz badalne se; zor wale lafz par sar 1.5 deg jhuke (sirf bolte waqt)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['lip', 't_prev_lip', 'nodamp', 'seed']
SH = "AEOAUEAM"
def pose(t, lip=0., t_prev_lip=0., nodamp=1., seed=0):
    if lip < .05: return {"mouth": 0.}
    k = int(t * 9 + seed) % len(SH)
    o = {"mouth": float(min(1, lip * 1.15)), "mshape": SH[k] if lip > .25 else "M"}
    if lip - t_prev_lip > .18: o["head"] = -1.5 * nodamp
    return o
