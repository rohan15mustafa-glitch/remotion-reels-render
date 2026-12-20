"""raw/ ke jore -> src9/<asal naam>.jpg + jaanch sheet. python kaato_sab.py <horror/vid>"""
import sys, os, glob, json, subprocess
from PIL import Image, ImageDraw
v = sys.argv[1]; N = json.load(open(f"{v}/naam.json"))
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "do_mein_kaato.py"), f"{v}/raw", "/tmp/kata"], check=True)
os.makedirs(f"{v}/src9", exist_ok=True); done = []; bad = []
for f in sorted(glob.glob(f"{v}/raw/*.*")):
    n = os.path.splitext(os.path.basename(f))[0]
    if n.startswith("."): continue
    nm = N.get(n, [n + "_1", n + "_2"])
    if os.path.exists(f"/tmp/kata/{n}_1.png"):
        for i in (1, 2):
            Image.open(f"/tmp/kata/{n}_{i}.png").save(f"{v}/src9/{nm[i-1]}.jpg", quality=96, subsampling=0); done.append(nm[i-1])
    else:
        im = Image.open(f).convert("RGB")
        if im.width / im.height > 1.5: im.save(f"{v}/src9/{n}.jpg", quality=96); done.append(n)
        else: bad.append(n)
import numpy as np
for n, kh in json.load(open(f"{v}/khaas.json")).items() if os.path.exists(f"{v}/khaas.json") else []:
    for nm, (x0, y0, x1, y1) in kh.items():
        if nm.startswith("pink:"):
            nm = nm[5:]; p = f"{v}/src9/{nm}.jpg"; m = np.asarray(Image.open(p).convert("RGB")).copy()
            m[y0:y1, x0:x1] = np.median(m[5:40, -40:-5].reshape(-1, 3), 0); Image.fromarray(m).save(p, quality=96, subsampling=0); print("pink", nm); continue
        f = glob.glob(f"{v}/raw/{n}.*")[0]; m = np.asarray(Image.open(f).convert("RGB")).copy()
        pk = np.median(m[5:40, -40:-5].reshape(-1, 3), 0); wr = (m.min(2) > 205).mean(1) > .3
        r = np.where(wr)[0]; band = np.zeros(len(m), bool)
        for q in r: band[max(0, q - 5):q + 6] = True
        m[band[:, None] & (m.min(2) > 150)] = pk; m[wr] = pk; Image.fromarray(m[y0:y1, x0:x1]).save(f"{v}/src9/{nm}.jpg", quality=96, subsampling=0); print("khaas", nm)
W = Image.new("RGB", (4 * 480, -(-len(done) // 4) * 270 or 1)); d = ImageDraw.Draw(W)
for i, n in enumerate(done):
    im = Image.open(f"{v}/src9/{n}.jpg"); im.thumbnail((476, 250)); x, y = i % 4 * 480, i // 4 * 270
    W.paste(im, (x, y + 16)); d.text((x + 4, y + 2), n, fill="yellow")
W.save("kata.jpg", quality=85)
print("kate:", len(done)); print("LAKEER NAHI:", bad); print("abhi nahi aayi:", [k for k in N if not glob.glob(f"{v}/raw/{k}.*")])
