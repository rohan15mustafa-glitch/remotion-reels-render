"""Frame mein aana/jaana: x shuru->aakhir (anim mein root dx), walk ke saath milao."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'x0', 'x1']
def pose(t, t0=0, t1=None, x0=-300, x1=0):
    L = (t1 - t0) if t1 else 2.
    return {"root": (lerp(x0, x1, np.clip((t - t0) / L, 0, 1)), 0, 0, 1)}
