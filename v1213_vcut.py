"""v1213: keep list + clone-aawaz inserts -> public/a-roll/v1213.mp4 (trim/atrim + concat, sync pakka, 30fps)"""
import json, subprocess
from pathlib import Path
k = json.loads(Path("analysis/v1213.keep.json").read_text())
ins = json.loads(Path("analysis/v1213.inserts.json").read_text()) if Path("analysis/v1213.inserts.json").exists() else []
ins = sorted(ins, key=lambda i: i["pn"])
inputs = ["-i", "public/a-roll/v1213-raw.mkv"]
for j, i in enumerate(ins):
    inputs += ["-i", i["wav"]]
segs = []  # ("raw", a, b) | ("ins", j)
placed = set()
for a, b in k:
    for j, i in enumerate(ins):
        if j not in placed and i["pn"] <= a:
            segs.append(("ins", j)); placed.add(j)
    cur = a
    for j, i in enumerate(ins):
        if j not in placed and a < i["pn"] <= b:
            segs.append(("raw", cur, i["pn"])); segs.append(("ins", j)); placed.add(j); cur = i["pn"]
    if b - cur > 0.01:
        segs.append(("raw", cur, b))
for j in range(len(ins)):
    if j not in placed:
        segs.append(("ins", j))
parts, labels = [], ""
for n, s in enumerate(segs):
    if s[0] == "raw":
        _, a, b = s
        parts.append(f"[0:v]trim=start={a:.4f}:end={b:.4f},setpts=PTS-STARTPTS[v{n}];[0:a]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS[a{n}]")
    else:
        i = ins[s[1]]; p, D = i["pn"], i["D"]
        parts.append(f"[0:v]trim=start={p:.4f}:end={p + D:.4f},setpts=PTS-STARTPTS[v{n}];[{s[1] + 1}:a]loudnorm=I=-18.3:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,adelay=200|200,apad,atrim=0:{D:.4f},asetpts=PTS-STARTPTS[a{n}]")
    labels += f"[v{n}][a{n}]"
fc = ";".join(parts) + f";{labels}concat=n={len(segs)}:v=1:a=1[v][a];[v]fps=30[vo]"
Path("../work_download69/vcut1212.txt").write_text(fc)
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-/filter_complex", "../work_download69/vcut1212.txt", "-map", "[vo]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "public/a-roll/v1213.mp4"], check=True)
print("DONE", round(sum(b - a for a, b in k) + sum(i["D"] for i in ins), 3), "inserts", len(ins))
