"""4 taang wala wajood (bhoot/jaanwar): 4 taangon ke jor (fl, fr, bl, br) phase farq se. Rig mein extra jor: hip_fl, kn_fl ..."""
import numpy as np
from ..core.ease import ss, lerp, window, noise1, in_out, out_back, anticip, settle, out_cubic, in_cubic
from ..core.ik import two_bone
KW = ['t0', 't1', 'rate', 'amp', 'gait']
PH = dict(walk=dict(fl=0, br=.25, fr=.5, bl=.75), trot=dict(fl=0, br=0, fr=.5, bl=.5), gallop=dict(fl=0, fr=.1, bl=.5, br=.6))
def pose(t, t0=0, t1=None, rate=1., amp=1., gait="walk"):
    o = {}
    for leg, p0 in PH[gait].items():
        p = 2 * np.pi * ((t - t0) * rate + p0); sw = max(0., np.sin(p + .9))
        o[f"hip_{leg}"] = 22 * amp * np.sin(p); o[f"kn_{leg}"] = (-1 if leg[0] == "f" else 1) * (8 + 40 * sw) * amp
    o["root"] = (0, -3 * amp * abs(np.sin(2 * np.pi * (t - t0) * rate * 2)), 0, 1)
    return o
