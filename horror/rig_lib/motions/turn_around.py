"""Mudna: aadhe waqt par flip (side->side) ya tasveer badlo (side->peeth). Beech mein 1 frame scale-x 0.6 (sirf 0.04s) taake jhatka na lage."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'dur']
def pose(t, t0=0, t1=None, dur=.25):
    d = t - t0
    return {"flip": bool(d >= dur / 2), "root": (0, 0, 0, 1)}
