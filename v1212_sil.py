"""v1212 khamoshi TIGHT: -38dB, 0.35s+ khamoshi kaato, 0.12s pad (jor par bhi max ~0.3s).
Suspense lines ke baad 1.2s pause rakho. Aawaz untouched - sirf cut list."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor.ffmpeg_tools import detect_silences, probe
def o2n(t):
    k = min(76, int(t // 8.042667)); return k * 8.0 + min(8.0, t - k * 8.042667)
SUSPENSE_OLD = [31.81, 44.61, 56.03, 127.29, 144.51, 196.67, 280.64, 482.59, 517.73, 518.59, 599.81]
SUS = [o2n(t) for t in SUSPENSE_OLD]
v = Path("public/a-roll/v1212-raw.mkv")
dur = probe(v).duration
sil = detect_silences(v, -38, 0.35, dur)
PAD, HOLD = 0.13, 1.2
keep, cur = [], 0.0
for s, e in sorted(sil):
    hold = any(s - 0.5 <= t <= s + 0.4 for t in SUS)
    a = s + (HOLD if hold else PAD)
    b = e - PAD
    if b - a < 0.08:
        continue
    if a - cur > 0.15:
        keep.append((round(cur, 3), round(a, 3)))
    cur = b
if dur - cur > 0.15:
    keep.append((round(cur, 3), round(dur, 3)))
Path("analysis/v1212.silkeep.json").write_text(json.dumps(keep))
print(len(sil), "silences; kept", round(sum(b - a for a, b in keep), 1), "of", round(dur, 1))
