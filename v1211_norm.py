"""77 clips: har clip ki aawaz (loudnorm -16 LUFS) aur roshni (median brightness) barabar -> concat -> public/a-roll/v1211-raw.mp4"""
import re, subprocess, statistics
from pathlib import Path
D = Path(r"C:\Users\Muhammad Rohan\OneDrive\Desktop\download")
W = Path("../work_download77/norm"); W.mkdir(parents=True, exist_ok=True)
clips = sorted(D.glob("*.mp4"), key=lambda p: int(re.match(r"\d+", p.name).group()))
assert len(clips) == 77, len(clips)
def yavg(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", "fps=1,scale=160:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"], capture_output=True, text=True)
    v = [float(x) for x in re.findall(r"YAVG=([\d.]+)", r.stdout + r.stderr)]
    return statistics.mean(v) if v else 0
ys = [yavg(c) for c in clips]
target = statistics.median(ys)
print("brightness median", round(target, 1), "min", round(min(ys), 1), "max", round(max(ys), 1), flush=True)
lst = []
for i, (c, y) in enumerate(zip(clips, ys)):
    b = max(-0.08, min(0.08, (target - y) / 255))
    out = W / f"n{i+1:02d}.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(c), "-vf", f"eq=brightness={b:.4f}", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad",
                    "-t", "8.0", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(out)], check=True)
    lst.append(f"file '{out.resolve().as_posix()}'")
    if (i + 1) % 10 == 0: print("clip", i + 1, flush=True)
(W / "list.txt").write_text("\n".join(lst))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(W / "list.txt"), "-c", "copy", "public/a-roll/v1211-raw.mkv"], check=True)
# clip jor ke waqt (raw timeline) transitions ke liye
t, joins = 0.0, []
for c in sorted(W.glob("n*.mkv")):
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(c)], capture_output=True, text=True).stdout)
    t += d; joins.append(round(t, 3))
Path("analysis/v1211.joins.json").write_text(str(joins[:-1]))
print("DONE", len(joins) - 1, "joins")
