"""Sar tedha (sawal, shak, bhoot ka ghalat zaviya). ang deg; speed se dheema ya jhatke se."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'ang', 'speed']
def pose(t, t0=0, t1=None, ang=10., speed=.6):
    return {"head": ang * in_out((t - t0) / speed)}
