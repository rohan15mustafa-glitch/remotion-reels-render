"""Speaker cutout (alpha PNG) for chosen source frames - rembg bria-rmbg (onnxruntime CPU).
Usage: python v1210_matte.py video outdir frame1,frame2,... | start:end:step  (source fps frames)"""
import os, sys, subprocess, tempfile
from pathlib import Path
os.environ.setdefault("U2NET_HOME", str(Path.home() / ".rembg/models/bria-rmbg"))
from rembg import new_session, remove
from PIL import Image
src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
want = []
for part in sys.argv[3].split(","):
    if ":" in part:
        a, b, s = map(int, part.split(":")); want += list(range(a, b, s))
    else:
        want.append(int(part))
sess = new_session("bria-rmbg")
with tempfile.TemporaryDirectory() as t:
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vf", "scale=960:-2", f"{t}/f%04d.png"], check=True)
    for n, i in enumerate(want):
        o = out / f"m{i:04d}.png"
        if o.exists(): continue
        remove(Image.open(f"{t}/f{i + 1:04d}.png"), session=sess).save(o)
        print(n + 1, "/", len(want), flush=True)
print("done")
