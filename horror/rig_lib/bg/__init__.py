"""Background ki py (research: manzar ko poora kabhi na hilao; cheezen kaat kar alag layer, har ek apni ghari aur gehrai par;
3-5 planes: aage (gehra, dhundla), beech (kirdar, sab se tez contrast), peeche (halka, thanda); parallax: aage tez, peeche dheema).
Kirdar = kathputli jo manzar ka hissa lage: farsh line par pair, doori se size, rang/roshni manzar se, pairon ke neeche saya.

bg.json (har background ke saath, tasveer ke px):
{ "floor": [[x,y],...] farsh ki line (pair yahan), "horizon": y (vanishing line), "vp": [x,y],
  "planes": [{"name":"fg_bed","poly":[[x,y]..],"depth":.2}, ...]  # aage wali cheezen (depth 0 = camera ke paas, 1 = manzar)
  "lights": [{"x":..,"y":..,"r":..,"kind":"tube|candle|bulb","col":[b,g,r]}],
  "sway": [{"poly":[[x,y]..],"amp":3,"rate":.6}]    # sirf parda/darakht/kapra; KABHI kirdar nahi
  "rotors": [{"poly":..,"pivot":[x,y],"rate":40}]   # pankha (rigid ghoomna)
  "doors": [{"poly":..,"hinge":[x,y]}] }             # darwaza khulna (rigid, hinge ke gird)"""
import json, os
import numpy as np, cv2
from ..core.ease import ss, in_out, noise1

class Plate:
    def __init__(s, img, meta=None):
        s.img = img.astype(np.float32); s.m = meta or {}; s.H, s.W = img.shape[:2]; s._layers = None
    @classmethod
    def load(cls, path, meta=None):
        im = cv2.imread(path); j = os.path.splitext(path)[0] + ".bg.json"
        if meta is None and os.path.exists(j): meta = json.load(open(j, encoding="utf-8"))
        return cls(im, meta)

    # ---- farsh aur doori
    def floor_y(s, x):
        F = s.m.get("floor")
        if not F: return s.H * .92
        F = np.float32(F); return float(np.interp(x, F[:, 0], F[:, 1]))
    def scale_at(s, y, ref_y=None, ref_h=1.):
        """perspective: kirdar ki unchai (horizon se pair tak doori ke hisaab se). ref_y par ref_h"""
        hz = s.m.get("horizon", s.H * .45); ref_y = ref_y or s.floor_y(s.W / 2)
        return ref_h * max(.05, (y - hz)) / max(1, (ref_y - hz))

    # ---- layers (parallax)
    def layers(s):
        """planes ko kaat kar alag, peeche ki jagah inpaint. [(depth, rgba)] + base"""
        if s._layers is None:
            base = s.img.copy(); L = []; hole = np.zeros((s.H, s.W), np.uint8)
            for p in s.m.get("planes", []):
                m = np.zeros((s.H, s.W), np.uint8); cv2.fillPoly(m, [np.int32(p["poly"])], 255)
                a = cv2.GaussianBlur(m, (0, 0), 1.2).astype(np.float32) / 255
                L.append((p.get("depth", .3), np.dstack([s.img * a[..., None], a * 255]))); hole |= m
            if hole.any(): base = cv2.inpaint(s.img.clip(0, 255).astype(np.uint8), cv2.dilate(hole, np.ones((9, 9), np.uint8)), 15, cv2.INPAINT_TELEA).astype(np.float32)
            s._layers = (base, sorted(L, key=lambda q: -q[0]))
        return s._layers

    def render(s, cam, t=0., wh=(1920, 816), chars=None, fog=None):
        """cam = camera.Cam. Peeche se aage: base -> ambient -> kirdar (chars(f, M)) -> aage ki planes (zyada parallax)."""
        from .. import camera as C
        base, L = s.layers(); b = s.ambient(base, t)
        f, M = C.apply(b, cam, wh)
        if fog: f = fog(f, t)
        if chars: f = chars(f, M)
        for d, rgba in L:                      # aage wali cheez: camera ke saath zyada khiske
            z, cx, cy, r = cam; k = 1 + (1 - d) * .35
            fz = (1 + (z - 1) * k, .5 + (cx - .5) * k, .5 + (cy - .5) * k, r)
            o, _ = C.apply(rgba, fz, wh); a = o[..., 3:] / 255
            f = o[..., :3] + f * (1 - a)
        return f, M

    # ---- manzar ki zindagi (kirdar par kabhi nahi)
    def ambient(s, b, t):
        o = b
        for i, sw in enumerate(s.m.get("sway", [])):
            o = region_sway(o, sw["poly"], t, sw.get("amp", 3), sw.get("rate", .6), i)
        for r_ in s.m.get("rotors", []):
            o = region_rotate(o, b, r_["poly"], r_["pivot"], t * r_.get("rate", 40))
        for d in s.m.get("doors", []):
            if "open" in d: o = region_rotate(o, b, d["poly"], d["hinge"], d["open"](t) if callable(d["open"]) else d["open"], squash=True)
        for l in s.m.get("lights", []):
            from .. import light as LT
            v = LT.tube_flicker(t, i) if l.get("kind") == "tube" else LT.candle(t, i) if l.get("kind") == "candle" else 1.
            o = glow(o, l["x"], l["y"], l.get("r", 120), l.get("col", (60, 150, 255)), .5 * v)
            o = o * (.9 + .1 * v)
        return o

