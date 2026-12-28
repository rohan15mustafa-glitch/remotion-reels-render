"""Khara banda: KUCH NAHI hilta (user ka hukm). Sirf jab weight=1 diya: har 6-9 sec ek dafa wazan ek pair se doosre par (root 2px)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['weight', 'seed']
def pose(t, weight=0., seed=0):
    if not weight: return {}
    r = np.random.default_rng(int(seed) + 3); T, side = 0., 1
    while T < t: T += r.uniform(6, 9); side = -side
    return {"root": (side * 2 * weight * ss(T - 9, T - 8, t), 0, 0, 1)}
