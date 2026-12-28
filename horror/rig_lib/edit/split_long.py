"""Ek Zyada (2026-12-29): koi shot 5s se lamba na rahe. anim.py mein SH ke 'end' ke baad chalao:
SH = split_long(SH, D["dur"])  -> lambe shot barabar tukdon (<= ~3.2s) mein, har tukda naya zaviya (wahi markaz, zoom tang/khula, had 1.0-2.8)."""
import numpy as np

def alt(cam, k):
    def c(t, p):
        q = cam(t, p) if callable(cam) else cam; z = q[0]
        z2 = z * (1.22, 1.12, 1.32)[k % 3] if z < 2.2 else max(1.0, z * (.78, .86, .72)[k % 3])
        return (min(2.8, z2), q[1], q[2], q[3])
    return c

def split_long(SH, dur, mx=5.0, piece=3.2):
    X = []
    for s in SH:
        d = s["end"] - s["t"]
        if d > mx:
            n = int(np.ceil(d / piece))
            for k in range(1, n):
                q = dict(s); q["t"] = s["t"] + d * k / n; q["cam"] = alt(s["cam"], k - 1); X.append(q)
    SH = sorted(SH + X, key=lambda s: s["t"])
    for j, s in enumerate(SH): s["end"] = SH[j + 1]["t"] if j + 1 < len(SH) else dur
    return SH
