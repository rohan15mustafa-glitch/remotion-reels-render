"""Ek Zyada (rig_lib). Har cheez rig_lib se: kathputli (rigid hisse), harkatein, camera, roshni, fx, background.
python anim.py test out.jpg <sec>...  |  python anim.py <k> <n>  (cloud: hissa k of n)  |  python anim.py list"""
import bisect, json, os, re, subprocess, sys
sys.path.insert(0, "..")
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import horror_fx as X
from rig_lib import Puppet, motions as MO, camera as C, light as LT, fx as FX, bg as BG
from rig_lib.core.pose import add
from rig_lib.core.ease import ss, lerp, in_out, window, out_cubic, noise1

cv2.setNumThreads(1)
FONT = os.environ.get("CAPFONT", "C:/Windows/Fonts/segoeuib.ttf")
FPS, W, H, BAR = 24, 1920, 816, 132
D = json.load(open("data.json", encoding="utf-8")); N = int(D["dur"] * FPS)
LN = {q["id"]: q for q in D["lines"]}; LIP = D["lip"]; CUE = D["cue"]
a_ = lambda i, d=0: LN[i]["t0"] + d
e_ = lambda i, d=0: LN[i]["t1"] + d
def w_(i, frag, nth=0, d=0):
    ro = re.findall(r"[\w']+", LN[i]["ro"].lower()); h = [j for j, q in enumerate(ro) if q.startswith(frag)]; w = LN[i]["w"]
    return w[min(len(w) - 1, round(h[min(nth, len(h) - 1)] * (len(w) - 1) / max(1, len(ro) - 1)))] + d

# ---------------- assets
_BG, _CUT = {}, {}
def bgimg(n):
    if n not in _BG: _BG[n] = cv2.imread(f"src9/{n}.jpg").astype(np.float32)
    return _BG[n]
def cut(n):
    if n not in _CUT:
        if not os.path.exists(f"c_{n}.npy") and n.endswith("_sil"):          # kaala saya kisi bhi pose se (deewar par saya)
            c = np.load(f"c_{n[:-4]}.npy").astype(np.float32); a = c[..., 3:] / 255; c = np.concatenate([np.float32((9, 6, 5)) * a, c[..., 3:]], 2)
        else:
            c = np.load(f"c_{n}.npy").astype(np.float32)
        _CUT[n] = (c, np.float32([c.shape[1] / 2, c.shape[0]]))
    return _CUT[n]
PUP = {k: Puppet.load(f"../rig_lib/chars/{k}/rig.json") for k in ("ez_zoya", "ez_sunny", "ez_barkat")}
SPK = dict(Z="ez_zoya", S="ez_sunny", B="ez_barkat", G="gulnaz")
def lip(t):
    i = min(max(int(round(t * FPS)), 0), len(LIP) - 1); return LIP[i]
def speaker(t):
    for q in D["lines"]:
        if q["t0"] <= t <= q["t1"]: return SPK.get(q["s"])
    return None

def _line(t):
    for q in D["lines"]:
        if q["t0"] - .3 <= t <= q["t1"] + .6: return q["id"].split(".")[0]
    return None
MOOD = dict(ez_zoya={"1": "smile", "3": "smile"}, ez_sunny={"1": "smile", "3": "smile"}, ez_barkat={"1": "neutral"})
def pose(ch, t, items=(), look=None, nerv=.3, seed=0):
    """har kirdar: palak + nazar + (bolte waqt) munh; baqi sirf jo items mein likha. Jism khud se KABHI nahi hilta."""
    o = MO.blink.pose(t, seed, nerv)
    o = add(o, MO.gaze.pose(t, seed, nerv, look))
    if speaker(t) == ch:
        o = add(o, MO.talk.pose(t, lip(t), lip(t - 1 / FPS), .8, seed))
    for it in items:
        n, t0, t1, kw = (list(it) + [{}])[:4]; kw = dict(kw); fi, fo = kw.pop("fi", .2), kw.pop("fo", .25)
        w = window(t, t0, t1, fi, fo) if t1 is not None else float(ss(t0, t0 + fi, t))
        if w <= 0: continue
        m = getattr(MO, n); kk = {k: v for k, v in kw.items() if k in m.KW}
        if "t0" in m.KW: kk.update(t0=t0, t1=t1)
        o = add(o, m.pose(t, **kk), w)
    if PUP.get(ch) and PUP[ch].R.get("lock_arms"):
        o = {k: v for k, v in o.items() if not k.startswith(("sh_", "el_", "wr_"))}
    return o

