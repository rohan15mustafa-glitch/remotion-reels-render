"""v1214: 74 clips -> concat. AAWAZ UNTOUCHED (no loudnorm/EQ). Sirf video brightness barabar.
Har clip: video + aawaz same file, aawaz video lambai (8.0) par trim -> PCM mkv -> concat demuxer."""
import re, subprocess, statistics, json
from pathlib import Path
D = Path(r"C:\Users\Muhammad Rohan\OneDrive\Desktop\download")
W = Path("../work_download74/n1214"); W.mkdir(parents=True, exist_ok=True)
clips = sorted(D.glob("*.mp4"), key=lambda p: int(re.match(r"\d+", p.name).group()))
assert len(clips) == 74, len(clips)
def yavg(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", "fps=1,scale=160:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"], capture_output=True, text=True)
    v = [float(x) for x in re.findall(r"YAVG=([\d.]+)", r.stdout + r.stderr)]
    return statistics.mean(v) if v else 0
def vdur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)
ys = [yavg(c) for c in clips]
target = statistics.median(ys)
print("brightness median", round(target, 1), flush=True)
lst, t, joins = [], 0.0, []
for i, (c, y) in enumerate(zip(clips, ys)):
    b = max(-0.08, min(0.08, (target - y) / 255))
    d = vdur(c)
    out = W / f"n{i+1:02d}.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(c), "-vf", f"eq=brightness={b:.4f}", "-t", f"{d:.3f}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", str(out)], check=True)
    lst.append(f"file '{out.resolve().as_posix()}'")
    t += d; joins.append(round(t, 3))
    if (i + 1) % 10 == 0: print("clip", i + 1, flush=True)
(W / "list.txt").write_text("\n".join(lst))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(W / "list.txt"), "-c", "copy", "public/a-roll/v1214-raw.mkv"], check=True)
Path("analysis/v1214.joins.json").write_text(json.dumps(joins[:-1]))
print("DONE", t)
