"""Rona: sar jhuka, aankh adh-band, kandhe 2Hz siskiyan (rigid)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1']
def pose(t, t0=0, t1=None):
    d = t - t0; e = in_out(d / .5); sob = max(0, np.sin(d * 2 * np.pi * 1.9)) ** 3
    return {"eyes": 1 - .55 * e, "gaze": (0, .6 * e), "root": (0, 2 * e - 1.5 * sob, 0, 1), "sh_l": 4 * sob, "sh_r": -4 * sob}
