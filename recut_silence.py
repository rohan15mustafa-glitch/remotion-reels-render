"""Saaf awaaz (vocals.wav) par silence dhoond kar video + vocals + captions ko dobara cut karta hai."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor.ffmpeg_tools import cut_segments, detect_silences, keep_segments, probe, run_ffmpeg  # noqa: E402

A = Path("public/a-roll")
video, vocals = A / "part1-full.mp4", A / "part1-full.vocals.wav"
info = probe(video)
keep = keep_segments(detect_silences(vocals, -40, 0.3, info.duration), info.duration, 0.1)
print("kept", round(sum(b - a for a, b in keep), 1), "of", round(info.duration, 1), flush=True)


def remap(t: float) -> float:
    off = 0.0
    for a, b in keep:
        if t < a:
            return off
        if t <= b:
            return off + t - a
        off += b - a
    return off


# captions + segment starts
cap = json.loads((A / "part1-full.captions.json").read_text(encoding="utf-8"))
for c in cap["captions"]:
    c["startMs"] = round(remap(c["startMs"] / 1000) * 1000)
    c["endMs"] = max(c["startMs"] + 40, round(remap(c["endMs"] / 1000) * 1000))
    c["timestampMs"] = (c["startMs"] + c["endMs"]) // 2
cap["durationMs"] = round(sum(b - a for a, b in keep) * 1000)
(A / "part1-tight.captions.json").write_text(json.dumps(cap, ensure_ascii=False), encoding="utf-8")
starts = json.loads(Path("analysis/part1-full.starts.json").read_text())
Path("analysis/part1-tight.starts.json").write_text(json.dumps([round(remap(s), 2) for s in starts]))
Path("analysis/part1-tight.keep.json").write_text(json.dumps(keep))

# vocals cut
expr = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in keep)
script = A / "part1-tight.vocals.filter.txt"
script.write_text(f"aselect='{expr}',asetpts=N/SR/TB", encoding="utf-8")
run_ffmpeg(["-i", str(vocals), "-/af", str(script), str(A / "part1-tight.vocals.wav")])
print("vocals done", flush=True)
# video cut (audio not needed, but kept for safety)
cut_segments(video, A / "part1-tight.mp4", keep, info)
print(probe(A / "part1-tight.mp4"))
