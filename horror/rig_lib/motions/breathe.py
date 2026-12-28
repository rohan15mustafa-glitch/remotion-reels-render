"""Saans: SIRF close-up mein aur sirf jab likha ho. Kandhe (bazu) 0.6 deg, koi khinchaav nahi. Default amp=0 (user: khara banda 1% bhi na hile)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['amp', 'rate']
def pose(t, amp=0., rate=.28):
    if not amp: return {}
    v = np.sin(2 * np.pi * rate * t) * amp
    return {"sh_l": -.6 * v, "sh_r": .6 * v}
