"""Secondary motion (baal/dupatta/chunri ke ALAG hisse ke liye): jism ruke to thora aage nikal kar wapas (spring). Sirf alag layer par, kabhi jism par nahi."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'drive', 'joint']
from ..core.ease import spring_track
def pose(t, t0=0, t1=None, drive=None, joint="hair"):
    if drive is None: return {}
    return {joint: float(spring_track(drive, t, 2.2, .35) - drive(t))}
