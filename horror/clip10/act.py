import numpy as np
FPS = 24
TL = dict(s1=0., s2=2.1, s3=5.1, s4=6.7, s5=8.6, end=10.0)
VO = {}


def ss(a, b, x):
    q = np.clip((x - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


def keys(t, K):
    """K = [(t, v, andaz)]: s = naram, o = overshoot, f = jhat se, h = thehra"""
    y = np.full(len(t), float(K[0][1]))
    for (a, v0, *_), (b, v1, *m) in zip(K, K[1:]):
        i = (t >= a) & (t <= b)
        q = (t[i] - a) / (b - a)
        m = m[0] if m else "s"
        if m == "o":                         # tayyari + aage nikal kar wapas
            e = 1 - np.exp(-6.2 * q) * np.cos(7.4 * q) - .07 * np.sin(np.pi * np.clip(q / .16, 0, 1)) * (q < .16)
            e = e / (1 - np.exp(-6.2) * np.cos(7.4)) if abs(1 - np.exp(-6.2) * np.cos(7.4)) > .5 else e
        elif m == "f":
            e = 1 - (1 - q) ** 3
        elif m == "h":
            e = np.where(q < 1, 0, 1)
        else:
            e = q * q * (3 - 2 * q)
        y[i] = v0 + (v1 - v0) * e
        y[t > b] = v1
    return y
