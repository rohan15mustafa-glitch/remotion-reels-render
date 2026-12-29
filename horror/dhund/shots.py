# Dhund: shot list (anim.py exec karta hai). Manzar px 1344x756. Har shot mein koi banda ya cheez hilti (palak/nazar/baat/battiyan/dhund).
P_ = lambda *a, **k: (lambda f, M, t: pup(f, M, *a[:1], t, *a[1:], **k))
K_ = lambda n, *a, **k: (lambda f, M, t: cutout(f, M, n if not callable(n) else n(t), *a, **k))
def push(z0, z1, c=(.5, .45)): return lambda t, p: C.push_in(p, 0, 1, z0, z1, c)
def pull(z0, z1, c=(.5, .45)): return lambda t, p: C.pull_back(p, 0, 1, z0, z1, c)
def drift(z, c0, c1): return lambda t, p: C.drift(p, 0, 1, z, c0, c1)
def hh(cam, amt=1.): return lambda t, p: C.handheld(cam(t, p), t, amt)
def shk(cam, hits, amp=1.): return lambda t, p: C.shake(cam(t, p), t, hits, amp)
def again(t, cam, after=None):
    q = dict(SH[-1] if after is None else after); q['t'] = t; q['cam'] = cam; SH.append(q)
_FT = {}
def fog(f, t, a=.25, y0=.55, sp=20, col=(120, 110, 100), seed=1):
    """dhund ki tah, BINA seam: noise ko aadhe khiske noise se mila kar tileable banaya (fx.fog_layer roll par seedhi lakeer deta tha)"""
    h, w = f.shape[:2]; key = (h, w, seed)
    if key not in _FT:
        r = np.random.default_rng(seed); n = np.zeros((h, w), np.float32); amp = 1.
        for k in (4, 8, 16, 32):
            n += amp * cv2.resize(r.random((k, 2 * k)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); amp *= .5
        wt = np.sin(np.pi * np.arange(w, dtype=np.float32) / w)[None, :] ** 2
        n = n * wt + np.roll(n, w // 2, 1) * (1 - wt)
        _FT[key] = (n - n.min()) / (n.max() - n.min())
    n = np.roll(_FT[key], int(t * sp) % w, 1)
    Y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    m = np.clip(n * 1.4 - .35, 0, 1) * ss(y0 - .15, y0 + .25, Y) * a
    return f * (1 - m[..., None]) + np.float32(col) * m[..., None]
FXfog = lambda f, t, M: fog(f, t, .32, .45, 16, (150, 150, 145))
FXfog2 = lambda f, t, M: fog(f, t, .5, .2, 24, (170, 170, 165), 3)
FXmotes = lambda f, t, M: FX.motes(f, t, 30, 3, .3)
def FXspeed(t0, dur=1.2): return lambda f, t, M: FX.speed_lines(f, t, .8 * (1 - ss(t0 + dur * .5, t0 + dur, t)), int(t0)) if t0 <= t < t0 + dur else f
def FXblood(t0, x, y, n=4): return lambda f, t, M: FX.blood_drip(f, t, t0, *C.to_screen(M, x, y), n)
def FXflash(t0, a=.6): return lambda f, t, M: FX.flash(f, t - t0, a) if 0 <= t - t0 < .2 else f

def glow(f, M, x, y, r, col, a):
    X_, Y_ = C.to_screen(M, x, y); s = float(np.hypot(M[0, 0], M[1, 0]))
    return BG.glow(f, X_, Y_, r * s, col, a)
def lights(f, M, x, y, gap, r, col, a):
    """do battiyan (gaari ki): chhota tez beech + bara halka gird"""
    if a <= .01: return f
    for dx in (-gap / 2, gap / 2):
        f = glow(f, M, x + dx, y, r * 3.2, col, .35 * a); f = glow(f, M, x + dx, y, r, (255, 255, 255) if col[0] > 200 else col, 1.1 * a)
    return f
RED, WHITE, YEL = (40, 40, 255), (255, 250, 245), (90, 200, 255)
def red(x=600, y=345, gap=78, r=9, a=1.): return lambda f, M, t: lights(f, M, x(t) if callable(x) else x, y, gap, r, RED, (a(t) if callable(a) else a) * (.85 + .15 * noise1(t * 3, 2)))

def clipbox(M, x0, y0, x1, y1, blur=4):
    m = np.zeros((H, W), np.float32); a = C.to_screen(M, x0, y0); b = C.to_screen(M, x1, y1)
    cv2.rectangle(m, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 1., -1); return cv2.GaussianBlur(m, (0, 0), blur)

# ---- baat ke shot (bus ke andar: camera windscreen ke paas, peeche seaten)
FY = 760 - 620 * .87
def CU(t0, ch, x=672, z=2.0, items=(), look=None, mood="neutral", nerv=.3, dim=.78, bg="bus_andar", fx=(), grade="night", seed=0, extra=None, z1=None, cam=None):
    c = (x / 1344, (FY + 70) / 756)
    shot(t0, bg, cam or push(z, z1 or z * 1.05, c), [P_(ch, x, 760, 620, items=items, look=look, mood=mood, nerv=nerv, seed=seed, extra=extra)], list(fx) + [FXmotes], grade, dim)
PEETH = dict(dh_bilal="bilal_peeth2", dh_rehmat="rehmat_peeth2", dh_gulnaz="gulnaz_peeth2")
def OTS(t0, ch, lst, side="l", items=(), mood="neutral", nerv=.3, dim=.78, bg="bus_andar", fx=(), seed=0, z=1.9):
    """bolne wala waist-up, sunne wale ki peeth frame ke kinare. side = bolne wala kis taraf"""
    if side == "l": x, lx, lk, fl = 560, 960, (.85, 0), True
    else: x, lx, lk, fl = 790, 390, (-.85, 0), False
    shot(t0, bg, push(z, z * 1.04, ((x + (90 if side == "l" else -90)) / 1344, (FY + 80) / 756)), [
        P_(ch, x, 760, 620, items=items, look=lk, mood=mood, nerv=nerv, seed=seed),
        K_(PEETH[lst], lx, 800, 640, flip=fl, shadow=0)], list(fx) + [FXmotes], "night", dim)
def IMG(t0, bg, cam=None, acts=(), fx=(), grade="night", dim=.9, pre=None):
    shot(t0, bg, cam or push(1.0, 1.08), list(acts), list(fx), grade, dim, pre=pre)
def POV(t0, bg="windscreen", acts=(), z0=1.05, z1=1.12, amt=1., fx=(FXfog,), dim=.85, c=(.47, .47)):
    shot(t0, bg, hh(push(z0, z1, c), amt), list(acts), list(fx), "night", dim)
MIRX = (612, 168, 800, 575)
def MIR(t0, acts=(), z0=1.6, z1=1.8, c=(.52, .48), dim=.85, fx=()):
    shot(t0, "mirror", hh(push(z0, z1, c), .6), list(acts), list(fx), "night", dim)
def mir_lights(a, s=lambda t: 1., blink=None, y=360):
    """sheeshe ke andar do safed battiyan (paas aati = s bara); blink = palak ka waqt"""
    def fn(f, M, t):
        k = s(t); al = a(t) if callable(a) else a
        if blink is not None and 0 <= t - blink < .22: al *= .05
        g = lights(np.zeros_like(f), M, 706, y, 34 * k, 6 * k, WHITE, al)
        return f + g * clipbox(M, *MIRX)[..., None]
    return fn
def in_mirror(name, x, y, h, a=1., flip=False):
    def fn(f, M, t):
        al = a(t) if callable(a) else a
        if al <= .01: return f
        return cutout(f, M, name(t) if callable(name) else name, x, y, h, flip=flip, shadow=0, alpha=al, clip=clipbox(M, *MIRX), light=(.8, .85, .9))
    return fn
def title(f, M, t):
    u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
    F = ImageFont.truetype(FONT, 170); a = min(1, (t - a_("1.4")) / .6)
    d.text((W / 2, H / 2), "DHUND", font=F, fill=(int(225 * a), int(225 * a), int(235 * a)), anchor="mm")
    return np.array(u)[..., ::-1].astype(np.float32)
def buffalo(f, M, t, t0, t1):
    """bhains ka kaala saya dhund mein sadak paar (jhoota jhatka)"""
    p = np.clip((t - t0) / (t1 - t0), 0, 1); x = lerp(330, 900, p); y = 470
    X_, Y_ = C.to_screen(M, x, y); s = float(np.hypot(M[0, 0], M[1, 0])) * 1.3; o = np.zeros((H, W), np.float32)
    cv2.ellipse(o, (int(X_), int(Y_)), (int(70 * s), int(34 * s)), 0, 0, 360, 1., -1, cv2.LINE_AA)
    cv2.ellipse(o, (int(X_ + 78 * s), int(Y_ - 6 * s)), (int(24 * s), int(18 * s)), 20, 0, 360, 1., -1, cv2.LINE_AA)
    cv2.line(o, (int(X_ + 70 * s), int(Y_ - 20 * s)), (int(X_ + 96 * s), int(Y_ - 34 * s)), 1., max(2, int(5 * s)))
    for k, dx in enumerate((-50, -30, 35, 55)):
        ph = np.sin(t * 7 + k * 1.6) * 8 * s; cv2.line(o, (int(X_ + dx * s), int(Y_ + 20 * s)), (int(X_ + dx * s + ph), int(Y_ + 62 * s)), 1., max(2, int(9 * s)))
    o = cv2.GaussianBlur(o, (0, 0), 3)[..., None] * .82 * ss(t0, t0 + .4, t)
    return f * (1 - o) + np.float32((25, 22, 22)) * o
def roof_press(f, M, t, t0, n=8, per=.45):
    """chhat par dabaav ke nishan aage barhte (rengna)"""
    o = np.zeros((H, W), np.float32)
    for k in range(n):
        q = t - t0 - k * per
        if q < 0: break
        X_, Y_ = C.to_screen(M, 600 + 70 * (k % 2) - 20 * k, 260 - 14 * k); s = float(np.hypot(M[0, 0], M[1, 0]))
        cv2.ellipse(o, (int(X_), int(Y_)), (int(26 * s), int(14 * s)), 0, 0, 360, min(1, q / .2) * max(0, 1 - q / 2.5), -1, cv2.LINE_AA)
    o = cv2.GaussianBlur(o, (0, 0), 6)[..., None] * .6
    return f * (1 - o)
def flood(a0, a1, k=1.):
    """peeche se safed roshni bus mein bharti"""
    return lambda f, t, M: f + np.float32((210, 215, 225)) * (k * ss(a0, a1, t) * (.85 + .15 * noise1(t * 5, 4))) * np.linspace(.2, 1, W, dtype=np.float32)[None, :, None] ** 2
def sink(name, x, y0, y1, h, t0, t1, water=420):
    """paani mein doobna: neeche khiskna + sateh se upar ka hissa hi dikhe"""
    def fn(f, M, t):
        y = lerp(y0, y1, np.clip((t - t0) / (t1 - t0), 0, 1))
        m = np.zeros((H, W), np.float32); Y_ = C.to_screen(M, 0, water)[1]; m[:max(0, int(Y_))] = 1.; m = cv2.GaussianBlur(m, (0, 0), 3)
        return cutout(f, M, name, x + 6 * np.sin(t * 2.3), y, h, shadow=0, clip=m, light=(.75, .8, .85))
    return fn

TR, BLK = [], []
# ================= 1. JHALAK
POV(0, "windscreen_laal", [red(671, 354, 110, 7)], 1.0, 1.1, 1.2, c=(.5, .5))
CU(w_("1.1", "peeche"), "dh_bilal", items=[("tremble", w_("1.1", "peeche"), None, {"amp": .3})], look=(0, -.05), mood="fear", nerv=.8, seed=1, dim=.7, z=2.1)
CU(a_("1.2"), "dh_bilal", look=(1, -.1), mood="fear", nerv=.9, seed=1, dim=.7, z=2.3)
MIR(w_("1.2", "sheeshe"), [mir_lights(lambda t: ss(w_("1.2", "sheeshe"), e_("1.2", .6), t), lambda t: .6 + .4 * ss(w_("1.2", "sheeshe"), CUE["s0"], t))], 1.4, 1.7)
again(a_("1.3"), hh(push(1.8, 2.3, (.525, .48)), .5))
SH[-1]["acts"] = [mir_lights(1., lambda t: 1 + .5 * ss(a_("1.3"), CUE["s0"], t), CUE["s0"]),
                  in_mirror("shamsher_close1", 706, 560, 420, lambda t: (1. if 0 <= t - CUE["s0"] < .3 else 0.))]
shot(CUE["s0"] + .3, "mirror", shk(push(2.4, 2.6, (.525, .47)), [CUE["s0"] + .3], 1.2), [
    lambda f, M, t: cutout(f, M, "shamsher_f_cheekh", 706, 760, 520 * (1 + .5 * out_cubic((t - CUE["s0"] - .3) / .25)), shadow=0, light=(.85, .9, 1))],
    [FXspeed(CUE["s0"] + .3)], "night", .8)
BLK += [(CUE["s0"] + 1.1, a_("1.4", -.05))]
shot(a_("1.4"), "paani", push(1.1, 1.2, (.5, .4)), [red(lambda t: 450 + 20 * t % 1, 300, 60, 6, lambda t: .7 * ss(a_("1.4"), a_("1.4", 1.2), t)), title], [FXfog2], "night", .35)

# ================= 2. ADDA, BUS, SAWARIYAN
TR += [(a_("2.1", -.5), "ink")]
IMG(a_("2.1"), "adda", lambda t, p: C.pan_reveal(p, 0, 1, 1.15, (.4, .5), (.6, .5)), [lambda f, M, t: lights(f, M, 1165, 515, 120, 10, YEL, .5)], [FXfog], "night", .9)
IMG(w_("2.1", "raasta"), "nahar_sadak", drift(1.12, (.4, .5), (.56, .5)), [lambda f, M, t: lights(f, M, 578, 345, 18, 4, YEL, .6)], [FXfog], "night", .85)
IMG(a_("2.2"), "nahar_sadak", push(1.0, 1.08, (.5, .55)), [], [FXfog, FXfog2], "night", .8)
again(w_("2.2", "haath"), push(1.2, 1.3, (.5, .62)))
IMG(a_("2.3"), "sc_cabin", push(1.0, 1.08, (.6, .5)), [], [FXmotes], "night", .9)
CU(w_("2.3", "saath"), "dh_rehmat", look=(.6, 0), mood="neutral", seed=2, z=1.9)
IMG(a_("2.4"), "darwaza", push(1.05, 1.1, (.65, .55)), [
    lambda f, M, t: cutout(f, M, cyc("gulnaz_walk", 4, .15, t), lerp(1150, 930, np.clip((t - a_("2.4")) / 2.6, 0, 1)), 560, 330, flip=True)], [FXfog], "night", .85)
IMG(w_("2.4", "haath"), "sc_gulnaz_seat", push(1.0, 1.1, (.4, .55)), [], [FXmotes], "night", .9)
IMG(w_("2.4", "gin"), "cu_tokri", push(1.05, 1.2, (.55, .55)), [], [], "night", .9)
OTS(a_("2.5"), "dh_gulnaz", "dh_bilal", "l", [("head_tilt", a_("2.5"), None, {"ang": 3})], "sad", seed=3)
OTS(a_("2.6"), "dh_bilal", "dh_gulnaz", "r", [], "neutral", seed=1)
CU(a_("2.7"), "dh_gulnaz", x=560, z=2.3, look=(.9, -.1), mood="sad", seed=3, dim=.72)
IMG(a_("2.8"), "cu_guchha", push(1.0, 1.15, (.52, .5)), [], [], "night", .9)
again(w_("2.8", "jeep"), push(1.4, 1.55, (.5, .62)))
OTS(a_("2.9"), "dh_bilal", "dh_rehmat", "r", [("head_tilt", a_("2.9"), None, {"ang": -3})], "neutral", seed=1)
CU(a_("2.10"), "dh_rehmat", look=(-.8, .25), mood="sad", seed=2, z=2.1)

# ================= 3. DHUND, LAAL BATTI, TRUCK
TR += [(a_("3.1", -.5), "ink")]
IMG(a_("3.1"), "nahar_sadak", drift(1.15, (.35, .52), (.6, .52)), [
    lambda f, M, t: LT.pool(f, *C.to_screen(M, lerp(150, 900, np.clip((t - a_("3.1")) / 4, 0, 1)), 410), 260, (90, 200, 255), .6, .85)], [FXfog, FXfog2], "night", .8)
POV(a_("3.2"), "windscreen", [red(600, 345, 78, 8, lambda t: ss(w_("3.2", "jali", 0, -.2), w_("3.2", "jali", 0, 1.2), t))], 1.0, 1.1)
again(w_("3.2", "dheere"), hh(push(1.3, 1.4, (.45, .46)), .8))
CU(a_("3.3"), "dh_rehmat", items=[("look_at", a_("3.3"), None, {"x": .3})], look=(.2, -.1), mood="fear", nerv=.7, seed=2, z=2.0)
IMG(a_("3.4"), "nahar_sadak", drift(1.1, (.42, .5), (.55, .5)), [
    red(lambda t: lerp(820, 880, np.clip((t - a_("3.4")) / 9, 0, 1)), 392, 30, 4),
    lambda f, M, t: lights(f, M, lerp(120, 1300, np.clip((t - w_("3.4", "kaat")) / 3.2, 0, 1)), 395, 36, 6, YEL, ss(w_("3.4", "horn", 0, -.5), w_("3.4", "horn"), t) * (1 - ss(w_("3.4", "kaat", 0, 2.6), w_("3.4", "kaat", 0, 3.2), t)))],
    [FXfog, FXfog2], "night", .8)
again(w_("3.4", "doosri"), drift(1.25, (.5, .55), (.6, .55)))
IMG(a_("3.5"), "paani", shk(push(1.1, 1.2, (.45, .5)), [CUE["s1"]], 1.), [
    lambda f, M, t: lights(f, M, 560, lerp(330, 470, np.clip((t - CUE["s1"]) / 5, 0, 1)), 70, 9, YEL, ss(CUE["s1"] - .1, CUE["s1"] + .2, t) * (1 - ss(CUE["s1"] + 4, CUE["s1"] + 7, t)) * .9),
    lambda f, M, t: glow(f, M, 560, 320, 160, (230, 230, 230), 1.4 * max(0, 1 - abs(t - CUE["s1"] - .2) / .5))],
    [FXfog, FXspeed(CUE["s1"], 1.)], "night", .75)
CU(a_("3.6"), "dh_bilal", items=[("tremble", a_("3.6"), None, {"amp": .5})], look=(.1, 0), mood="fear", nerv=1., seed=1, z=2.2)
CU(a_("3.7"), "dh_rehmat", items=[("shake_head", a_("3.7"), w_("3.7", "rokna", 0, .6), {"n": 2})], look=(-.4, 0), mood="fear", nerv=.8, seed=2, z=2.1)
POV(a_("3.8"), "windscreen", [red(600, 345, 78, 8)], 1.1, 1.18, .7)
OTS(a_("3.9"), "dh_rehmat", "dh_bilal", "l", [("nod", a_("3.9"), None, {"n": 1})], "neutral", seed=2)
CU(a_("3.10"), "dh_rehmat", look=(.4, 0), mood="fear", seed=2, z=2.0)
POV(w_("3.10", "koi"), "windscreen", [red(600, 345, 78, 8)], 1.25, 1.35, .7)
CU(w_("3.10", "laal", 1), "dh_rehmat", look=(.2, .05), mood="fear", nerv=.5, seed=2, z=2.4)
OTS(a_("3.11"), "dh_bilal", "dh_rehmat", "r", [("head_tilt", a_("3.11"), None, {"ang": 4})], "neutral", seed=1)
CU(a_("3.12"), "dh_rehmat", look=(-.3, .4), mood="sad", seed=2, z=2.1)
IMG(w_("3.12", "nahar"), "b96_pul", push(1.05, 1.15), [], [], "sepia", .85)
CU(w_("3.12", "aaj"), "dh_rehmat", look=(-.2, .3), mood="sad", seed=2, z=2.5)
OTS(a_("3.13"), "dh_rehmat", "dh_bilal", "l", [], "neutral", seed=2)
again(w_("3.13", "teen"), push(2.3, 2.4, ((560 + 20) / 1344, (FY + 40) / 756)))
CU(a_("3.14"), "dh_bilal", look=(-.7, 0), mood="fear", nerv=.6, seed=1, z=2.0)
CU(a_("3.15"), "dh_rehmat", look=(.1, -.05), mood="neutral", nerv=.1, seed=2, z=2.2, z1=2.6)

# ================= 4. GULNAZ KA BHAI, GEELA HAATH
TR += [(a_("4.1", -.4), "ink")]
CU(a_("4.1"), "dh_gulnaz", x=560, z=2.2, look=(.8, -.1), mood="sad", seed=3, dim=.72)
CU(a_("4.2"), "dh_bilal", look=(.9, -.15), mood="fear", seed=1, z=2.1)
OTS(a_("4.3"), "dh_gulnaz", "dh_bilal", "l", [("cry", w_("4.3", "fauj"), None)], "sad", seed=3)
IMG(w_("4.3", "driver"), "laalpari_side", push(1.05, 1.12, (.4, .5)), [], [FXfog], "sepia", .8)
CU(w_("4.3", "bus"), "dh_gulnaz", x=560, z=2.5, items=[("cry", w_("4.3", "bus"), None)], look=(.3, .3), mood="sad", seed=3, dim=.72)
IMG(a_("4.4"), "cu_jeb", push(1.05, 1.18, (.5, .55)), [], [], "night", .85)
CU(a_("4.5"), "dh_rehmat", look=(-.9, .1), mood="neutral", seed=2, z=2.0)
IMG(a_("4.6"), "sc_gulnaz_seat", push(1.05, 1.15, (.65, .45)), [], [FXmotes], "night", .85)
IMG(w_("4.6", "lambi"), "cu_geela_haath", push(1.0, 1.15, (.5, .45)), [], [], "night", .8,
    pre=lambda b, t: b)
again(w_("4.6", "gulnaz", 1), push(1.2, 1.3, (.5, .45)))

# ================= 5. LAAL PARI, PEECHE SAFED BATTIYAN
TR += [(a_("5.1", -.5), "ink")]
IMG(a_("5.1"), "laalpari_peeche", push(1.0, 1.25, (.5, .5)), [lambda f, M, t: lights(f, M, 759, 465, 268, 9, RED, .7 + .2 * noise1(t * 2, 5))], [FXfog], "night", .82)
IMG(a_("5.2"), "laalpari_peeche", push(2.1, 2.35, (.565, .35)), [
    lambda f, M, t: cutout(f, M, "sawari_chehre", 760 + 3 * MO.ghost_twitch.pose(t, a_("5.2"), None, 2, .25).get("torso", 0), 338, 165, shadow=0, alpha=.55,
                           clip=clipbox(M, 632, 198, 888, 320, 3), light=(.4, .5, .55)),
    lambda f, M, t: lights(f, M, 759, 465, 268, 9, RED, .8)], [FXfog], "night", .8)
def maqbool(name, sw=8., x=600, y=255, h=120, alpha=1.):
    return lambda f, M, t: cutout(f, M, name(t) if callable(name) else name, x, y, h, rot=sw * np.sin(t * 2.2), shadow=0, light=(.75, .8, .85), alpha=alpha)
IMG(a_("5.3"), "laalpari_khirki", push(1.4, 1.55, (.36, .32)), [maqbool("maqbool_haath", 9.)], [FXfog], "night", .8)
CU(a_("5.4"), "dh_bilal", items=[("tremble", a_("5.4"), None, {"amp": .4})], look=(.1, -.05), mood="fear", nerv=.9, seed=1, z=2.3)
CU(a_("5.5"), "dh_rehmat", mood="fear", nerv=0, seed=2, z=2.1, extra=lambda t: {"eyes": .05})
IMG(a_("5.6"), "sc_cabin", shk(push(1.05, 1.1, (.6, .5)), [w_("5.6", "horn")], .5), [], [FXmotes], "night", .85)
CU(w_("5.6", "bhaari"), "dh_bilal", items=[("look_back", w_("5.6", "bhaari"), None, {"side": "r"})], mood="fear", nerv=.9, seed=1, z=2.0)
MIR(a_("5.7"), [mir_lights(lambda t: ss(w_("5.7", "safed", 0, -.3), w_("5.7", "safed", 0, .5), t), lambda t: .6 + .7 * ss(w_("5.7", "safed"), CUE["s2"], t))], 1.5, 1.9)
MIR(a_("5.8"), [mir_lights(1., lambda t: 1.3 + .3 * ss(a_("5.8"), CUE["s2"], t), CUE["s2"])], 2.0, 2.2, fx=[FXspeed(CUE["s2"], 1.)])
SH[-1]["cam"] = shk(hh(push(2.0, 2.2, (.52, .48)), .6), [CUE["s2"]], 1.)
MIR(a_("5.9"), [mir_lights(1., lambda t: 1.6), in_mirror("shamsher_close1", 706, 560, 420, lambda t: 1. if a_("5.9", .3) <= t < a_("5.9", .75) else 0.)], 2.0, 2.4,
    fx=[FXflash(a_("5.9", .3), .5)])
again(w_("5.9", "aankhon"), hh(push(2.6, 3.0, (.525, .475)), .5))
CU(a_("5.10"), "dh_gulnaz", x=560, z=2.0, items=[("scream", a_("5.10"), e_("5.10")), ("recoil", a_("5.10"), None, {"dist": 14})], mood="fear", nerv=1., seed=3)
CU(a_("5.11"), "dh_bilal", items=[("tremble", a_("5.11"), None, {"amp": .5})], look=(-.6, 0), mood="fear", nerv=1., seed=1, z=2.1)
CU(a_("5.12"), "dh_rehmat", items=[("tremble", a_("5.12"), None, {"amp": .3})], look=(.1, 0), mood="fear", nerv=.4, seed=2, z=2.2,
   fx=[lambda f, t, M: LT.under_light(f, *C.to_screen(M, 668, 330), 300, .55)])
OTS(a_("5.13"), "dh_bilal", "dh_rehmat", "r", [], "fear", .9, seed=1)
CU(a_("5.14"), "dh_rehmat", look=(.95, -.1), mood="fear", nerv=.3, seed=2, z=2.3, z1=2.6)

# ================= 6. BHAINS, FAZAL, RADIO, JEEP, GHARI, TOOTA KINARA
TR += [(a_("6.1", -.4), "ink")]
IMG(a_("6.1"), "sc_cabin", push(1.0, 1.05, (.5, .5)), [], [FXmotes], "night", .9)
POV(a_("6.2"), "windscreen", [lambda f, M, t: buffalo(f, M, t, w_("6.2", "saya", 0, -.4), e_("6.2", 1.))], 1.05, 1.1)
SH[-1]["cam"] = shk(hh(push(1.05, 1.1, (.47, .47)), 1.), [CUE["f0"]], .9)
IMG(a_("6.3"), "sc_fazal_khirki", push(1.0, 1.1, (.45, .45)), [], [FXmotes], "night", .9)
IMG(a_("6.4"), "nahar_sadak", drift(1.15, (.35, .55), (.62, .55)), [
    lambda f, M, t: LT.pool(f, *C.to_screen(M, lerp(300, 1000, np.clip((t - a_("6.4")) / 9, 0, 1)), 410), 300, (90, 200, 255), .5, .85),
    lambda f, M, t: cutout(f, M, cyc("shamsher_run", 4, .1, t) + "_sil", lerp(180, 940, np.clip((t - a_("6.4")) / 9, 0, 1)), 412, 100, shadow=0, alpha=.85),
    lambda f, M, t: lights(f, M, lerp(180, 940, np.clip((t - a_("6.4")) / 9, 0, 1)) + 32, 378, 8, 3, WHITE, .8)], [FXfog], "night", .8)
CU(a_("6.5"), "dh_bilal", look=(.7, -.2), mood="fear", nerv=.7, seed=1, z=2.2)
def curtain_hand(f, M, t):
    a = max([max(0, 1 - abs(t - w_("6.6", w)) / .5) for w in ("ek", "do", "teen")] + [0])
    return cutout(f, M, "shamsher_haath_sil", 1080, 380, 260, shadow=0, alpha=.45 * a + .1 * ss(w_("6.6", "parde"), w_("6.6", "ek"), t))
IMG(a_("6.6"), "sc_fazal_khirki", push(1.15, 1.3, (.65, .4)), [curtain_hand], [FXmotes], "night", .85)
IMG(a_("6.7"), "cu_radio", push(1.05, 1.2, (.6, .5)), [lambda f, M, t: glow(f, M, 870, 415, 70, (60, 160, 255), .6 * (.6 + .4 * noise1(t * 9, 3)) * ss(w_("6.7", "chal", 0, -.3), w_("6.7", "chal"), t))],
    [lambda f, t, M: FX.glitch(f, t, .4 * ss(w_("6.7", "kharkharahat"), w_("6.7", "kharkharahat", 0, .5), t), 2) if t > w_("6.7", "kharkharahat") else f], "night", .85)
IMG(a_("6.8"), "jeep_dhancha", lambda t, p: C.pan_reveal(p, 0, 1, 1.25, (.65, .45), (.38, .55)), [
    lambda f, M, t: lights(f, M, 485, 547, 110, 8, YEL, .2 + .7 * max(0, 1 - abs(t - w_("6.8", "horn")) / .8))], [FXfog], "night", .8)
OTS(a_("6.9"), "dh_bilal", "dh_rehmat", "r", [("look_at", a_("6.9"), None, {"x": -1})], "fear", .6, seed=1)
CU(a_("6.10"), "dh_rehmat", look=(-.9, .2), mood="neutral", seed=2, z=2.0)
IMG(a_("6.11"), "cu_ghari", push(1.05, 1.25, (.42, .55)), [], [], "night", .9)
CU(w_("6.11", "ek"), "dh_bilal", look=(.3, .35), mood="fear", seed=1, z=2.2)
CU(a_("6.12"), "dh_gulnaz", x=560, z=2.4, look=(.6, -.1), mood="fear", nerv=.6, seed=3, dim=.7)
POV(a_("6.13"), "windscreen", [red(lambda t: lerp(600, 470, ss(w_("6.13", "baayen"), w_("6.13", "baayen", 0, 2.5), t)), 345, 78, 8)], 1.05, 1.15, .7)
OTS(a_("6.14"), "dh_bilal", "dh_rehmat", "r", [("head_tilt", a_("6.14"), None, {"ang": -4})], "angry", .4, seed=1)
CU(a_("6.15"), "dh_rehmat", items=[("shake_head", a_("6.15"), None, {"n": 2, "amp": 1.3})], look=(-.7, 0), mood="fear", nerv=1., seed=2, z=2.0)
POV(a_("6.16"), "pul_saamne", [red(lambda t: 470, 330, 78, 7, lambda t: .5 * (1 - ss(a_("6.16"), a_("6.16", 3), t)))], 1.1, 1.3, 1.2, c=(.45, .5))
SH[-1]["cam"] = shk(hh(push(1.1, 1.3, (.45, .5)), 1.2), [w_("6.16", "brake")], .7)
IMG(a_("6.17"), "laalpari_khirki", push(1.5, 1.62, (.37, .33)), [maqbool("maqbool_haath", 10.)], [FXfog], "night", .78)

# ================= 7. CHHAT, ULTA CHEHRA, STEERING
TR += [(a_("7.1", -.3), "lights_out", (W * .5, H * .2))]
def dent(t0):
    return lambda b, t: b if t < t0 else cv2.warpAffine(b, np.float32([[1, 0, 0], [0, 1, 10 * ss(t0, t0 + .15, t)]]), (b.shape[1], b.shape[0]), borderMode=cv2.BORDER_REFLECT)
IMG(a_("7.1"), "chhat", shk(lambda t, p: C.dutch(p, 0, 1, 1.1, 5, (.5, .35)), [w_("7.1", "dhap")], 1.2), [], [FXmotes], "night", .8, pre=dent(w_("7.1", "dhap")))
IMG(a_("7.2"), "chhat", push(1.15, 1.3, (.5, .32)), [lambda f, M, t: roof_press(f, M, t, a_("7.2", .3))], [], "night", .75, pre=dent(0))
CU(w_("7.2", "driver"), "dh_bilal", look=(0, -1), mood="fear", nerv=.2, seed=1, z=2.2)
POV(a_("7.3"), "windscreen", [lambda f, M, t: cutout(f, M, "shamsher_ulta", 640, lerp(-60, 560, out_cubic((t - CUE["s3"] + .2) / .5)) if t > CUE["s3"] - .2 else -400, 560, shadow=0, light=(.8, .85, .9))], 1.05, 1.1, fx=(FXfog, FXspeed(CUE["s3"], 1.2)))
SH[-1]["cam"] = shk(hh(push(1.05, 1.12, (.47, .47)), 1.), [CUE["s3"]], 1.4)
IMG(w_("7.3", "safed"), "sc_ulta", shk(push(1.1, 1.2, (.5, .4)), [w_("7.3", "safed")], .4), [], [FXflash(w_("7.3", "safed"), .3)], "night", .85)
IMG(a_("7.4"), "sc_ulta", hh(push(1.3, 1.45, (.5, .35)), 1.5), [], [], "blood", .8)
CU(a_("7.5"), "dh_bilal", items=[("tremble", a_("7.5"), None, {"amp": .6})], look=(0, 0), mood="fear", nerv=1., seed=1, z=2.0, cam=shk(push(2.0, 2.1, (.5, (FY + 70) / 756)), [a_("7.5", .5), a_("7.5", 2)], .5))
IMG(a_("7.6"), "sc_steering", shk(push(1.0, 1.1, (.5, .5)), [a_("7.6", .3)], .6), [], [], "night", .85)
IMG(a_("7.7"), "nahar_sadak", shk(push(1.6, 1.7, (.4, .58)), [a_("7.7", .3)], .5), [lambda f, M, t: LT.pool(f, *C.to_screen(M, 540, 410), 220, (90, 200, 255), .6, .85)], [FXfog], "night", .8)

CU(a_("7.8"), "dh_gulnaz", x=560, z=2.2, items=[("cry", a_("7.8"), None)], look=(.4, .3), mood="sad", seed=3, dim=.7)
CU(a_("7.9"), "dh_bilal", items=[("recoil", CUE["f1"], None, {"dist": 16})], look=(.1, 0), mood="fear", nerv=.8, seed=1, z=2.0, cam=shk(push(2.0, 2.05, (.5, (FY + 70) / 756)), [CUE["f1"]], .7))
IMG(w_("7.9", "gulnaz"), "bus_andar", push(1.3, 1.36, (.42, .5)), [K_("gulnaz_botal", 520, 760, 600)], [FXmotes], "night", .78)
OTS(a_("7.10"), "dh_gulnaz", "dh_bilal", "l", [], "sad", seed=3)

# ================= 8. FAZAL
TR += [(a_("8.1", -.4), "ink")]
AVP, ANEAR = (660, 330), (672, 770)
IMG(a_("8.1"), "bus_andar", push(1.05, 1.1, (.5, .5)), [
    lambda f, M, t: (lambda q: cutout(f, M, cyc("fazal_walk", 4, .17, t), q[0], q[1], 620 * q[2], flip=True))(BG.depth_point(AVP, ANEAR, lerp(.62, .9, np.clip((t - a_("8.1")) / 5, 0, 1)), .1))],
    [FXmotes], "night", .78)
CU(a_("8.2"), "dh_bilal", items=[("look_back", a_("8.2"), None, {"side": "r"})], mood="fear", nerv=1., seed=1, z=2.0)
IMG(a_("8.3"), "darwaza", push(1.05, 1.2, (.65, .4)), [K_("fazal_darwaza", 930, 560, 380)], [FXfog2, lambda f, t, M: fog(f, t, .4, .5, 40, (190, 190, 185), 5)], "night", .82)
IMG(a_("8.4"), "darwaza", push(1.15, 1.25, (.65, .45)), [K_("fazal_darwaza", 930, 560, 380, flip=False)],
    [lambda f, t, M: fog(f, t, .55 * ss(w_("8.4", "dhund"), w_("8.4", "dhund", 0, 1.5), t), .3, 60, (200, 200, 195), 7), FXbreath(980, 300)] if False else
    [lambda f, t, M: fog(f, t, .55 * ss(w_("8.4", "dhund"), w_("8.4", "dhund", 0, 1.5), t), .3, 60, (200, 200, 195), 7)], "night", .82)
IMG(a_("8.5"), "sc_fazal_kheench", shk(push(1.05, 1.18, (.5, .45)), [CUE["s4"]], 1.3), [], [FXspeed(CUE["s4"], 1.2)], "night", .85)
IMG(a_("8.6"), "darwaza", hh(push(1.2, 1.3, (.7, .5)), 1.2), [lambda f, M, t: glow(f, M, 1000, 380, 140, (230, 230, 230), 1.2 * max(0, 1 - abs(t - w_("8.6", "chhapaak")) / .4))],
    [lambda f, t, M: fog(f, t, .6, .25, 70, (190, 190, 185), 7)], "night", .8)
IMG(a_("8.7"), "cu_chappal", push(1.0, 1.15, (.3, .55)), [], [], "blood", .85)
again(w_("8.7", "sadak"), lambda t, p: C.pan_reveal(p, 0, 1, 1.35, (.3, .7), (.75, .55)))
CU(a_("8.8"), "dh_gulnaz", x=560, z=2.3, items=[("cry", a_("8.8"), None)], look=(0, .3), mood="fear", seed=3, dim=.7)
IMG(a_("8.9"), "sc_girebaan", shk(push(1.0, 1.1, (.6, .4)), [a_("8.9", .2)], .5), [], [], "night", .85)
CU(a_("8.10"), "dh_rehmat", items=[("tremble", a_("8.10"), None, {"amp": .4})], look=(-.8, .2), mood="fear", nerv=.5, seed=2, z=2.2)

# ================= 9. PHONE, CHAABI, PEECHE SE AATA HAI, SHEESHA
TR += [(a_("9.1", -.4), "ink")]
POV(a_("9.1"), "windscreen", [red(lambda t: 600, 345, 78, 8, lambda t: 1 - .7 * max(0, 1 - abs(t - w_("9.1", "dheemi")) / .3))], 1.0, 1.08, .6)
IMG(a_("9.2"), "cu_phone", shk(push(1.0, 1.12, (.5, .6)), [CUE["f2"]], 1.), [lambda f, M, t: glow(f, M, 660, 570, 160, (255, 230, 200), .25 * (t > CUE["f2"]))], [], "night", .85)
IMG(w_("9.2", "teenon"), "sc_cabin", shk(push(1.1, 1.15, (.55, .5)), [w_("9.2", "teenon", 0, .1)], .6), [], [FXmotes], "night", .9)
CU(a_("9.3"), "dh_bilal", items=[("head_tilt", a_("9.3"), None, {"ang": 5})], look=(-.2, .2), mood="sad", seed=1, z=2.2)
OTS(a_("9.4"), "dh_bilal", "dh_rehmat", "r", [], "neutral", seed=1)
CU(a_("9.5"), "dh_rehmat", look=(-.2, .4), mood="sad", seed=2, z=2.0)
IMG(w_("9.5", "jab"), "bus_andar", push(1.4, 1.45, (.5, .55)), [K_("rehmat_chaabi", 640, 760, 520)], [FXmotes], "night", .75)
IMG(a_("9.6"), "sc_cabin", push(1.0, 1.08, (.55, .5)), [], [flood(a_("9.6"), e_("9.6"), .5), FXmotes], "night", .85)
MIR(a_("9.7"), [mir_lights(.9, lambda t: 1.2),
                in_mirror(lambda t: cyc("shamsher_run", 4, .1, t), 706, 470, lambda t: 0, 1.) if False else
                (lambda f, M, t: cutout(f, M, cyc("shamsher_run", 4, .1, t), 706, 480, 150 + 50 * ss(a_("9.7"), e_("9.7"), t), shadow=0, clip=clipbox(M, *MIRX), light=(.85, .9, .95)))], 1.7, 2.1)
again(w_("9.7", "zanjeer"), hh(push(2.6, 2.8, (.525, .54)), .6))
CU(a_("9.8"), "dh_gulnaz", x=560, z=2.2, items=[("cry", a_("9.8"), None)], look=(.8, 0), mood="angry", seed=3, dim=.72)
CU(a_("9.9"), "dh_rehmat", items=[("freeze", a_("9.9"), None)], look=(.9, -.1), mood="fear", nerv=0, seed=2, z=2.4, z1=2.9)
MIR(a_("9.10"), [in_mirror("shamsher_f_cheekh", 706, 540, 260), mir_lights(.0)], 1.9, 2.2, fx=[lambda f, t, M: f * (.9 + .1 * np.sin(t * 40))])
OTS(a_("9.11"), "dh_bilal", "dh_rehmat", "r", [], "fear", .9, seed=1)
CU(a_("9.12"), "dh_rehmat", look=(.1, 0), mood="fear", seed=2, z=2.1)
OTS(a_("9.13"), "dh_gulnaz", "dh_rehmat", "l", [], "neutral", .2, seed=3)
CU(a_("9.14"), "dh_rehmat", look=(-.8, .3), mood="sad", seed=2, z=2.2)
def long_arm(t0, t1, x0, x1, y=420, h=330, a=1., win=None):
    def fn(f, M, t):
        cl = None
        if win: cl = np.maximum(clipbox(M, *win), clipbox(M, 0, win[1], win[2], win[1] + 150))
        return cutout(f, M, "shamsher_lamba", lerp(x0, x1, ss(t0, t1, t)), y, h, flip=True, shadow=0, light=(.75, .8, .85), alpha=a, clip=cl)
    return fn
IMG(a_("9.15"), "pichhla_sheesha", shk(push(1.05, 1.15, (.55, .4)), [CUE["s5"]], 1.4), [long_arm(CUE["s5"], CUE["s5"] + 3, 900, 620, 470, 280, win=(456, 184, 856, 464))], [FXflash(CUE["s5"], .6), FXspeed(CUE["s5"], 1.)], "night", .8)
again(w_("9.15", "ungliyon"), push(1.3, 1.4, (.6, .45)))
IMG(a_("9.16"), "sc_haath_seat", push(1.0, 1.12, (.35, .5)), [], [], "night", .8)
again(w_("9.16", "soongha"), push(1.25, 1.35, (.3, .45)))
IMG(a_("9.17"), "bus_andar", shk(push(1.15, 1.25, (.5, .45)), [w_("9.17", "jhatka")], 1.2), [P_("dh_rehmat", 760, 760, 520, look=(.6, 0), mood="fear", nerv=1., seed=2),
    long_arm(a_("9.17"), w_("9.17", "jhatka"), 1250, 940, 330, 300, 1.)], [FXmotes], "night", .75)
def arm917(f, M, t):
    x = lerp(1400, 990, ss(a_("9.17"), w_("9.17", "jhatka"), t)) + 700 * ss(w_("9.17", "jhatka"), w_("9.17", "jhatka", 0, .4), t)
    return cutout(f, M, "shamsher_lamba", x, 560, 380, flip=True, shadow=0, light=(.7, .75, .8), clip=clipbox(M, -400, 0, x - 20, 756, 8))
SH[-1]["acts"][1] = arm917

# ================= 10. AAGE NIKALNA, "RUKO!", PUL
TR += [(a_("10.1", -.3), "ink")]
CU(a_("10.1"), "dh_bilal", items=[("gesture_talk", a_("10.1"), e_("10.1"), {"side": "r", "beats": [w_("10.1", "bas"), w_("10.1", "khatam")], "amp": .6})], look=(0, 0), mood="angry", nerv=.4, seed=1, z=1.8)
CU(a_("10.2"), "dh_rehmat", items=[("scream", a_("10.2"), e_("10.2"))], look=(-.8, 0), mood="fear", nerv=1., seed=2, z=2.0)
IMG(a_("10.3"), "laalpari_side", drift(1.15, (.35, .5), (.55, .5)), [lambda f, M, t: lights(f, M, 1200, 470, 60, 9, YEL, .3 + .5 * ss(a_("10.3"), e_("10.3"), t))], [FXfog], "night", .8)
IMG(a_("10.4"), "sc_barabar", lambda t, p: C.pan_reveal(p, 0, 1, 1.2, (.35, .5), (.65, .5)), [], [FXfog], "night", .8)
SH[-1]["cam"] = lambda t, p: C.pan_reveal(p, 0, 1, 1.2, (.35, .5) if t < w_("10.4", "mude") else (.6, .5), (.65, .5))
IMG(a_("10.5"), "laalpari_side", shk(push(1.4, 1.5, (.45, .4)), [CUE["s6"]], 1.5), [
    lambda f, M, t: cutout(f, M, "sawari_cheekh", 600, 760, 520 * (1 + .55 * out_cubic((t - CUE["s6"]) / .25)), shadow=0, light=(.7, .8, .85))], [FXspeed(CUE["s6"], 1.2)], "blood", .8)
MIR(a_("10.6"), [lambda f, M, t: f + lights(np.zeros_like(f), M, 706, 360, 40 * (1 - .8 * ss(a_("10.6"), e_("10.6"), t)), 6 * (1 - .7 * ss(a_("10.6"), e_("10.6"), t)), RED, 1 - ss(e_("10.6", -1.2), e_("10.6"), t)) * clipbox(M, *MIRX)[..., None]], 1.6, 1.8)
IMG(a_("10.7"), "sc_cabin", push(1.0, 1.05, (.5, .5)), [], [FXmotes], "night", .9)
CU(a_("10.8"), "dh_bilal", items=[("nod", a_("10.8"), None, {"n": 1})], look=(-.6, 0), mood="smile", seed=1, z=2.0)
CU(a_("10.9"), "dh_gulnaz", x=560, z=2.1, mood="smile", seed=3, dim=.75, extra=lambda t: {"eyes": .1})
IMG(a_("10.10"), "cu_tokri", push(1.1, 1.3, (.55, .5)), [], [], "night", .85)
CU(w_("10.10", "kam"), "dh_gulnaz", x=560, z=2.5, items=[("freeze", w_("10.10", "kam"), None)], look=(.2, .3), mood="fear", nerv=.1, seed=3, dim=.7)
POV(a_("10.11"), "pul_saamne", [], 1.0, 1.25, 1.)
CU(a_("10.12"), "dh_bilal", items=[("tremble", a_("10.12"), None, {"amp": .5})], look=(0, -.1), mood="fear", nerv=1., seed=1, z=2.1)
CU(a_("10.13"), "dh_rehmat", items=[("scream", a_("10.13"), e_("10.13"))], look=(.5, 0), mood="fear", nerv=1., seed=2, z=2.0)
IMG(a_("10.14"), "bus_latki", shk(push(1.0, 1.1, (.6, .45)), [CUE["s7"]], 1.4), [], [FXfog, FXspeed(CUE["s7"], 1.)], "night", .85)
again(w_("10.14", "aadhi"), push(1.3, 1.4, (.62, .52)))

# ================= 11. REHMAT, PALTA, 1996
TR += [(a_("11.1", -.3), "ink")]
IMG(a_("11.1"), "sc_cabin", push(1.05, 1.1, (.5, .5)), [], [flood(a_("11.1"), e_("11.1"), .45)], "night", .85)
CU(a_("11.2"), "dh_rehmat", look=(.7, .1), mood="sad", seed=2, z=2.1)
IMG(a_("11.3"), "sc_rehmat_aankhen", push(1.0, 1.15, (.5, .45)), [], [FXfog], "night", .82)
IMG(a_("11.4"), "kh_rehmat", shk(push(1.1, 1.25, (.45, .45)), [CUE["s8"]], 1.4), [], [FXspeed(CUE["s8"], 1.2)], "blood", .85)
shot(a_("11.5"), "pul_side", shk(push(2.0, 2.1, (.62, (FY + 70) / 756)), [a_("11.5", .2)], .6), [P_("dh_rehmat", 830, 760, 620, items=[("scream", a_("11.5"), e_("11.5"))], look=(-.8, 0), mood="fear", nerv=1., seed=2)], [FXfog], "night", .7)
IMG(w_("11.5", "jeep"), "pul_side", push(1.25, 1.3, (.75, .55)), [lambda f, M, t: cutout(f, M, "rehmat_kheencha", lerp(1050, 1250, ss(w_("11.5", "jeep"), e_("11.5", 1.5), t)), 525, 230)], [FXfog2], "night", .7)
BLK += [(e_("11.5", .5), a_("11.6", -.05))]
IMG(a_("11.6"), "nahar_sadak", push(1.2, 1.3), [lambda f, M, t: lights(f, M, lerp(400, 900, np.clip((t - a_("11.6")) / 2, 0, 1)), 395, 36, 6, YEL, .8)], [FXfog], "sepia", .85)
IMG(w_("11.6", "dheemi"), "pul_saamne", push(1.2, 1.3), [], [FXfog], "sepia", .85)
shot(w_("11.6", "botal"), "mirror", push(2.0, 2.1, (.525, .48)), [mir_lights(.8), lambda f, M, t: cutout(f, M, cyc("shamsher_run", 4, .1, t), 706, 480, 190, shadow=0, clip=clipbox(M, *MIRX), light=(.85, .9, .95))], [], "sepia", .85)
IMG(a_("11.7"), "pul_side", hh(push(1.05, 1.15, (.6, .5)), .8), [lambda f, M, t: cutout(f, M, "rehmat_kheencha", lerp(1150, 1340, ss(a_("11.7"), a_("11.7", 3), t)), 525, 230, alpha=1 - ss(a_("11.7", 2.4), a_("11.7", 3.2), t))], [FXfog, FXfog2], "night", .75)
IMG(w_("11.7", "chaabiyon"), "cu_guchha_sadak", push(1.0, 1.12, (.55, .6)), [], [], "night", .85)
TR += [(a_("11.8", -.4), "ink")]
IMG(a_("11.8"), "b96_pul", push(1.0, 1.1, (.5, .5)), [], [FXfog], "sepia", .9)
IMG(w_("11.8", "driver"), "sc_1996_jeep", push(1.0, 1.08, (.55, .45)), [], [], "sepia", .9)
again(w_("11.8", "aage"), push(1.2, 1.3, (.25, .3)))
IMG(a_("11.9"), "sc_1996_jeep", hh(push(1.25, 1.4, (.72, .4)), 1.), [], [], "sepia", .9)
IMG(a_("11.10"), "sc_1996_takkar", shk(push(1.0, 1.15, (.5, .45)), [w_("11.10", "kaata"), w_("11.10", "takrayi")], 1.), [], [], "sepia", .9)
again(w_("11.10", "shamsher"), push(1.3, 1.4, (.35, .5)))
IMG(a_("11.11"), "sc_1996_gawahi", push(1.0, 1.12, (.45, .55)), [], [], "sepia", .9)
again(w_("11.11", "kachehri"), push(1.25, 1.35, (.4, .75)))
TR += [(a_("11.12", -.3), "ink")]
CU(a_("11.12"), "dh_gulnaz", x=560, z=2.2, items=[("cry", a_("11.12"), None)], look=(.3, .35), mood="sad", seed=3, dim=.72)
CU(a_("11.13"), "dh_bilal", look=(0, -.05), mood="fear", nerv=.1, seed=1, z=2.3)
IMG(w_("11.13", "haath"), "laalpari_khirki", push(1.5, 1.6, (.37, .33)), [maqbool("maqbool_haath", 9.)], [FXfog], "night", .8)

# ================= 12. PUL PAR MUQABLA, CHAABI, KHATMA
TR += [(a_("12.1", -.3), "ink")]
IMG(a_("12.1"), "bus_latki", shk(push(1.1, 1.25, (.55, .55)), [a_("12.1", .4)], .7), [], [FXfog], "night", .8)
IMG(a_("12.2"), "sc_dhakka", shk(push(1.0, 1.12, (.6, .45)), [CUE["s9"]], 1.4), [], [FXspeed(CUE["s9"], 1.)], "night", .85)
IMG(a_("12.3"), "pul_side", hh(push(1.3, 1.4, (.5, .45)), 1.), [lambda f, M, t: cutout(f, M, "shamsher_B", 640, 760, 520, shadow=0, light=(.75, .8, .85))], [FXfog], "blood", .75)
CU(a_("12.4"), "dh_gulnaz", x=560, z=2.0, items=[("tremble", a_("12.4"), None, {"amp": .5})], look=(.6, 0), mood="fear", nerv=1., seed=3, dim=.72)
IMG(a_("12.5"), "cu_guchha_sadak", push(1.05, 1.25, (.6, .6)), [lambda f, M, t: glow(f, M, 1000, 600, 40, (220, 230, 255), .5 + .4 * np.sin(t * 3))], [], "night", .85)
CU(a_("12.6"), "dh_bilal", look=(0, .3), mood="fear", nerv=.1, seed=1, z=2.5)
IMG(a_("12.7"), "pul_side", push(1.15, 1.25, (.62, .5)), [K_("bilal_ghutna", 1100, 545, 200, flip=True),
    lambda f, M, t: lights(f, M, 470, 330, 40, 6, WHITE, .2 + .8 * ss(w_("12.7", "safed"), w_("12.7", "safed", 0, 1.), t))], [FXfog], "night", .75)
IMG(a_("12.8"), "pul_side", push(1.15, 1.2, (.7, .55)), [lambda f, M, t: cutout(f, M, cyc("bilal_walk", 4, .2, t) if t < e_("12.8") else "bilal_khara", lerp(1250, 900, np.clip((t - a_("12.8")) / max(1, e_("12.8") - a_("12.8")), 0, 1)), lerp(545, 495, np.clip((t - a_("12.8")) / max(1, e_("12.8") - a_("12.8")), 0, 1)), lerp(230, 205, np.clip((t - a_("12.8")) / max(1, e_("12.8") - a_("12.8")), 0, 1)), flip=True)], [FXfog], "night", .75)
IMG(a_("12.9"), "pul_side", push(1.1, 1.2, (.5, .52)), [lambda f, M, t: cutout(f, M, cyc("shamsher_walk", 4, .2, t), lerp(220, 540, ss(a_("12.9"), e_("12.9", .8), t)), 440, 120, shadow=.3, light=(.7, .75, .8)),
    K_("bilal_khara", 900, 495, 205)], [FXfog], "night", .72)
IMG(a_("12.10"), "pul_side", shk(push(1.25, 1.35, (.6, .55)), [CUE["s10"]], 1.3), [
    lambda f, M, t: cutout(f, M, "shamsher_lunge", lerp(560, 840, out_cubic((t - a_("12.10")) / 1.2)), lerp(440, 495, out_cubic((t - a_("12.10")) / 1.2)), 200 * (1 + .3 * ss(CUE["s10"] - .3, CUE["s10"], t)), shadow=.3, light=(.7, .75, .8)),
    K_("bilal_flinch", 960, 500, 210, flip=True)], [FXspeed(CUE["s10"], 1.)], "night", .72)
IMG(CUE["s10"] + .15, "cu_kalai", shk(push(1.1, 1.2, (.45, .45)), [CUE["s10"] + .15], .8), [], [], "blood", .85)
IMG(a_("12.11"), "laalpari_peeche", push(1.15, 1.25, (.4, .55)), [lambda f, M, t: lights(f, M, 759, 465, 268, 9, RED, ss(w_("12.11", "jali", 0, -.3), w_("12.11", "jali", 0, .6), t))], [FXfog, FXfog2], "night", .75)
IMG(a_("12.12"), "laalpari_khirki", push(1.45, 1.6, (.38, .33)), [maqbool(lambda t: "maqbool_haath" if t < w_("12.12", "ungli") else "maqbool_ishara", 3.)], [FXfog], "night", .82)
CU(a_("12.13"), "dh_bilal", bg="pul_side", items=[("gesture_talk", a_("12.13"), e_("12.13"), {"side": "r", "beats": [w_("12.13", "shamsher"), w_("12.13", "le")], "amp": .9})], look=(-.6, 0), mood="angry", nerv=.4, seed=1, z=1.9, dim=.72, fx=[FXfog])
IMG(w_("12.13", "to", 1), "pul_side", push(1.3, 1.35, (.65, .55)), [K_("bilal_phenk", 900, 495, 215, flip=True)], [FXfog], "night", .75)
IMG(a_("12.14"), "cu_chaabi_hawa", lambda t, p: (lambda c: (c[0], c[1], c[2], 6 * np.sin(t * 1.2)))(C.push_in(p, 0, 1, 1.05, 1.2, (.55, .45))), [], [], "night", .85)
BLK += [(e_("12.14", .6), e_("12.14", 1.1))]
IMG(a_("12.15"), "pul_side", push(1.25, 1.3, (.55, .55)), [lambda f, M, t: cutout(f, M, cyc("shamsher_run", 4, .1, t), lerp(250, 540, ss(a_("12.15"), w_("12.15", "kooda"), t)), 440, 120, shadow=.3, light=(.7, .75, .8)), K_("bilal_phenk", 900, 495, 215, flip=True)], [FXfog], "night", .75)
IMG(w_("12.15", "kooda"), "pul_side", hh(push(1.15, 1.25, (.5, .6)), 1.), [lambda f, M, t: cutout(f, M, "shamsher_chhalang", lerp(560, 720, ss(w_("12.15", "kooda"), e_("12.15", .5), t)), lerp(440, 700, ss(w_("12.15", "kooda"), e_("12.15", .5), t) ** 2), 170, shadow=0, light=(.7, .75, .8))], [FXfog], "night", .75)
IMG(a_("12.16"), "sc_khatma", shk(push(1.0, 1.15, (.5, .5)), [CUE["s11"]], 1.3), [], [FXspeed(CUE["s11"], 1.)], "night", .85)
again(w_("12.16", "zanjeer"), shk(push(1.3, 1.4, (.45, .4)), [w_("12.16", "zanjeer")], .4))
IMG(a_("12.17"), "paani", hh(push(1.2, 1.3, (.4, .45)), 1.2), [lambda f, M, t: cutout(f, M, "sawari_haath", 470, 700 + 10 * np.sin(t * 2), 330, shadow=0, light=(.6, .65, .7), alpha=.9),
    sink("shamsher_doobta", 520, 520, 560, 300, a_("12.17"), e_("12.17"))], [FXfog], "night", .7)
IMG(a_("12.18"), "paani", push(1.2, 1.35, (.4, .45)), [sink("shamsher_doobta", 520, 560, 900, 300, a_("12.18"), w_("12.18", "aakhir")),
    lambda f, M, t: (lambda f2: lights(f2, M, 490, 445, 0, 7, WHITE, (1 - ss(w_("12.18", "ek"), w_("12.18", "ek", 0, .3), t)) * ss(w_("12.18", "aakhir"), w_("12.18", "aakhir", 0, .3), t)))(
        lights(f, M, 550, 445, 0, 7, WHITE, (1 - ss(w_("12.18", "kar"), w_("12.18", "kar", 0, .3), t)) * ss(w_("12.18", "aakhir"), w_("12.18", "aakhir", 0, .3), t)))], [FXfog], "night", .7)
IMG(a_("12.19"), "paani", push(1.0, 1.06, (.4, .45)), [lambda f, M, t: glow(f, M, 480, 430, 20, (200, 200, 200), .5 * max(0, 1 - abs(t - w_("12.19", "horn")) / .4))], [FXfog], "night", .7)
BLK += [(e_("12.19", .5), a_("12.20", -.1))]

# ================= 13. SUBAH
IMG(a_("12.20"), "pul_subah", lambda t, p: C.pull_back(p, 0, 1, 1.25, 1.05, (.55, .55)), [K_("bilal_kalai", 600, 645, 260)],
    [lambda f, t, M: fog(f, t, .4 * (1 - ss(a_("12.20"), e_("12.20", 3), t)), .3, 15, (220, 220, 225), 3)], "cold", 1.)
IMG(a_("13.1"), "laalpari_peeche", push(1.0, 1.08, (.45, .5)), [lambda f, M, t: lights(f, M, 759, 465, 268, 9, RED, max(0, 1 - abs(t - w_("13.1", "jhapki")) / .25) + .5)],
    [lambda f, t, M: f * (1 - .85 * ss(w_("13.1", "ghul"), e_("13.1"), t)) + np.float32((220, 215, 210)) * .85 * ss(w_("13.1", "ghul"), e_("13.1"), t)], "cold", .9)
shot(a_("13.2"), "pul_subah", push(2.1, 2.2, (560 / 1344, (FY + 70) / 756)), [P_("dh_gulnaz", 560, 760, 620, items=[("cry", a_("13.2"), None)], look=(.6, .2), mood="sad", seed=3)], [], "cold", .95)
IMG(a_("13.3"), "cu_phool_paani", push(1.0, 1.12, (.5, .55)), [], [], "cold", 1.)
IMG(w_("13.3", "phir"), "sc_subah", push(1.0, 1.08, (.55, .5)), [], [], "cold", 1.)
shot(a_("13.4"), "pul_subah", push(1.9, 1.95, ((560 + 90) / 1344, (FY + 80) / 756)), [P_("dh_gulnaz", 560, 760, 620, look=(.85, 0), mood="sad", seed=3), K_("bilal_peeth2", 1000, 790, 540, flip=True, shadow=0)], [], "cold", .95)
IMG(w_("13.4", "bhai"), "cu_dupatta", push(1.0, 1.1, (.5, .5)), [], [], "cold", 1.)
shot(a_("13.5"), "pul_subah", push(2.1, 2.2, (700 / 1344, (FY + 70) / 756)), [P_("dh_bilal", 700, 760, 620, look=(-.5, 0), mood="sad", seed=1)], [], "cold", .95)
again(w_("13.5", "hum"), push(2.3, 2.4, (700 / 1344, (FY + 60) / 756)))
SH[-1]["acts"] = [P_("dh_bilal", 700, 760, 620, look=(.8, -.1), mood="smile", seed=1)]
IMG(a_("13.6"), "cu_chappal_pul", push(1.0, 1.12, (.45, .55)), [], [], "cold", 1.)
TR += [(a_("13.7", -.4), "ink")]
IMG(a_("13.7"), "sc_cabin", push(1.0, 1.06, (.65, .5)), [], [], "cold", 1.05)
IMG(w_("13.7", "overtake"), "cu_kalai", push(1.1, 1.2, (.45, .45)), [], [], "cold", .85)
IMG(a_("13.8"), "cabin_side", push(1.0, 1.15, (.25, .55)), [], [FXmotes], "cold", .85)
IMG(a_("13.9"), "windscreen_laal", push(1.0, 1.15, (.5, .5)), [red(671, 354, 110, 7, lambda t: .8 * (1 - ss(e_("13.9", -1), e_("13.9", 1.5), t)))], [FXfog], "night", .8)

# ====== jaanch pass 1 ke baad: lambe khaali manzar mein kirdar ka reaction (har manzar mein banda)
CU(w_("5.9", "jild"), "dh_bilal", items=[("tremble", w_("5.9", "jild"), None, {"amp": .4})], look=(.9, -.1), mood="fear", nerv=1., seed=1, z=2.3)
CU(w_("6.16", "aadhi"), "dh_bilal", look=(0, .1), mood="fear", nerv=.6, seed=1, z=2.2)
CU(w_("7.1", "bhaari"), "dh_bilal", items=[("recoil", w_("7.1", "bhaari"), None, {"dist": 10})], look=(0, -1), mood="fear", nerv=.3, seed=1, z=2.1)
CU(w_("7.2", "qadmon"), "dh_gulnaz", x=560, z=2.2, look=(.2, -1), mood="fear", nerv=.2, seed=3, dim=.7)
CU(w_("7.7", "chehra"), "dh_bilal", items=[("tremble", w_("7.7", "chehra"), None, {"amp": .5})], look=(0, -.9), mood="fear", nerv=.4, seed=1, z=2.2)
CU(w_("8.6", "ghisatne"), "dh_gulnaz", x=560, z=2.3, items=[("tremble", w_("8.6", "ghisatne"), None, {"amp": .5})], look=(.9, 0), mood="fear", nerv=1., seed=3, dim=.7)
CU(w_("10.11", "wahi"), "dh_bilal", look=(0, -.1), mood="fear", nerv=.5, seed=1, z=2.1, z1=2.5)
CU(w_("12.19", "ghuti"), "dh_bilal", bg="pul_side", look=(-.5, .4), mood="fear", nerv=.2, seed=1, z=2.0, dim=.7, fx=[FXfog])
