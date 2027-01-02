"""Cloud vcut: raw.mkv + keep list + clone wavs -> a-roll mp4 (trim/atrim + concat, 30fps). Asal aawaz untouched (sirf cut).
Use: python3 cloudprep/vcut.py <raw.mkv> <keep.json> <inserts.json> <vodir> <out.mp4>"""
import json, subprocess, sys
from pathlib import Path
raw, keepf, insf, vodir, outp = sys.argv[1:6]
k = json.loads(Path(keepf).read_text())
ins = sorted(json.loads(Path(insf).read_text()), key=lambda i: i["pn"])
inputs = []
H = 0.5 / 24  # aadha frame: trim hamesha sahi frame uthaye
segs, placed = [], set()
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
def add(*x):
    inputs.extend(x); return inputs.count("-i") - 1
for n, s in enumerate(segs):
    if s[0] == "raw":
        _, a, b = s
        st = max(0, a - H); off = a - st
        k_ = add("-ss", f"{st:.6f}", "-t", f"{b - st + 0.2:.6f}", "-i", raw)
        parts.append(f"[{k_}:v]trim=start=0:end={b - a:.6f},setpts=PTS-STARTPTS,scale=1280:720:flags=lanczos,setsar=1[v{n}];[{k_}:a]atrim=start={off:.6f}:end={off + b - a:.6f},asetpts=PTS-STARTPTS[a{n}]")
    else:
        i = ins[s[1]]; vs, D = i.get("vs", i["pn"]), i["D"]
        st = max(0, vs - H)
        kv = add("-ss", f"{st:.6f}", "-t", f"{D + 0.2:.6f}", "-i", raw)
        ka = add("-i", str(Path(vodir) / Path(i["wav"]).name))
        parts.append(f"[{kv}:v]trim=start=0:end={D:.6f},setpts=PTS-STARTPTS,scale=1280:720:flags=lanczos,setsar=1[v{n}];[{ka}:a]loudnorm=I={i.get('lufs', -18.9)}:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,adelay={round(i.get('pad', 0.2) * 1000)}|{round(i.get('pad', 0.2) * 1000)},apad,atrim=0:{D:.6f},asetpts=PTS-STARTPTS[a{n}]")
    labels += f"[v{n}][a{n}]"
fc = ";".join(parts) + f";{labels}concat=n={len(segs)}:v=1:a=1[v][a];[v]fps=30,scale=1920:1080:flags=lanczos,unsharp=5:5:0.45:3:3:0[vo]"
Path("vcut_fc.txt").write_text(fc)
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex_script", "vcut_fc.txt", "-map", "[vo]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", outp], check=True)
want = sum(b - a for a, b in k) + sum(i["D"] for i in ins)
for st in ("v:0", "a:0"):
    got = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", st, "-show_entries", "stream=duration", "-of", "csv=p=0", outp], capture_output=True, text=True).stdout)
    print(st, "want", round(want, 3), "got", got, flush=True)
    if abs(got - want) > 0.08:
        sys.exit("DRIFT! a-roll plan ke barabar nahi")
print("VCUTDONE", round(sum(b - a for a, b in k) + sum(i["D"] for i in ins), 3), "inserts", len(ins))
