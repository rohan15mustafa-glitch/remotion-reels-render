"""Lines (raw time) -> cut timeline captions JSON."""
import json
from pathlib import Path
from v1208_lines import LINES
keep = json.loads(Path("analysis/v1208.keep.json").read_text())
def remap(t):
    off = 0.0
    for a, b in keep:
        if t < a: return off
        if t <= b: return off + t - a
        off += b - a
    return off
caps = []
for a, b, text in LINES:
    s, e = remap(a), remap(b)
    if e - s < 0.15: continue
    words = text.split(); tot = sum(len(w) + 2 for w in words); t = s
    for w in words:
        d = (e - s) * (len(w) + 2) / tot
        caps.append({"text": (" " if caps else "") + w, "startMs": round(t * 1000), "endMs": round((t + d) * 1000), "timestampMs": round((t + d / 2) * 1000), "confidence": None})
        t += d
dur = sum(b - a for a, b in keep)
Path("public/a-roll/v1208.captions.json").write_text(json.dumps({"durationMs": round(dur * 1000), "width": 1280, "height": 720, "fps": 30, "captions": caps}, ensure_ascii=False), encoding="utf-8")
print(len(caps), "words", round(dur, 2))
