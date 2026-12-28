"""Aawaz saaf aur bhari (numpy/scipy, CPU). Sab: x mono float64, sr -> x"""
import subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

def highpass(x, sr, f, o=2): return sosfilt(butter(o, f, "hp", fs=sr, output="sos"), x)
def lowpass(x, sr, f, o=2): return sosfilt(butter(o, f, "lp", fs=sr, output="sos"), x)
def band(x, sr, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "bp", fs=sr, output="sos"), x)
def shelf(x, sr, f, db):
    """neeche ka shelf: f se neeche db"""
    return x + (10 ** (db / 20) - 1) * lowpass(x, sr, f)
def peak(x, sr, f, db, q=1.2):
    return x + (10 ** (db / 20) - 1) * band(x, sr, f / (1 + 1 / (2 * q)), f * (1 + 1 / (2 * q)))
def comp(x, sr, thr=-20, ratio=3., att=.005, rel=.08):
    env = np.abs(x); a, r = np.exp(-1 / (att * sr)), np.exp(-1 / (rel * sr)); e = np.zeros_like(x); v = 0.
    # tez version: block wise RMS
    n = int(sr * .01); m = len(x) // n * n
    rms = np.sqrt((x[:m].reshape(-1, n) ** 2).mean(1) + 1e-12); db = 20 * np.log10(rms)
    g = np.where(db > thr, (thr + (db - thr) / ratio) - db, 0.)
    sm = np.zeros_like(g); v = 0.
    for i, q in enumerate(g): v = q + (v - q) * (.6 if q < v else .92); sm[i] = v
    gl = np.repeat(10 ** (sm / 20), n); gl = np.r_[gl, np.full(len(x) - m, gl[-1] if len(gl) else 1)]
    return x * gl
def deess(x, sr, f=6500, thr=.25):
    s = highpass(x, sr, f, 4); n = int(sr * .005); m = len(x) // n * n
    e = np.sqrt((s[:m].reshape(-1, n) ** 2).mean(1)); ref = np.sqrt((x[:m].reshape(-1, n) ** 2).mean(1)) + 1e-9
    g = np.clip(thr / np.maximum(e / ref, 1e-9), .35, 1); g = np.r_[np.repeat(g, n), np.ones(len(x) - m)]
    return x - s * (1 - g)
def loud(x, target=.14):
    v = x[np.abs(x) > .02]; return x / (np.sqrt((v ** 2).mean()) + 1e-9) * target if len(v) else x
def limit(x, ceil=.95): return np.tanh(x / ceil) * ceil

def voice(x, sr, presence=2.5, comp_db=None, comp=3.):
    """VO chain: 70Hz se neeche kaato, 300Hz ki gadgad -2dB, 3.5kHz saaf +presence, de-ess, compressor, barabar awaaz"""
    x = highpass(x, sr, 70, 2); x = peak(x, sr, 300, -2.); x = peak(x, sr, 3500, presence); x = deess(x, sr)
    x = globals()["comp"](x, sr, -22, comp); return loud(x)

def reverb(x, sr, sec=1.2, wet=.2, lp=4000, seed=5):
    r = np.random.default_rng(seed); n = int(sec * sr); i = lowpass(highpass(r.normal(size=n) * np.exp(-np.arange(n) / sr * 5 / sec), sr, 150), sr, lp)
    i /= np.sqrt((i ** 2).sum()); y = np.pad(x, (0, n - 1)) * (1 - wet * .4) + fftconvolve(x, i) * wet
    return y[:len(x) + int(sr * sec * .5)]

def pitch(x, sr, f):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"asetrate={int(sr * f)},aresample={sr},atempo={1 / f:.4f}", "-f", "f64le", "-"], input=x.astype(np.float64).tobytes(), capture_output=True, check=True)
    y = np.frombuffer(p.stdout, np.float64).copy(); return np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]

def roughness(x, sr, hz=70, depth=.35):
    """cheekh wali laraz: 30-150 Hz amplitude modulation (alarm ka asar)"""
    t = np.arange(len(x)) / sr; return x * (1 - depth + depth * (.5 + .5 * np.sin(2 * np.pi * hz * t)))

def ghost(x, sr, down=.78):
    """bhoot: asal + octave neechi tah + 20ms double + lambi andheri goonj, jism kam (hp 300)"""
    lo = pitch(x, sr, down); d = np.pad(x, (int(.022 * sr), 0))[:len(x)]
    y = .7 * x + .6 * lo + .3 * pitch(d, sr, 1.012)
    y = highpass(y, sr, 300 if down < 1 else 500); y = reverb(y, sr, 2.6, .45, 2800)
    return loud(roughness(y, sr, 45, .12))
