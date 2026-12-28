"""Stop-motion jhatke (ghair-insaani): pose 0.4-1.2s tike, phir 1 frame mein naye ajeeb pose (sar 20-50 deg, kandha). Bilkul smooth nahi."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'seed', 'amt']
def pose(t, t0=0, t1=None, seed=0, amt=1.):
    r = np.random.default_rng(int(seed) + 11); T = t0; P = {}
    while T <= t:
        P = {"head": r.choice([-1, 1]) * r.uniform(15, 50) * amt, "sh_l": -r.uniform(0, 40) * amt, "sh_r": r.uniform(0, 40) * amt, "torso": r.uniform(-6, 6) * amt}
        T += r.uniform(.4, 1.2)
    return P