# ---------------- kirdar draw (manzar ke px mein; camera M se screen)
def _scale(M): return float(np.hypot(M[0, 0], M[1, 0]))
def pup(f, M, ch, t, x, y, h, items=(), flip=False, look=None, nerv=.3, alpha=1., lift=0., seed=0, light=None, shadow=.55, extra=None, mood=None):
    X_, Y_ = C.to_screen(M, x, y - lift); s = _scale(M)
    P = pose(ch, t, items, look, nerv, seed)
    if extra: P = add(P, extra(t))
    P["mood"] = mood or MOOD.get(ch, {}).get(_line(t), "neutral")
    if light is None:
        y0, y1, x0, x1 = int(max(0, Y_ - h * s)), int(min(H, Y_)), int(max(0, X_ - h * s * .25)), int(min(W, X_ + h * s * .25))
        light = BG.match_light(f[y0:y1, x0:x1]) if y1 > y0 + 4 and x1 > x0 + 4 else (1, 1, 1)
    if lift > 0 and shadow:                    # hawa mein: saya farsh par, pairon se door
        Xf, Yf = C.to_screen(M, x, y); f = BG.contact_shadow(f, Xf, Yf, h * s * .3, shadow * .6, lift * s)
    return PUP[ch].draw(f, P, X_, Y_, h * s, flip=flip, light=light, shadow=0 if lift > 0 else shadow, alpha=alpha)

def cutout(f, M, n, x, y, h, flip=False, rot=0., alpha=1., lift=0., shadow=.5, light=None, clip=None, tint=None):
    """poori tasveer RIGID (shakal nahi badalti): sirf jagah, size, ghoomna, alpha"""
    if alpha <= 0.003: return f
    c, foot = cut(n); s = h / c.shape[0]
    A = np.float64([[s * (-1 if flip else 1), 0, 0], [0, s, 0], [0, 0, 1]]) @ np.float64([[1, 0, -foot[0]], [0, 1, -foot[1]], [0, 0, 1]])
    R = np.eye(3); R[:2] = cv2.getRotationMatrix2D((0, 0), rot, 1.)
    A = np.float64([[1, 0, x], [0, 1, y - lift], [0, 0, 1]]) @ R @ A
    M3 = np.vstack([M, [0, 0, 1]]); A = (M3 @ A)[:2]
    hh, ww = c.shape[:2]; cr = A @ np.float64([[0, ww, 0, ww], [0, 0, hh, hh], [1, 1, 1, 1]])
    x0, y0 = np.floor(cr.min(1)).astype(int) - 2; x1, y1 = np.ceil(cr.max(1)).astype(int) + 2
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    if x1 <= x0 or y1 <= y0: return f
    if shadow and lift < 200:
        Xs, Ys = C.to_screen(M, x, y); f = BG.contact_shadow(f, Xs, Ys, ww * s * _scale(M) * .55, shadow, lift * _scale(M))
    if light is None:
        light = BG.match_light(f[y0:y1, x0:x1])
    A2 = A.copy(); A2[:, 2] -= (x0, y0)
    o = cv2.warpAffine(c, A2.astype(np.float32), (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    a = o[..., 3:] / 255 * alpha
    col = o[..., :3] * np.float32(light) * (np.float32(tint) if tint else 1)
    if clip is not None:
        a = a * clip[y0:y1, x0:x1, None]
    f[y0:y1, x0:x1] = col * alpha * (a / np.maximum(o[..., 3:] / 255 * alpha, 1e-6) if clip is not None else 1) + f[y0:y1, x0:x1] * (1 - a)
    return f

def cyc(base, n, per, t, off=0.): return f"{base}_{int((t + off) / per) % n + 1}"

# ---------------- manzar ki cheezen
SN = np.random.default_rng(3).uniform(0, 1, (220, 4))
def snow(f, t, a=.8, wind=60):
    o = np.zeros((H, W), np.uint8)
    for x, y, z, p in SN:
        z = .4 + z; X_ = (x * W + 50 * np.sin(t * .9 + p * 6) - t * wind * z) % W; Y_ = (y * H + t * 120 * z) % H
        cv2.circle(o, (int(X_ * 8), int(Y_ * 8)), int(8 * (1 + 2 * z)), int(90 + 110 * z), -1, cv2.LINE_AA, 3)
    m = o.astype(np.float32)[..., None] / 255 * a; return f * (1 - m) + np.float32((250, 240, 230)) * m
def footprints(f, M, t, t0, pts, per=.45):
    """geele pairon ke nishan, ek ek kar ke (torch ki roshni mein)"""
    u = f
    for k, (x, y, s) in enumerate(pts):
        if t < t0 + k * per: break
        X_, Y_ = C.to_screen(M, x, y); r = s * _scale(M); a = min(1, (t - t0 - k * per) / .3) * .55
        m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(X_), int(Y_)), (int(r * .45), int(r)), 8 if k % 2 else -8, 0, 360, 1., -1, cv2.LINE_AA)
        for j in range(5): cv2.circle(m, (int(X_ - r * .35 + j * r * .18), int(Y_ - r * 1.25)), max(1, int(r * .12)), 1., -1, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None] * a; u = u * (1 - m) + np.float32((25, 22, 30)) * m
    return u
