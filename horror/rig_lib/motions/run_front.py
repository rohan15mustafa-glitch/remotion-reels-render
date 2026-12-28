"""Camera ki taraf daurna (SAAMNE wali kathputli, gehrai wale raaste ke liye: corridor/surang). Frame seena/kamar tak rakho (pair frame ke bahar),
taake saamne rukh mein ghutna na morna pare. Bazu halka jhool (pump nahi, saamne rukh mein ajeeb lagta), jism 2.6 Hz uchhaal, halka aage jhukna, sar ulta jhool.
Saath camera: C.handheld(pull_back) taake corridor peeche bhaagta lage. Size dheere barhe (s0 -> s1)."""
import numpy as np
from ..core.ease import lerp
KW = ['t0', 't1', 'rate', 'amp', 's0', 's1']
def pose(t, t0=0, t1=None, rate=1.35, amp=1., s0=1., s1=1.08):
    ph = 2 * np.pi * (t - t0) * rate; L = (t1 - t0) if t1 else 3.; p = np.clip((t - t0) / L, 0, 1)
    a = np.sin(ph)
    # saamne rukh mein bazu ka pump (kohni 90) seene par ajeeb lagta hai (test 2026-12-28): sirf halka jhool, daur ka asar uchhaal + camera se
    return {"sh_l": (-6 + 9 * a) * amp, "el_l": (12 + 14 * a) * amp, "sh_r": (6 + 9 * a) * amp, "el_r": (-12 + 14 * a) * amp,
            "head": -1.5 * a * amp, "root": (2 * a * amp, -7 * abs(np.cos(ph)) * amp, 1.2 * a * amp, lerp(s0, s1, p))}
