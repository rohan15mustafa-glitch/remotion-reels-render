"""Kaanpna (darr/sardi): poora jism RIGID 0.5 deg 9Hz (shakal nahi badalti), daant/haath saath. Sirf darr wali line par."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'amp', 'seed']
def pose(t, t0=0, t1=None, amp=1., seed=0):
    v = noise1(t * 9, seed, 2) * amp
    return {"root": (v * 1.2, 0, v * .5, 1), "sh_l": v * 2, "sh_r": -v * 2, "eyes": .92}
