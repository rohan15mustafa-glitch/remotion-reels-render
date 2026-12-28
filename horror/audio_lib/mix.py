"""Mix ke auzaar: music ko aawaz ke neeche (duck), jhatke se pehle cheezen band (subtract), aakhir mein barabar loudness."""
import numpy as np

def duck(music, vo_env, sr=48000, depth=.55, base=.2):
    """vo_env = aawaz ki |x| track. Bolte waqt music neeche"""
    k = 480; e = np.convolve(np.abs(vo_env)[::k], np.ones(60) / 60, "same")
    e = np.interp(np.arange(len(music)) / k, np.arange(len(e)), e)
    return music * base * (1 - depth * np.clip(e / .05, 0, 1))

def subtract_before(g, sr, hits, pre=1.0, fade=.6):
    """har jhatke se pehle (pre sec) gain 0: 'music pehle, phir hawa' — g gain track"""
    t = np.arange(len(g)) / sr
    for h in hits:
        g = g * np.where((t > h - pre - fade) & (t < h), np.clip((h - pre - t) / fade, 0, 1), 1)
    return g

def lufs_like(x, sr=48000):
    """takreeban loudness (gated RMS dB)"""
    n = int(.4 * sr); m = len(x) // n * n; b = np.sqrt((x[:m].reshape(-1, n) ** 2).mean(1) + 1e-12); db = 20 * np.log10(b)
    return float(10 * np.log10(np.mean(10 ** (db[db > -50] / 10))))

def master(st, sr=48000, target=-14.):
    """stereo (N,2) -> -14 LUFS jaisa + soft limit"""
    m = st.mean(1); g = 10 ** ((target - lufs_like(m, sr)) / 20); y = np.tanh(st * g * 1.05) / 1.05
    return y * min(1, .97 / (np.abs(y).max() + 1e-9))