def sheet_breath(b, t, t0, amp=16.):
    """chadar ke neeche saans (sirf chadar ka hissa, background ki cheez)"""
    k = min(1, max(0, (t - t0) / 6)); v = amp * k * (.5 + .5 * np.sin((t - t0) * 2.1))
    if v < .3: return b
    y0, y1, x0, x1 = 440, 580, 300, 620; Y, Xg = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    g = np.exp(-(((Xg - 460) / 120) ** 2 + ((Y - 520) / 45) ** 2)); o = b.copy()
    o[y0:y1, x0:x1] = cv2.remap(b, Xg, (Y + v * g).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return o
def doors(f, p, gap_obj=None):
    """lift ke darwaze: dono taraf se band (p 0 khula, 1 band). Rigid panel + jaali"""
    w = int(W * .5 * p)
    for side in (0, 1):
        x0, x1 = (0, w) if side == 0 else (W - w, W)
        if x1 <= x0: continue
        f[:, x0:x1] = np.float32((38, 42, 46)) * (.9 + .1 * np.linspace(0, 1, x1 - x0, dtype=np.float32)[None, :, None])
        for xx in range(x0 + 20, x1, 46): cv2.line(f, (xx, 0), (xx, H), (70, 78, 86), 3)
        e = x1 if side == 0 else x0; cv2.line(f, (e, 0), (e, H), (14, 14, 16), 6)
    return f
def register_text(f, M, t, t0, t1):
    """register par likha (roman), reveal par 'Tara' ke gird laal gol"""
    u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
    try: F = ImageFont.truetype("C:/Windows/Fonts/segoepr.ttf" if os.name == "nt" else FONT, 44)
    except Exception: F = ImageFont.truetype(FONT, 44)
    for k, (s, x, y) in enumerate((("Bistar 13  -  Noori", 520, 300), ("22 saal pehle", 560, 360), ("Duty nurse:  Tara", 520, 440))):
        if t < t0 + k * 1.4: break
        X_, Y_ = C.to_screen(M, x, y); bb = d.textbbox((X_, Y_), s, font=F)
        d.rectangle((bb[0] - 10, bb[1] - 6, bb[2] + 10, bb[3] + 6), fill=(200, 184, 150)); d.text((X_, Y_), s, font=F, fill=(25, 15, 12))
    o = np.array(u)[..., ::-1].astype(np.float32)
    if t > t1:
        X_, Y_ = C.to_screen(M, 790, 462); r = int(40 * _scale(M)); p = min(1, (t - t1) / .5)
        cv2.ellipse(o, (int(X_), int(Y_)), (int(r * 3.4), r), -4, 0, 360 * p, (30, 30, 200), 4, cv2.LINE_AA)
    return o

# ---------------- shots
SH = []
def shot(t0, bg, cam, acts=(), fx=(), grade="night", dim=1., pre=None, sway=None):
    SH.append(dict(t=t0, bg=bg, cam=cam, acts=list(acts), fx=list(fx), grade=grade, dim=dim, pre=pre, sway=sway))
def draw_shot(S, t):
    p = np.clip((t - S["t"]) / max(.1, S["end"] - S["t"]), 0, 1)
    cam = S["cam"](t, p) if callable(S["cam"]) else S["cam"]
    b = bgimg(S["bg"])
    if S["pre"]: b = S["pre"](b, t)
    z = max(1., cam[0]); hx = .5 / z; hy = .5 / z * (b.shape[1] / b.shape[0]) / (W / H)          # camera tasveer ke bahar na jaye (kinare par ulti seam MANA)
    cam = (z, float(np.clip(cam[1], hx, 1 - hx)), float(np.clip(cam[2], min(hy, .5), max(1 - hy, .5))), cam[3])
    plate = BG.Plate(b, {"sway": S["sway"] or []})
    f, M = plate.render(cam, t, (W, H))
    f = f * S["dim"](t) if callable(S["dim"]) else f * S["dim"]
    for a in S["acts"]: f = a(f, M, t)
    for e in S["fx"]: f = e(f, t, M)
    return LT.grade(f, S["grade"]) if S["grade"] else f

exec(open("shots.py", encoding="utf-8").read())
SH.sort(key=lambda s: s["t"])
for j, s in enumerate(SH): s["end"] = SH[j + 1]["t"] if j + 1 < len(SH) else D["dur"]
def _alt(cam, k):
    """lamba shot todne ke liye doosra zaviya: wahi markaz, zoom thora tang ya khula (had 1.0 - 2.8)"""
    def c(t, p):
        q = cam(t, .75 + .25 * p) if callable(cam) else cam; z = q[0]          # aakhri framing ke qareeb (zoom dobara shuru se nahi: pump MANA)
        z2 = z * (1.22, 1.12, 1.32)[k % 3] if z < 2.2 else max(1.0, z * (.78, .86, .72)[k % 3])
        return (min(2.8, z2), q[1], q[2], q[3])
    return c
_X = []
for s in SH:                                   # koi shot 5s se lamba nahi: barabar tukde (<= ~3.2s), har tukda naya zaviya
    d = s["end"] - s["t"]
    if d > 5.0 and s["bg"] != "bg_bus_andhera" or d > 7.5:
        n = int(np.ceil(d / 3.2))
        for k in range(1, n):
            q = dict(s); q["t"] = s["t"] + d * k / n; q["cam"] = _alt(s["cam"], k - 1); _X.append(q)
SH += _X; SH.sort(key=lambda s: s["t"])
for j, s in enumerate(SH): s["end"] = SH[j + 1]["t"] if j + 1 < len(SH) else D["dur"]
TS = [s["t"] for s in SH]

def render(t):
    j = max(0, bisect.bisect_right(TS, t) - 1); return draw_shot(SH[j], t), j
def scene(i):
    t = i / FPS; f = None
    for t0, kd, *o in TR:
        u = X.DUR[kd]
        if t0 <= t < t0 + u:
            p = (t - t0) / u; A, _ = render(min(t, t0 + u * .49)) if p < .51 else (np.zeros((H, W, 3), np.float32), 0)
            B, _ = render(max(t, t0 + u * .51)) if p > .49 else (np.zeros((H, W, 3), np.float32), 0)
            f = X.lights_out(A, B, p, *o) if kd == "lights_out" else X.ink(A, B, p); break
    if f is None: f, _ = render(t)
    for k, q in CUE.items():
        big = k[0] == "s"
        if big and 0 < q - t < 1.6: f = X.dread(f, q - t)
        if 0 <= t - q < .9: f = X.scare(f, t - q, .9 if big else .45, int(q))
        if big and 0 <= t - q < .12: f = FX.flash(f, t - q, .45)
    for a, b in BLK:
        if a <= t < b: f = f * 0
    f = FX.dip_black(f, t, 0, .6) if t < .3 else f
    if t > D["dur"] - 1.5: f = f * max(0, (D["dur"] - t) / 1.5)
    return FX.finish(f, t, grade=None, vig=.6, gr=3.5, ch=1)

COL = dict(R=(245, 240, 228), Z=(150, 215, 250), S=(170, 190, 255), B=(190, 225, 200), G=(200, 200, 120))
CAPT = [c[0] for c in D["cap"]]; _cp = {}
def capimg(j):
    if j not in _cp:
        _cp.clear(); a, b, s, tx = D["cap"][j]; im = Image.new("RGB", (W, BAR))
        ImageDraw.Draw(im).text((W / 2, 58), tx, font=ImageFont.truetype(FONT, 52), fill=COL[s], anchor="mm"); _cp[j] = np.array(im)[..., ::-1]
    return _cp[j]
def full(i):
    o = np.zeros((1080, W, 3), np.uint8); o[BAR:BAR + H] = scene(i).clip(0, 255).astype(np.uint8); t = i / FPS
    j = bisect.bisect_right(CAPT, t) - 1
    if j >= 0 and t < D["cap"][j][1]: o[BAR + H:] = (capimg(j) * min(1, (t - CAPT[j]) / .1 + .2)).clip(0, 255).astype(np.uint8)
    return o

if __name__ == "__main__":
    if sys.argv[1] == "list":
        for s in SH: print(round(s["t"], 2), round(s["end"] - s["t"], 2), s["bg"])
    elif sys.argv[1] == "test":
        T = []
        for x in sys.argv[3:]:
            m = cv2.resize(full(int(float(x) * FPS)), (640, 360), interpolation=cv2.INTER_AREA)
            cv2.putText(m, x, (4, 16), 0, .5, (0, 255, 255), 1, cv2.LINE_AA); T.append(m)
        T += [T[0] * 0] * (-len(T) % 3)
        cv2.imwrite(sys.argv[2], np.vstack([np.hstack(T[a:a + 3]) for a in range(0, len(T), 3)]), [1, 90])
    else:
        k, n = int(sys.argv[1]), int(sys.argv[2]); a, b = N * k // n, N * (k + 1) // n
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-c:v", "libx264", "-threads", "1", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", f"seg{k}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(full(i).tobytes())
        p.stdin.close(); sys.exit(p.wait())
