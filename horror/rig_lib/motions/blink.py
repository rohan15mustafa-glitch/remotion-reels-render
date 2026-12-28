"""Palak: 2-6 sec ke be-tarteeb faasle, har 5 mein 1 dohri, band 0.07s, khulna 0.12s. Darr mein zyada. Sirf palak ki layer, khaal nahi."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['seed', 'nerv']
def pose(t, seed=0, nerv=0.):
    r = np.random.default_rng(int(seed * 101) + 7); T = -r.uniform(0, 3)
    while T < t + 1:
        g = r.uniform(2., 6.) * (1 - .55 * nerv); T += g
        for k in ([0, .32] if r.random() < .2 else [0]):
            d = t - (T + k)
            if 0 <= d < .2:
                return {"eyes": float(1 - (ss(0, .06, d) if d < .08 else 1 - ss(.08, .2, d)))}
    return {}