def glow(f, x, y, r, col, a):
    h, w = f.shape[:2]; x0, x1, y0, y1 = int(max(0, x - 3 * r)), int(min(w, x + 3 * r)), int(max(0, y - 3 * r)), int(min(h, y + 3 * r))
    if x1 <= x0 or y1 <= y0: return f
    Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32); f = f.copy()
    f[y0:y1, x0:x1] += np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * r * r))[..., None] * np.float32(col) * a
    return f

def region_sway(b, poly, t, amp=3., rate=.6, seed=0):
    """parda/darakht/kapra: sirf us hisse mein halki laher (kirdar par kabhi nahi)"""
    P = np.int32(poly); x0, y0 = P.min(0); x1, y1 = P.max(0); h, w = b.shape[:2]
    x0, y0, x1, y1 = max(0, x0 - 6), max(0, y0 - 6), min(w, x1 + 6), min(h, y1 + 6)
    m = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.fillPoly(m, [P - (x0, y0)], 1.); m = cv2.GaussianBlur(m, (0, 0), 5)
    Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32); hang = (Y - y0) / max(1, y1 - y0)
    dx = amp * hang * (np.sin(t * rate * 6.28 + X / 90 + seed) + .4 * noise1(t * .7, seed)) * m
    o = b.copy(); o[y0:y1, x0:x1] = cv2.remap(b, (X - dx).astype(np.float32), Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return o

def region_rotate(o, b, poly, pivot, ang, squash=False):
    """pankha/ghari/darwaza: hissa rigid ghoome. squash=True darwaze ke liye (khulte waqt chaurai kam = perspective)"""
    h, w = b.shape[:2]; m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32(poly)], 1.)
    if squash:
        k = max(.05, np.cos(np.radians(ang))); M = np.float32([[k, 0, pivot[0] * (1 - k)], [0, 1, 0]])
    else: M = cv2.getRotationMatrix2D(tuple(map(float, pivot)), ang, 1.)
    src = np.dstack([b, m * 255]); r = cv2.warpAffine(src, M, (w, h)); a = r[..., 3:] / 255
    hole = m[..., None] * (1 - a); dark = o * .25
    return o * (1 - m[..., None]) + dark * hole + r[..., :3] * a + o * m[..., None] * 0

