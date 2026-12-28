"""Camera ki taraf aana (SAAMNE wali kathputli): pair nahi murte; scale barhe, halka 2px uchhaal, kandha baari baari. 'scale' = shuru->aakhir."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 's0', 's1', 'rate']
def pose(t, t0=0, t1=None, s0=.7, s1=1., rate=1.):
    L = (t1 - t0) if t1 else 2.; p = np.clip((t - t0) / L, 0, 1); ph = 2 * np.pi * (t - t0) * rate
    return {"root": (0, -2.5 * abs(np.sin(ph)), .6 * np.sin(ph), lerp(s0, s1, p)), "sh_l": 4 * np.sin(ph), "sh_r": 4 * np.sin(ph)}
