"""Camera ki taraf chalna (SAAMNE wali kathputli, gehrai wala raasta). Bazu halka jhool, 2 Hz chhota uchhaal, koolhe ka 0.8 deg jhool.
Wide shot mein pair chhote hon (h < 300) ya frame/cheez ke peeche chhupe hon; close mein frame kamar tak. Size raaste se (bg.depth_point)."""
import numpy as np
KW = ['t0', 't1', 'rate', 'amp']
def pose(t, t0=0, t1=None, rate=.95, amp=1.):
    ph = 2 * np.pi * (t - t0) * rate; a = np.sin(ph)
    return {"sh_l": -6 * a * amp, "sh_r": -6 * a * amp, "el_l": 6 * amp, "el_r": -6 * amp,
            "hip_l": 2.5 * a * amp, "hip_r": 2.5 * a * amp, "root": (1.5 * a * amp, -3 * abs(np.cos(ph)) * amp, .8 * a * amp, 1)}
