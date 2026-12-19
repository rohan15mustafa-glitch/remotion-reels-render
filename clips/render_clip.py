"""Ek 9:16 clip banao (cloud par chalta hai).
Use: python clips/render_clip.py clips/v1212.json <n> <src.mp4> [aroll.mp4]
- Har tukra: video + aawaz EK HI waqt se kaate jate hain (lip-sync kabhi nahi tootta).
- mode "final": FINAL_EDIT se speaker ki taraf crop (side panel / stageC mein speaker follow).
- mode "aroll": saaf a-roll speaker + plan ki full/stageC tasveerein, aawaz FINAL_EDIT ki.
- Captions word-synced (navy box, amber active word), pehle 2.2s bada hook, halka zoom punch."""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
SW, SH = 1280, 720
CW = SH * 9 / 16  # 405 source px
FONT = str(ROOT / "fonts/impact.ttf")
NAVY, AMBER, WHITE = (14, 26, 43), (255, 176, 32), (255, 255, 255)
HOOK_T = 2.2
CAP_Y = 1490  # purane jale hue captions (source y~560-615) isi patti ke neeche chhup jate hain

spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
clip = next(c for c in spec["clips"] if c["n"] == int(sys.argv[2]))
SRC = sys.argv[3]
AROLL = sys.argv[4] if len(sys.argv) > 4 else None
VID, MODE = spec["vid"], spec["mode"]
LIMIT = int(os.environ.get("CLIP_TEST_FRAMES", "0"))  # local test ke liye
caps = json.loads((ROOT / "src" / spec.get("caps", f"{VID}Caps.json")).read_text(encoding="utf-8"))
plan = json.loads((ROOT / f"src/{VID}Plan.json").read_text(encoding="utf-8"))
EVENTS = plan["events"]
IMG = ROOT / f"public/{VID}img"
OUT = ROOT / "out"
OUT.mkdir(exist_ok=True)
out_file = OUT / f"{VID}_{clip['n']:02d}_{clip['slug']}.mp4"

_fonts = {}


def font(size):
    if size not in _fonts:
        _fonts[size] = ImageFont.truetype(FONT, size)
    return _fonts[size]


# ---------- captions (V1212.tsx buildChunks jaisa, taake purane captions ke saath time match ho) ----------
def build_chunks(words):
    out, cur = [], []
    for i, w in enumerate(words):
        prev = words[i - 1] if i else None
        chars = len(" ".join(c["text"] for c in cur)) + len(w["text"])
        if cur and (len(cur) >= 3 or chars > 19 or (prev and w["s"] - prev["e"] > 0.3) or (prev and prev["text"][-1:] in ".?!")):
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    res = []
    for i, c in enumerate(out):
        e = min(out[i + 1][0]["s"], c[-1]["e"] + 0.6) if i + 1 < len(out) else c[-1]["e"] + 0.4
        res.append((c[0]["s"], e, c))
    return res


CHUNKS = build_chunks(caps)
NO_CAP = [(e["at"], e["at"] + e["dur"]) for e in EVENTS if e["kind"] in ("quote", "chapter", "bigtext")] if MODE == "final" else []


def chunk_at(t):
    if any(a - 0.05 <= t < b for a, b in NO_CAP):
        return None
    for s, e, ws in CHUNKS:
        if s <= t < e:
            return s, e, ws
    return None


# ---------- crop centre (final mode: speaker follow) ----------
LAYOUT = []
for e in EVENTS:
    if e["kind"] == "side":
        LAYOUT.append((e["at"], e["at"] + e["dur"], 290 if e.get("side") != "L" else 1010))
    elif e["kind"] == "stageC":
        LAYOUT.append((e["at"], e["at"] + e["dur"], 960 if e.get("side") == "R" else 320))


def crop_cx(t):
    if MODE != "final":
        return SW / 2
    for a, b, cx in LAYOUT:
        if a - 0.05 <= t < b + 0.05:
            k = min(1.0, (t - a + 0.05) / 0.35, (b + 0.05 - t) / 0.35)
            k = max(0.0, k)
            k = k * k * (3 - 2 * k)
            return SW / 2 + (cx - SW / 2) * k
    return SW / 2


# ---------- b-roll (aroll mode) ----------
BROLL = []
if MODE == "aroll":
    BROLL = [(e["at"], e["at"] + e["dur"], e["img"]) for e in EVENTS
             if e["kind"] in ("full", "stageC") and e.get("img") and (IMG / f"{e['img']}.jpg").exists()]
    if spec.get("people"):
        # "<naam>_s" 16:9 stage ke liye bani thi, 9:16 mein kat-ti hai: asal khari photo lo
        BROLL = [(s, e, n[:-2] if n.endswith("_s") and (IMG / f"{n[:-2]}.jpg").exists() else n) for s, e, n in BROLL]
        # naam wale log (side/face card) aur Gehrai Meter ki manzilein bhi clip mein aayein
        for e in EVENTS:
            if e["kind"] in ("side", "face") and e.get("img"):
                n = e["img"][:-2] if e["img"].endswith("_p") else e["img"]  # 9:16 mein asal khari photo
                if (IMG / f"{n}.jpg").exists():
                    BROLL.append((e["at"], e["at"] + min(e["dur"], 3.2), n))
            elif e["kind"] == "depth":
                c = e["cellsAt"] + [e["at"] + e["dur"]]
                BROLL += [(c[i], c[i + 1], n) for i, n in enumerate(e["imgs"]) if c[i + 1] - c[i] > 0.4]
_img = {}