def contact_shadow(f, x, y, width, a=.6, lift=0.):
    """pairon ke neeche gehra narm saya (kirdar zameen par lage). lift = hawa mein kitna (bhoot)"""
    h, w = f.shape[:2]; a /= 1 + lift / 40; r = width * .62
    y0, y1, x0, x1 = int(max(0, y - r * .35)), int(min(h, y + r * .35)), int(max(0, x - 2 * r)), int(min(w, x + 2 * r))
    if y1 <= y0 or x1 <= x0: return f
    Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    g = np.exp(-(((X - x) / r) ** 2 + ((Y - y) / (r * .13)) ** 2) * 1.6) * a
    f[y0:y1, x0:x1] *= (1 - g)[..., None]; return f

def match_light(bg_patch):
    """kirdar ke liye light multiplier manzar ke rang/roshni se (draw(light=...))"""
    m = bg_patch.reshape(-1, 3).mean(0) + 1; lum = float(m @ np.float32([.11, .59, .3]))
    fac = float(np.clip(lum / 105, .5, 1.08)); tint = m / m.mean()
    return tuple((.55 + .45 * fac) * (.8 + .2 * tint))

def depth_fade(f, a=.0, col=(60, 50, 45)):
    """door wale kirdar par hawa ki tah (atmospheric): a 0..1"""
    return f * (1 - a) + np.float32(col) * a

def auto_floor(img):
    """background ki tasveer se farsh ki line ka andaza (neeche se pehla tez kinara). Test ke baad bg.json mein save karo"""
    g = cv2.GaussianBlur(cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 3)
    e = np.abs(cv2.Sobel(g, cv2.CV_32F, 0, 1)); h, w = g.shape; pts = []
    for x in range(0, w, max(1, w // 24)):
        col = e[int(h * .5):, x]; y = int(h * .5) + int(np.argmax(col)); pts.append([x, y])
    return pts


# ---------------- RAASTA (path): kirdar sirf raaste ke rukh mein chale/bhaage (user ki pakdi ghalti, 2026-12-28)
# Corridor/surang/camera ki taraf sadak = "depth" raasta: raasta screen ke beech (vanishing point) se camera ki taraf aata hai.
#   Yahan SIDE wali chaal/daur (baayen-daayen) MANA: kirdar deewar mein ghusta lagta hai.
#   Sahi: (a) front kathputli camera ki taraf (walk_front / run_front), (b) peeth wala cycle door jaata (run_back_1..4 images),
#         (c) POV: camera khud raaste par aage (handheld push), (d) bhoot = ghost_glide raaste par.
# Khula maidan/gate ke saamne sadak/kamre ka farsh = "lateral": side cycle theek (screen par baayen-daayen).
# bg.json: "path": {"type": "depth", "vp": [x, y], "near": [x, y]}  ya  {"type": "lateral", "y": farsh_y}

def depth_point(vp, near, s, spread=0.):
    """raaste par jagah: s 0 = bilkul door (vp), 1 = camera ke paas (near). (x, y, scale 0..1). spread = beech se side (-1..1)"""
    x = vp[0] + (near[0] - vp[0]) * s; y = vp[1] + (near[1] - vp[1]) * s
    k = max(.02, (y - vp[1]) / max(1, near[1] - vp[1]))
    return x + spread * 260 * k, y, k

def travel_check(path_type, dx_screen, dscale, cycle="side"):
    """chalne ka rukh raaste se milta hai? Na mile to wajah wapas (render se pehle shots mein lazmi check).
    dx_screen = shot mein kirdar ki x harkat (px), dscale = size ka farq (+ = paas aaya), cycle = side|front|back|glide|none"""
    if path_type == "depth":
        if cycle == "side" and abs(dx_screen) > 40:
            return "GHALTI: gehrai wale raaste par side cycle baayen-daayen = deewar ki taraf. front/back/POV/glide use karo"
        if cycle == "side" and abs(dscale) > .15:
            return "GHALTI: side cycle gehrai mein chhota/bara ho raha hai (rukh ghalat). front/back cycle chahiye"
    if path_type == "lateral" and cycle in ("front", "back") and abs(dx_screen) > 120:
        return "GHALTI: front/peeth wala kirdar side mein sarak raha hai. lateral raaste par side cycle use karo"
    return None
