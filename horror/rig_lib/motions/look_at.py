"""Kisi ki taraf dekhna: nazar pehle (2 frame), phir sar 3 deg us taraf. x=-1 baayen, +1 daayen."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'x', 'y']
def pose(t, t0=0, t1=None, x=1., y=0.):
    d = t - t0
    return {"gaze": (x * .8, y * .5), "head": -x * 3 * in_out((d - .08) / .3)}
