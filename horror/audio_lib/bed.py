"""Darr ki dhun aur sfx khud banao (copyright-free, code se). Sab mono float64."""
import numpy as np
from .enhance import lowpass, highpass, band, reverb, roughness
R = np.random.default_rng(9)
def _t(sec, sr): return np.arange(int(sec * sr)) / sr

def drone(sec, sr=48000, f=55., detune=.6, lfo=.07, noise=.25):
    """neeche ki gunjan: 2 thore besure sur (dheemi dhadkan), minor second upar halka, filter LFO se chalta"""
    t = _t(sec, sr); y = np.sin(2 * np.pi * f * t) + np.sin(2 * np.pi * (f + detune) * t) + .35 * np.sin(2 * np.pi * f * 1.0595 * 2 * t)
    y += noise * lowpass(R.normal(size=len(t)), sr, 220)
    y *= .6 + .4 * np.sin(2 * np.pi * lfo * t); f_ = np.ones_like(y)
    return y / (np.abs(y).max() + 1e-9) * .5

def room_tone(sec, sr=48000, a=.02):
    """poori khamoshi ki jagah: kamre ki halki saans"""
    return lowpass(highpass(R.normal(size=int(sec * sr)), sr, 60), sr, 900) * a

def heartbeat(sec, sr=48000, bpm=70, a=.8):
    t = _t(sec, sr); y = np.zeros_like(t); p = 60 / bpm
    for k in np.arange(0, sec, p):
        for d, g in ((0, 1.), (.17, .7)):
            i = int((k + d) * sr); n = int(.18 * sr); q = np.arange(n) / sr
            if i + n < len(y): y[i:i + n] += np.sin(2 * np.pi * (48 + 30 * np.exp(-q * 30)) * q) * np.exp(-q * 22) * g
    return y * a

def riser(sec, sr=48000, a=.6):
    """crescendo: noise + upar jaata sur, aakhir mein KATA (jhatke se pehle khamoshi ke liye)"""
    t = _t(sec, sr); f = 80 * (1 + 6 * (t / sec) ** 2)
    y = np.sin(2 * np.pi * np.cumsum(f) / sr) * .5 + band(R.normal(size=len(t)), sr, 800, 6000) * (t / sec) ** 2
    return y * (t / sec) ** 1.5 * a

def hit(sr=48000, a=1.):
    """jhatke ki aawaz: neeche ka dhamaka + beech ka jism + upar ki cheekh, sab EK saath"""
    n = int(1.6 * sr); q = np.arange(n) / sr
    low = np.sin(2 * np.pi * (40 + 60 * np.exp(-q * 18)) * q) * np.exp(-q * 4)
    mid = band(R.normal(size=n), sr, 200, 1500) * np.exp(-q * 9)
    hi = roughness(np.sin(2 * np.pi * (1800 + 400 * np.sin(q * 40)) * q) * np.exp(-q * 5), sr, 90, .6)
    return reverb(low + .6 * mid + .35 * hi, sr, 1.8, .3, 6000)[:n] * a

def string_cluster(sec, sr=48000, base=220., a=.3):
    """besure taar (tremolo, minor second): khatra"""
    t = _t(sec, sr); y = 0
    for k, m in enumerate((1, 1.0595, 1.4142, 1.498)):
        y = y + np.sign(np.sin(2 * np.pi * base * m * t + k)) * .25
    y = lowpass(y, sr, 2500) * (.6 + .4 * np.sin(2 * np.pi * 11 * t))
    return y * a

def reverse_swell(x, sr=48000, sec=1.2):
    """kisi aawaz ka ulta + goonj: jhatke ki taraf kheenchta"""
    y = reverb(x[:int(sec * sr)], sr, 2., .6)[::-1]; return y / (np.abs(y).max() + 1e-9)

def whisper_layer(sec, sr=48000, a=.15):
    """be-maani sargoshiyan (peeche): noise ko lafzon jaisi shakal"""
    t = _t(sec, sr); env = np.clip(np.sin(2 * np.pi * 3.1 * t) * np.sin(2 * np.pi * .7 * t), 0, 1) ** 2
    y = band(R.normal(size=len(t)), sr, 1500, 7000) * env
    return reverb(y, sr, 2.5, .5)[:len(t)] * a
