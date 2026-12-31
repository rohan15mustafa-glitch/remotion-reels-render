"""v1224 ZERO khamoshi: har clip ki apni gunj (noise floor) ke hisaab se limit. Aawaz untouched - sirf cut list.
RAW timeline = script order, 8.0s/clip -> analysis/v1224.silkeep.json"""
import json, subprocess, numpy as np
from pathlib import Path
from scipy.signal import butter, sosfilt
D = 'C:\\Users\\Muhammad Rohan\\OneDrive\\Desktop\\download\\'
O = json.load(open("cloudprep/v1224.order.json")); CL = 8.0; SR = 16000; HOP = 160
A, B, MIN = 0.09, 0.06, 0.2   # lafz ke baad / pehle pad; is se lambi khamoshi kate gi
def load():
    c = Path("../workspace/v1224/a16.npy")
    if c.exists(): return np.load(c)
    p = []
    for n in O:
        a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", D + n, "-vn", "-ac", "1", "-ar", str(SR), "-t", "8", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
        p.append(np.pad(a, (0, int(CL * SR) - len(a))))
    a = np.concatenate(p); np.save(c, a); return a
def env(a):
    a = sosfilt(butter(4, [150, 5000], "bandpass", fs=SR, output="sos"), a)
    r = (a[: len(a) // HOP * HOP].reshape(-1, HOP) ** 2).mean(1)
    return 10 * np.log10(np.convolve(r, np.ones(3) / 3, "same") + 1e-10)
def speech(r):
    sp = np.zeros(len(r), bool); n = int(CL * 100); info = []
    for i in range(len(O)):
        x = r[i * n:(i + 1) * n]; fl = np.percentile(x, 6); pk = np.percentile(x, 95)
        thr = max(fl + 7, pk - 32); thr = min(thr, pk - 18)
        sp[i * n:(i + 1) * n] = x > thr; info.append((O[i].split("_")[0], round(fl), round(pk), round(thr)))
    # 40ms se chhoti "khat" lafz nahi
    e = np.flatnonzero(np.diff(np.r_[0, sp.astype(int), 0]))
    for s, t in zip(e[::2], e[1::2]):
        if t - s < 5: sp[s:t] = False
    return sp, info
def keeps(sp):
    e = np.flatnonzero(np.diff(np.r_[0, sp.astype(int), 0])) / 100; dur = len(sp) / 100
    runs = [list(x) for x in zip(e[::2], e[1::2])]; m = [runs[0]]
    for s, t in runs[1:]:
        if s - m[-1][1] < MIN: m[-1][1] = t
        else: m.append([s, t])
    return [(round(max(0, s - B), 3), round(min(dur, t + A), 3)) for s, t in m]
if __name__ == "__main__":
    sp, info = speech(env(load())); k = [[a, min(b, 349.98)] for a, b in keeps(sp) if a < 349.9]  # clip 44 ki video 6.0s
    Path("analysis/v1224.silkeep.json").write_text(json.dumps(k))
    print(info); print(len(k), "tukde", round(sum(b - a for a, b in k), 1), "of", len(sp) / 100)
