"""Easing, spring (second-order dynamics), narm noise. Sab harkaton ki bunyad."""
import numpy as np

def clamp01(x): return float(np.clip(x, 0, 1))
def ss(a, b, x):
    q = np.clip((x - a) / (b - a + 1e-9), 0, 1); return q * q * (3 - 2 * q)
def lerp(a, b, t): return a + (b - a) * t
def in_out(t): t = clamp01(t); return t * t * (3 - 2 * t)
def in_cubic(t): t = clamp01(t); return t ** 3
def out_cubic(t): t = clamp01(t); return 1 - (1 - t) ** 3
def out_back(t, s=1.70158):
    t = clamp01(t) - 1; return 1 + t * t * ((s + 1) * t + s)          # overshoot ~8% phir tikna
def anticip(t, a=.18):
    """pehle ulta (anticipation), phir tez aage. 0..1 -> -a..1"""
    t = clamp01(t)
    return -a * np.sin(np.pi * t / .3) if t < .3 else out_back((t - .3) / .7)
def settle(t, k=7., w=18.):
    """jhatke ke baad damp hilna: 1 - e^-kt cos(wt)"""
    return 1 - np.exp(-k * t) * np.cos(w * t) if t > 0 else 0.

def window(t, t0, t1, fi=.25, fo=.25):
    """action ka wazan: t0 se fi mein aaye, t1 se pehle fo mein jaaye"""
    if t1 is None: t1 = 1e9
    return float(ss(t0, t0 + fi, t) * (1 - ss(t1 - fo, t1, t)))

def noise1(t, seed=0, oct=3):
    """narm 1D noise (-1..1), har seed alag. Idle harkat ke liye, sine se kam robotic"""
    o, a, tot = 0., 1., 0.
    for k in range(oct):
        f = 2 ** k * .7; x = t * f + seed * 17.3 + k * 5.1; i = np.floor(x); u = x - i
        h = lambda n: np.sin(n * 127.1 + seed * 311.7 + k * 74.7) * 43758.5453 % 1 * 2 - 1
        o += a * lerp(h(i), h(i + 1), u * u * (3 - 2 * u)); tot += a; a *= .5
    return o / tot

class Spring:
    """second-order dynamics (f Hz, z damping, r response). Baal, dupatta, haath ka follow-through, camera.
    r<0 = anticipation. Har frame step(target, dt)."""
    def __init__(s, f=2., z=.5, r=0., x0=0.):
        s.k1 = z / (np.pi * f); s.k2 = 1 / (2 * np.pi * f) ** 2; s.k3 = r * z / (2 * np.pi * f)
        s.xp = s.y = x0; s.yd = 0.
    def step(s, x, dt=1 / 24):
        xd = (x - s.xp) / dt; s.xp = x; k2 = max(s.k2, dt * dt / 2 + dt * s.k1 / 2, dt * s.k1)
        s.y = s.y + dt * s.yd; s.yd = s.yd + dt * (x + s.k3 * xd - s.y - s.k1 * s.yd) / k2; return s.y

def spring_track(fn, t, f=2., z=.5, r=0., fps=24, warm=2.):
    """stateless spring: fn(t) ka spring wala jawab t par (warm sec pehle se chala kar). Render kisi bhi frame se shuru ho sake"""
    s = Spring(f, z, r, fn(t - warm)); n = int(warm * fps); y = s.y
    for i in range(n + 1): y = s.step(fn(t - warm + i / fps), 1 / fps)
    return y
