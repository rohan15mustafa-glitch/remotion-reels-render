"""v1208: silence keep minus retakes -> v1208.mp4 + v1208.vocals.wav; keep list saved for remap."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor.ffmpeg_tools import cut_segments, probe, run_ffmpeg
A = Path("public/a-roll")
keep = json.loads(Path("analysis/v1208.silkeep.json").read_text())
DROPS = [(396.2, 398.0), (603.44, 604.95)]  # retakes: "lekin ye koi naya khatra nahi" (dobara kaha), "abhi se apne safety plans" (dobara)
out = []
for a, b in keep:
    segs = [(a, b)]
    for da, db in DROPS:
        nxt = []
        for x, y in segs:
            if db <= x or da >= y: nxt.append((x, y)); continue
            if x < da: nxt.append((x, da))
            if db < y: nxt.append((db, y))
        segs = nxt
    out += [s for s in segs if s[1] - s[0] > 0.12]
Path("analysis/v1208.keep.json").write_text(json.dumps(out))
print("kept", round(sum(b - a for a, b in out), 2), len(out), flush=True)
expr = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in out)
s = A / "v1208.vocals.filter.txt"; s.write_text(f"aselect='{expr}',asetpts=N/SR/TB", encoding="utf-8")
run_ffmpeg(["-i", str(A / "v1208-raw.vocals.wav"), "-/af", str(s), str(A / "v1208.vocals.wav")])
print("vocals ok", flush=True)
info = probe(A / "v1208-raw.mp4")
cut_segments(A / "v1208-raw.mp4", A / "v1208.mp4", out, info)
print(probe(A / "v1208.mp4"))