def broll(t):
    for s, e, name in BROLL:
        if s <= t < e:
            if name not in _img:
                im = Image.open(IMG / f"{name}.jpg").convert("RGB")
                c = max(W / im.width, H / im.height)  # cover (nisbat kabhi na bigre)
                bg = im.resize((int(im.width * c) + 1, int(im.height * c) + 1), Image.LANCZOS)
                l, tp = (bg.width - W) // 2, (bg.height - H) // 2
                bg = bg.crop((l, tp, l + W, tp + H))
                if im.width / im.height > 0.8:  # chauri tasveer: poori dikhe, peeche dhundla
                    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.45)
                    c = min(W * 1.35 / im.width, 1150 / im.height)
                    fg = im.resize((int(im.width * c * 1.08), int(im.height * c * 1.08)), Image.LANCZOS)
                else:
                    fg = None
                _img[name] = (bg, fg)
            bg, fg = _img[name]
            k = (t - s) / max(0.1, e - s)
            z = 1.0 - 0.07 * k  # slow zoom out
            if fg is None:
                cw, ch = W * z, H * z
                pic = bg.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
            else:
                f2 = fg.resize((int(fg.width * z), int(fg.height * z)), Image.BILINEAR)
                pic = bg.copy()
                pic.paste(f2, ((W - f2.width) // 2, 720 - f2.height // 2))
            fade = max(0.0, min(1.0, (t - s) / 0.25, (e - t) / 0.25))
            return pic, fade
    return None, 0.0


def fit(d, txt, size, maxw):
    while size > 30 and d.textlength(txt, font=font(size)) > maxw:
        size -= 4
    return font(size)


def overlay(img, t, rel, seg_rel):
    """img: RGB 1080x1920 PIL. t = source time, rel = clip time."""
    pic, fade = broll(t)
    if pic is not None:
        img = Image.blend(img, pic, fade) if fade < 1 else pic
    d = ImageDraw.Draw(img, "RGBA")
    c = chunk_at(t)
    if c:
        s, e, ws = c
        words = [w["text"].replace("-", " ").rstrip(".,").upper() for w in ws]
        line = " ".join(words)
        f = fit(d, line, 92, 960)
        tw = d.textlength(line, font=f)
        bw = max(tw + 70, 1010 if MODE == "final" else 0)
        x0 = (W - bw) / 2
        d.rounded_rectangle((x0, CAP_Y - 25, x0 + bw, CAP_Y + 195), 26, fill=NAVY + (255,))
        x = (W - tw) / 2
        y = CAP_Y + (170 - f.size) / 2 - 6
        for i, (wd, raw) in enumerate(zip(words, ws)):
            if t < raw["s"] - 0.04:
                break
            nxt = ws[i + 1]["s"] if i + 1 < len(ws) else e
            col = AMBER if raw["s"] <= t < nxt else WHITE
            d.text((x, y), wd, font=f, fill=col, stroke_width=3, stroke_fill=(0, 0, 0))
            x += d.textlength(wd + " ", font=f)
    if rel < HOOK_T:
        o = max(0.0, min(1.0, rel / 0.15, (HOOK_T - rel) / 0.25))
        d.rectangle((0, 960, W, 1420), fill=NAVY + (int(225 * o),))
        y = 1010
        for txt, col in ((clip["hook"][0], WHITE), (clip["hook"][1], AMBER)):
            f = fit(d, txt, 130, 1000)
            w = d.textlength(txt, font=f)
            d.text(((W - w) / 2, y), txt, font=f, fill=col + (int(255 * o),), stroke_width=6, stroke_fill=(0, 0, 0, int(255 * o)))
            y += f.size + 40
    return img


def frames_of(path, a, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-i", path, "-frames:v", str(n),
                          "-vf", f"fps={FPS},scale={SW}:{SH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    size = SW * SH * 3
    last = None
    for _ in range(n):
        buf = p.stdout.read(size)
        if len(buf) == size:
            last = np.frombuffer(buf, np.uint8).reshape(SH, SW, 3)
        yield last
    p.stdout.close()
    p.wait()


segs = [(a, round((b - a) * FPS)) for a, b in clip["segs"]]
if LIMIT:
    segs = [(a, min(n, LIMIT)) for a, n in segs]
vsrc = AROLL if MODE == "aroll" else SRC

cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
fc = []
for k, (a, n) in enumerate(segs):
    d = n / FPS
    cmd += ["-ss", f"{a:.3f}", "-t", f"{d:.4f}", "-vn", "-i", SRC]
    fc.append(f"[{k + 1}:a]aresample=48000,apad,atrim=0:{d:.4f},asetpts=PTS-STARTPTS,"
              f"afade=t=in:d=0.015,afade=t=out:st={max(0, d - 0.015):.4f}:d=0.015[a{k}]")
fc.append("".join(f"[a{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1,aresample=48000[a]")
cmd += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out_file)]
enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

rel = 0.0
for k, (a, n) in enumerate(segs):
    for i, fr in enumerate(frames_of(vsrc, a, n)):
        t = a + i / FPS
        seg_rel = i / FPS
        # zoom punch: clip shuru (1.08) aur har jor par (1.05) -> jump cut smooth
        z = 1.0
        if rel < 0.6:
            z = 1 + 0.08 * (1 - rel / 0.6)
        elif k > 0 and seg_rel < 0.3:
            z = 1 + 0.05 * (1 - seg_rel / 0.3)
        cw, ch = CW / z, SH / z
        cx = crop_cx(t)
        x0 = min(max(cx - cw / 2, 0), SW - cw)
        y0 = (SH - ch) / 2
        img = Image.fromarray(fr).crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BICUBIC)
        img = overlay(img, t, rel, seg_rel)
        enc.stdin.write(img.tobytes())
        rel += 1 / FPS
enc.stdin.close()
enc.wait()
if enc.returncode:
    sys.exit(f"FAIL {out_file.name}")
print("OK", out_file.name, round(rel, 1))
