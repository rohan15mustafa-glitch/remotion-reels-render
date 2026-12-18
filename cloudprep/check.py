"""Final video ka khud-kaar check: lambai, khamoshi, sync, black/jami hui tasveer, loudness.
Use: python3 cloudprep/check.py <vid> <final.mp4> <aroll.mp4> <frames> <outdir>"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

vid, final, aroll, frames, O = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), Path(sys.argv[5])
O.mkdir(parents=True, exist_ok=True)
SR, want, bad = 16000, frames / 30, []


def ff(*a):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", *a], capture_output=True)


def pcm(p):
    return np.frombuffer(ff("-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-").stdout, np.int16).astype(np.float32) / 32768


def dur(p, s):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", s, "-show_entries", "stream=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def ts(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


vd, ad = dur(final, "v:0"), dur(final, "a:0")
if abs(vd - want) > 0.15:
    bad.append(f"lambai {vd:.2f}s, plan {want:.2f}s")
if abs(vd - ad) > 0.15:
    bad.append(f"video {vd:.2f}s aur aawaz {ad:.2f}s barabar nahi")

# khamoshi: a-roll par (final mein music hota hai). Har 8s ki apni gunj ke hisaab se had
a, f = pcm(aroll), pcm(final)
x = sosfilt(butter(4, [150, 5000], "bandpass", fs=SR, output="sos"), a)
e = (x[: len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(1)
db = 10 * np.log10(np.convolve(e, np.ones(3) / 3, "same") + 1e-10)
sp = np.zeros(len(db), bool)
for i in range(0, len(db), 800):
    w = db[i:i + 800]
    pk = np.percentile(w, 95)
    sp[i:i + 800] = w > min(max(np.percentile(w, 6) + 7, pk - 32), pk - 18)
edge = np.flatnonzero(np.diff(np.r_[0, (~sp).astype(int), 0]))
gaps = [(s / 100, (t - s) / 100) for s, t in zip(edge[::2], edge[1::2]) if t - s >= 40]
bad += [f"khamoshi {g:.2f}s @ {ts(s)}" for s, g in gaps]

# sync: final ki aawaz a-roll se kitni hati hui hai (shuru, beech, aakhir)
off = []
for p in (0.1, 0.5, 0.9):
    s, n, pad = int(len(a) * p), SR * 12, SR // 2
    s = max(pad, min(s, min(len(a), len(f)) - n - pad))
    if s < pad:
        continue
    q, r = a[s:s + n], f[s - pad:s + n + pad]
    off.append(round((int(np.argmax(fftconvolve(r, q[::-1], "valid"))) - pad) / SR * 1000))
if any(abs(o) > 45 for o in off):
    bad.append(f"sync hila hua: {off} ms")

log = ff("-i", final, "-vf", "fps=10,scale=320:-2,blackdetect=d=0.6:pix_th=0.08,freezedetect=n=0.0005:d=4", "-af", "ebur128", "-f", "null", "-").stderr.decode(errors="replace")
bad += [f"kaali screen {float(d):.1f}s @ {ts(float(s))}" for s, d in re.findall(r"black_start:([\d.]+).*?black_duration:([\d.]+)", log)]
bad += [f"jami hui tasveer @ {ts(float(s))}" for s in re.findall(r"freeze_start: ([\d.]+)", log)]
lufs = float((re.findall(r"I:\s+(-?[\d.]+) LUFS", log) or ["0"])[-1])

n = 24
ff("-v", "error", "-y", "-i", final, "-vf", f"fps={n / max(vd, 1):.6f},scale=320:-2,tile=6x4", "-frames:v", "1", str(O / f"check_{vid}.jpg"))
res = {"ok": not bad, "summary": f"{ts(vd)}, sync {off} ms, {len(gaps)} khamoshi, {lufs} LUFS", "problems": bad}
(O / f"check_{vid}.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
