import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor.ffmpeg_tools import find_tool
k = json.loads(Path("analysis/v1208.keep.json").read_text())
ff = find_tool("ffmpeg"); W = Path("work/v1208cut"); W.mkdir(parents=True, exist_ok=True)
chunks = [k[i:i + 30] for i in range(0, len(k), 30)]
lst = []
for n, ch in enumerate(chunks):
    t0 = ch[0][0]; t1 = ch[-1][1]
    expr = "+".join(f"between(t,{a - t0:.3f},{b - t0:.3f})" for a, b in ch)
    out = W / f"c{n:02d}.mp4"
    subprocess.run([ff, "-v", "error", "-y", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", "public/a-roll/v1208-raw.mp4", "-an",
                    "-vf", f"fps=30,select='{expr}',setpts=N/FRAME_RATE/TB", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", str(out)], check=True)
    lst.append(f"file '{out.resolve().as_posix()}'"); print("chunk", n, "/", len(chunks), flush=True)
(W / "list.txt").write_text("\n".join(lst))
subprocess.run([ff, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(W / "list.txt"), "-c", "copy", "public/a-roll/v1208.mp4"], check=True)
print("DONE")
