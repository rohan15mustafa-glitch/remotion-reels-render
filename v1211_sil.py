"""Khamoshi ehtiyaat se: sirf 0.6s+ ki khamoshi, -45dB, 0.25s padding (alfaaz na katein)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor.ffmpeg_tools import detect_silences, keep_segments, probe
v = Path("public/a-roll/v1211-raw.mkv")
info = probe(v)
sil = detect_silences(v, -45, 0.6, info.duration)
keep = keep_segments(sil, info.duration, 0.25)
Path("analysis/v1211.silkeep.json").write_text(json.dumps(keep))
print(len(sil), "silences; kept", round(sum(b - a for a, b in keep), 1), "of", round(info.duration, 1))
