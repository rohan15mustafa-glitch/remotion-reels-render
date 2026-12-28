"""Bhoot ka tairna: 1 Hz se kam, 8px upar neeche, pair zameen par nahi (saya halka)."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'amp', 'rate']
def pose(t, t0=0, t1=None, amp=8., rate=.35):
    return {"root": (0, -18 - amp * np.sin(2 * np.pi * rate * t), .8 * np.sin(2 * np.pi * rate * .5 * t), 1)}
