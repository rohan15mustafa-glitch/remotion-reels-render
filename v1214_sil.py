"""v1214 khamoshi TIGHT: cloud silencedetect (-38dB, 0.35s+) -> keep list, pad 0.13, suspense ke baad 1.2s hold. Aawaz untouched - sirf cut list."""
import json
from pathlib import Path
from v1214_events import SILENCE_HITS
SUS = SILENCE_HITS
dur = json.loads(Path("analysis/v1214.joins.json").read_text())["dur"]
sil = json.loads(Path("analysis/v1214.sil.json").read_text())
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
Path("analysis/v1214.silkeep.json").write_text(json.dumps(keep))
print(len(sil), "silences; kept", round(sum(b - a for a, b in keep), 1), "of", round(dur, 1))
