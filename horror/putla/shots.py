# PUTLA: shot list (anim.py exec karta hai). Manzar px 1376x768. Har shot mein koi zinda (palak/nazar/baat/harkat) ya cheez khud hilti.
P_ = lambda *a, **k: (lambda f, M, t: pup(f, M, *a[:1], t, *a[1:], **k))
K_ = lambda n, *a, **k: (lambda f, M, t: cutout(f, M, n if not callable(n) else n(t), *a, **k))
BW, BH = 1376., 768.
def _cl(z, cx, cy):
    hw, hh = .5 / z, (584.8 / z / 2) / BH
    return min(max(cx, hw), 1 - hw), min(max(cy, hh), 1 - hh)
def cam(z0, z1, cx, cy, dx=0., dy=0.):
    """dheema push (z0->z1) + halki sarakna; frame hamesha tasveer ke andar"""
    def f(t, p):
        e = in_out(p); z = lerp(z0, z1, e); x, y = _cl(z, cx + dx * e, cy + dy * e); return (z, x, y, 0.)
    return f
def push(z0, z1, c=(.5, .5)): return cam(z0, z1, c[0], c[1])
def wu(x, y, h, z0=1.5, z1=1.58, dx=0.):          # kamar se upar
    return cam(z0, z1, (x + dx) / BW, (y - h * .66) / BH)
def fc(x, y, h, z=2.6, dx=0.):                    # chehra qareeb (chehre ki ASAL jagah)
    return cam(z * .9, z, (x + dx) / BW, (y - h * .86) / BH)
def hh(c, amt=1.): return lambda t, p: C.handheld(c(t, p), t, amt)
def shk(c, hits, amp=1.): return lambda t, p: C.shake(c(t, p), t, hits, amp)
def tighter(c, k=1.22, dx=.04):
    def f(t, p):
        z, x, y, r = c(t, p); z2 = max(1.0, z * k); x2, y2 = _cl(z2, x + dx, y - .02); return (z2, x2, y2, r)
    return f
def lamp(seed=0, base=.62, a=.12): return lambda t: base * (1 + a * (LT.candle(t, seed) - 1) * 4)
def tube(seed=0, bad=.4): return lambda t: .55 + .45 * LT.tube_flicker(t, seed, bad)
FXmotes = lambda f, t, M: FX.motes(f, t, 30, 3, .3)
FXfog = lambda f, t, M: FX.fog_layer(f, t, .16, .75, 14)
def FXspeed(t0, dur=1.2): return lambda f, t, M: FX.speed_lines(f, t, .8 * (1 - ss(t0 + dur * .5, t0 + dur, t)), int(t0)) if t0 <= t < t0 + dur else f
def FXpool(x, y, r=240): return lambda f, t, M: LT.pool(f, *C.to_screen(M, x + 18 * np.sin(t * .8), y), r * _scale(M), (80, 160, 255), .75, .6)
def FXunder(x, y, r=300, a=.6): return lambda f, t, M: LT.under_light(f, *C.to_screen(M, x, y), r * _scale(M), a)
def FXblood(t0, x, y, n=3): return lambda f, t, M: FX.blood_drip(f, t, t0, *C.to_screen(M, x, y), n) if t >= t0 else f
def again(t, c, after=None):
    """pichhla shot doosre zaviye se (lamba shot todne ke liye)"""
    q = dict(SH[-1] if after is None else after); q['t'] = t; q['cam'] = c; SH.append(q)

# ---- likhai (naam, silai, khat): manzar ke px mein, waqt par ubharti
def write(items, size=40, font="C:/Windows/Fonts/segoepr.ttf"):
    def act(f, M, t):
        on = [it for it in items if t >= it[3]]
        if not on: return f
        u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u); s = _scale(M)
        try: F = ImageFont.truetype(font if os.name == "nt" else FONT, int(size * s))
        except Exception: F = ImageFont.truetype(FONT, int(size * s))
        for tx, x, y, t0, col, strike in on:
            X_, Y_ = C.to_screen(M, x, y); a = min(1, (t - t0) / .4)
            n = max(1, int(len(tx) * min(1, (t - t0) / .9)))
            d.text((X_, Y_), tx[:n], font=F, fill=tuple(int(c * a + 40 * (1 - a)) for c in col), anchor="mm")
            if strike and t > t0 + .9:
                bb = d.textbbox((X_, Y_), tx, font=F, anchor="mm"); d.line((bb[0] - 4, (bb[1] + bb[3]) / 2, bb[2] + 4, (bb[1] + bb[3]) / 2), fill=(15, 12, 14), width=max(3, int(6 * s)))
        return np.array(u)[..., ::-1].astype(np.float32)
    return act
def needle_line(x0, y0, x1, y1, t0, t1, col=(200, 205, 215)):
    """sui (patli chamakdar lakeer) jagah badalti: (x0,y0) -> (x1,y1)"""
    def act(f, M, t):
        p = ss(t0, t1, t); x, y = lerp(x0, x1, p), lerp(y0, y1, p); X_, Y_ = C.to_screen(M, x, y); s = _scale(M)
        cv2.line(f, (int(X_), int(Y_)), (int(X_ - 60 * s), int(Y_ - 110 * s)), (40, 40, 44), max(2, int(5 * s)), cv2.LINE_AA)
        cv2.line(f, (int(X_), int(Y_)), (int(X_ - 60 * s), int(Y_ - 110 * s)), col, max(1, int(3 * s)), cv2.LINE_AA)
        return f
    return act
def hang_thread(x, y0, L, t0):
    """chhat se latakta dhaaga, sire par jhoolti sui"""
    def act(f, M, t):
        a = .25 * np.sin((t - t0) * 2.2) * np.exp(-(t - t0) * .15); xe, ye = x + L * np.sin(a), y0 + L * np.cos(a)
        P0, P1 = C.to_screen(M, x, y0), C.to_screen(M, xe, ye); s = _scale(M)
        cv2.line(f, tuple(int(v) for v in P0), tuple(int(v) for v in P1), (30, 26, 30), max(2, int(4 * s)), cv2.LINE_AA)
        cv2.line(f, tuple(int(v) for v in P1), (int(P1[0]), int(P1[1] + 46 * s)), (215, 220, 230), max(3, int(7 * s)), cv2.LINE_AA)
        return f
    return act
def embers(f, M, t, t0, x, y, n=40):
    r = np.random.default_rng(7)
    for k in range(n):
        q = (t - t0 - k * .04)
        if q < 0: continue
        X_, Y_ = C.to_screen(M, x + r.uniform(-160, 160) + 30 * np.sin(q * 3 + k), y - r.uniform(0, 200) - q * 90)
        cv2.circle(f, (int(X_), int(Y_)), max(1, int(3 * _scale(M))), (60, 150, 255), -1, cv2.LINE_AA)
    return f
def twitch(t0, seed=1, amt=1.): return lambda t: MO.ghost_twitch.pose(t, t0, None, seed, amt).get("torso", 0)

# ---- kirdar ki jagah
FY, FH = 800, 560          # aam: pair farsh ke neeche (kamar se upar frame), qad
def ots(t0, bg, spk, sx, lis, lx, items=(), look=(-.8, 0), grade="night", dim=1., fx=(), flip_l=False, mood=None, z=(1.42, 1.5), seed=0, lh=None):
    """bolne wala kathputli + saamne wale ki peeth frame ke kinare (kandhe ke peeche se)"""
    acts = [P_(spk, sx, FY, FH, items=items, look=look, seed=seed, mood=mood)]
    if lis: acts.append(K_(lis + "_peeth", lx, 1060, lh or 800, flip=flip_l, shadow=0))
    cx = (sx * .72 + lx * .28) / BW
    shot(t0, bg, cam(z[0], z[1], cx, (FY - FH * .62) / BH), acts, list(fx), grade, dim)
def solo(t0, bg, ch, x, items=(), look=(0, 0), grade="night", dim=1., fx=(), z=2.5, mood=None, nerv=.3, seed=0, extra=None, c=None):
    shot(t0, bg, c or fc(x, FY, FH, z), [P_(ch, x, FY, FH, items=items, look=look, seed=seed, mood=mood, nerv=nerv, extra=extra)], list(fx), grade, dim)
def ins(t0, bg, c=None, acts=(), fx=(), grade="night", dim=1.):
    shot(t0, bg, c or push(1.02, 1.12), list(acts), list(fx), grade, dim)
def walk_lat(name, x0, x1, y, h, t0, dur, per=.15, n=4, stop=None, y1=None, h1=None):
    """lateral raasta (gali/chhat/kamra/seedhi side se): asal chaal cycle, mooh chalne ki taraf; y1 = dhalaan (seedhi)"""
    def act(f, M, t):
        p = np.clip((t - t0) / dur, 0, 1); fr = cyc(name, n, per, t) if p < 1 or not stop else stop
        return cutout(f, M, fr, lerp(x0, x1, p), lerp(y, y if y1 is None else y1, p), lerp(h, h if h1 is None else h1, p), flip=x1 < x0)
    return act
OPEN = lambda t0, dur=1.: (lambda t: {"mouth": .7 * window(t, t0, t0 + dur, .15, .3)})
SHUT = lambda t0: (lambda t: {"eyes": 1 - ss(t0, t0 + .35, t)})
OPENEYE = lambda t0: (lambda t: {"eyes": ss(t0, t0 + .3, t)})

# ====== 1. JHALAK: seedhi, raat
shot(0, "bg_seedhi_side", hh(cam(1.35, 1.5, 820 / BW, 430 / BH), .5), [
    P_("faraz", 860, 790, 520, items=[("look_back", a_("1.1", .8), None, {"side": "l"})], look=(-.6, .2), nerv=.6, seed=1)],
    [FXmotes], "night", lamp(1, .55))
shot(a_("1.2"), "bg_seedhi", hh(push(1.05, 1.25, (.5, .5)), .4), [K_("faraz_peeth", 260, 1180, 820, shadow=0, light=(.5, .55, .6))], [FXfog], "night", .5)
solo(a_("1.3"), "bg_seedhi_side", "faraz", 860, items=[], look=(-.4, .4), z=2.6, nerv=.7, seed=1, extra=OPEN(a_("1.3", .3), 1.4), dim=lamp(1, .5))
ins(w_("1.3", "ammi"), "sc_ammi_seedhi", push(1.04, 1.16, (.55, .5)), dim=lamp(2, .55))
again(w_("1.3", "sar"), push(1.35, 1.48, (.6, .48)))
solo(w_("1.3", "nahi"), "bg_seedhi_side", "faraz", 860, items=[("freeze", w_("1.3", "nahi"), None), ("tremble", w_("1.3", "nahi", 0, .3), None, {"amp": .4})], look=(-.3, .5), z=2.9, nerv=0, seed=1, dim=lamp(1, .45))
shot(a_("1.4", -.6), "bg_seedhi", shk(push(1.15, 1.35, (.5, .62)), [CUE["s0"]], 1.4), [
    lambda f, M, t: cutout(f, M, "putla_haath", 640, lerp(900, 640, out_cubic((t - CUE["s0"]) / .35)) if t > CUE["s0"] else 900, 380 * (1 + .9 * out_cubic((t - CUE["s0"]) / .3)) if t > CUE["s0"] else 380, rot=-30, shadow=0, light=(.7, .75, .8))],
    [FXspeed(CUE["s0"], 1.2)], "night", .55)
BLK = [(e_("1.4", .2), a_("2.1", -.15))]

# ====== 2. DIN: gali, neeche ka kamra, deewar
TR = [(a_("2.1", -.5), "ink")]
shot(a_("2.1"), "bg_gali", cam(1.05, 1.12, .3, .62, .25, 0), [walk_lat("faraz_walk", 260, 760, 752, 300, a_("2.1"), 5.5, stop="faraz_walk_1")], [], None, 1.)
again(w_("2.1", "shaadi"), cam(1.5, 1.6, .55, .62))
ots(a_("2.2"), "bg_neeche_din", "ammi", 470, "faraz", 1150, look=(.8, 0), grade=None, dim=.95, seed=2)
ots(a_("2.3"), "bg_neeche_din", "faraz", 860, "gulzar", 260, items=[("point", w_("2.3", "deewar"), w_("2.3", "deewar", 0, 1.6), {"side": "l"})], look=(-.8, 0), grade=None, dim=.95, flip_l=True, seed=1)
again(w_("2.3", "baaqi"), tighter(SH[-1]["cam"]))
ots(a_("2.4"), "bg_neeche_din", "gulzar", 430, "faraz", 1150, items=[("head_tilt", a_("2.4", 1), None, {"ang": -3})], look=(.8, 0), grade=None, dim=.95, seed=3)
again(w_("2.4", "tumhare"), fc(430, FY, FH, 2.4))
solo(a_("2.5"), "bg_neeche_din", "faraz", 860, items=[("head_tilt", a_("2.5"), None, {"ang": 5})], look=(-.7, 0), grade=None, dim=.95, seed=1)
solo(a_("2.6"), "bg_neeche_din", "gulzar", 430, items=[], look=(.5, .2), grade=None, dim=.92, z=2.7, seed=3)
shot(e_("2.6", .1), "bg_neeche_din", cam(1.25, 1.3, .62, .55), [K_(lambda t: "gulzar_sheet_1", 880, 760, 520, rot=0)], [], None, .95)
shot(a_("2.7"), "bg_khana", shk(push(1.1, 1.35, (.4, .48)), [w_("2.7", "teesri"), w_("2.7", "khana")], .5), [], [FXmotes], None, .9)
shot(w_("2.7", "andar"), "bg_neeche_din", shk(cam(1.6, 1.8, .5, .82), [CUE["k0"]], .4), [
    K_("putla_chhota", 700, 735, 170, shadow=.4), P_("faraz", 470, 790, 470, items=[("look_at", w_("2.7", "andar"), None, {"x": .6, "y": .8})], look=(.6, .8), nerv=.6, seed=1)], [], None, .9)
shot(a_("2.8"), "bg_neeche_din", push(1.6, 2.1, (.5, .62)), [K_("putla_chhota", 688, 600, 330, shadow=.4)], [], "night", .55)
again(w_("2.8", "munh"), push(2.4, 2.8, (.5, .55)))
shot(a_("2.9"), "bg_neeche_din", cam(1.3, 1.36, .5, .7), [K_("faraz_sheet_1", 560, 745, 400), K_("putla_chhota", 820, 738, 120, shadow=.4)], [], None, .9)
shot(w_("2.9", "karamat"), "bg_neeche_din", push(1.9, 2.0, (.5, .6)), [K_("putla_chhota", 688, 640, 380, shadow=0),
    write([("Karamat", 600, 520, w_("2.9", "karamat"), (230, 230, 240), 0), ("Shamim", 780, 545, w_("2.9", "shamim"), (230, 230, 240), 0),
           ("Faraz", 610, 575, w_("2.9", "faraz"), (230, 230, 240), 0), ("Hina", 770, 600, w_("2.9", "hina"), (230, 230, 240), 0)], 22)], [], "night", .7)
shot(a_("2.10"), "bg_neeche_din", cam(1.35, 1.4, .25, .55), [
    lambda f, M, t: cutout(f, M, "hina_sheet_6", 260 - 40 * ss(w_("2.10", "naam"), w_("2.10", "peeche"), t), 760, 480)], [], None, .92)
solo(a_("2.11"), "bg_neeche_din", "ammi", 470, items=[("tremble", a_("2.11"), None, {"amp": .5})], look=(.6, .3), grade=None, dim=.92, mood="fear", nerv=.9, seed=2, z=2.3)
ots(a_("2.12"), "bg_neeche_din", "gulzar", 430, "ammi", 1150, items=[("gesture_talk", a_("2.12"), e_("2.12"), {"side": "r", "beats": [w_("2.12", "chhedna"), w_("2.12", "rehne")], "amp": .6})], look=(.8, 0), grade=None, dim=.92, seed=3)
again(w_("2.12", "chuna"), fc(430, FY, FH, 2.3))
shot(a_("2.13"), "bg_neeche_din", push(2.2, 2.5, (.5, .6)), [K_("putla_chhota", 688, 640, 380, shadow=0),
    lambda f, M, t: cv2.circle(f, tuple(int(v) for v in C.to_screen(M, 718, 560)), int(9 * _scale(M)), (8, 8, 10), -1, cv2.LINE_AA) if t > a_("2.13", .6) else f,
    write([("Jameel", 720, 590, w_("2.13", "jameel"), (150, 150, 160), 0)], 18)], [], "night", .65)
solo(w_("2.13", "neeche"), "bg_neeche_din", "faraz", 860, items=[], look=(-.3, .5), grade=None, dim=.92, nerv=.6, seed=1)
solo(a_("2.14"), "bg_neeche_din", "ammi", 470, items=[("look_at", a_("2.14"), None, {"x": .6, "y": .4})], look=(.4, .4), grade=None, dim=.88, mood="sad", seed=2, z=2.5)
shot(a_("2.15"), "bg_neeche_din", push(1.9, 2.3, (.5, .5)), [K_("putla_tukda", 688, 640, 420, shadow=0),
    write([("Nazeer", 700, 400, w_("2.15", "nazeer"), (40, 40, 60), 1)], 24)], [], "night", .6)
ots(a_("2.16"), "bg_neeche_din", "faraz", 860, "ammi", 240, items=[("point", w_("2.16", "inaam"), w_("2.16", "inaam", 0, 2), {"side": "r"}), ("gesture_talk", w_("2.16", "ammi"), e_("2.16"), {"side": "l", "beats": [w_("2.16", "kaam")]})],
    look=(-.8, 0), grade=None, dim=.92, flip_l=True, seed=1)
again(w_("2.16", "zameen"), tighter(SH[-1]["cam"], 1.2, -.03))
solo(a_("2.17"), "bg_neeche_din", "gulzar", 430, items=[("freeze", a_("2.17"), None)], look=(.6, .5), grade=None, dim=.85, nerv=0, seed=3, z=2.6)
shot(w_("2.17", "jaise"), "bg_neeche_din", push(2.2, 2.4, (.5, .6)), [K_("putla_chhota", 688, 640, 380, shadow=0, rot=0),
    lambda f, M, t: cutout(f, M, "putla_close1", 688, 560, 280, alpha=.0 if t < w_("2.17", "dekh", 1) else .0, shadow=0)], [], "night", .55)

# ====== 3. PEHLI RAAT
TR += [(a_("3.1", -.5), "ink")]
ins(a_("3.1"), "cu_dibba", push(1.02, 1.15, (.5, .5)), grade=None, dim=.9)
shot(w_("3.1", "faraz"), "bg_upar_raat", cam(1.35, 1.42, .72, .55), [P_("faraz", 980, 800, 540, items=[("reach", w_("3.1", "almari"), None, {"side": "r", "amt": .5})], look=(.7, 0), seed=1)], [], None, .8)
ots(a_("3.2"), "bg_neeche_raat", "gulzar", 780, "faraz", 180, items=[("point", w_("3.2", "naam"), w_("3.2", "naam", 0, 1.8), {"side": "l", "ang": 70})], look=(-.8, 0), dim=lamp(3, .7), flip_l=False, seed=3)
again(w_("3.2", "pehle"), fc(780, FY, FH, 2.4))
ots(a_("3.3"), "bg_neeche_raat", "faraz", 420, "gulzar", 1200, items=[], look=(.8, 0), dim=lamp(3, .7), flip_l=True, seed=1)
solo(a_("3.4"), "bg_neeche_raat", "gulzar", 780, items=[("look_at", a_("3.4", .5), None, {"x": .7, "y": .1})], look=(.7, 0), dim=lamp(3, .62), seed=3, z=2.6)
shot(a_("3.5"), "bg_upar_raat", cam(1.4, 1.5, .25, .72), [K_("faraz_sheet_3", 330, 615, 120, shadow=0, light=(.7, .75, .85))], [FXmotes], "night", .5)
solo(w_("3.5", "srr"), "bg_upar_raat", "faraz", 640, items=[], look=(.9, -.1), z=2.8, nerv=.6, seed=1, extra=OPENEYE(w_("3.5", "srr")), dim=.5)
ins(w_("3.5", "jaise"), "bg_almari", push(1.05, 1.2, (.45, .5)), dim=lamp(4, .6))
shot(a_("3.6"), "bg_upar_raat", hh(cam(1.4, 1.5, .5, .72), .5), [K_("faraz_peeth", 880, 1060, 780, shadow=0, light=(.55, .6, .7))], [FXpool(640, 700, 230)], "night", .45)
ins(w_("3.6", "sui"), "cu_sui", push(1.05, 1.2), dim=.85)
ins(w_("3.6", "almari"), "bg_almari", hh(push(1.15, 1.4, (.5, .5)), .5), dim=lamp(4, .55))
solo(a_("3.7"), "bg_upar_raat", "faraz", 640, items=[("look_back", a_("3.7"), None, {"side": "l"})], z=2.6, nerv=.8, seed=1, dim=.5)
solo(a_("3.8"), "bg_upar_raat", "faraz", 640, items=[], look=(-.5, .2), z=2.8, nerv=.7, seed=1, extra=OPEN(w_("3.8", "munh"), 1.2), dim=.5)
shot(w_("3.8", "dabe"), "bg_seedhi_side", cam(1.15, 1.2, .3, .55), [walk_lat("faraz_walk", 470, 170, 470, 330, w_("3.8", "dabe"), 3.2, .22, y1=700, h1=380)], [], "night", lamp(1, .5))
ins(w_("3.8", "gulzar", 1), "sc_gulzar_sota", push(1.05, 1.18, (.4, .5)), dim=lamp(3, .6))
solo(a_("3.9"), "bg_neeche_raat", "faraz", 420, items=[("freeze", a_("3.9"), None)], look=(.5, .4), z=2.8, nerv=0, seed=1, dim=lamp(3, .55))
shot(a_("3.10"), "bg_charpai_neeche", shk(push(1.1, 1.3, (.55, .55)), [CUE["s1"]], 1.), [
    lambda f, M, t: cutout(f, M, "putla_haath", lerp(1500, 980, out_cubic((t - CUE["s1"] + .1) / .5)) if t > CUE["s1"] - .1 else 1500, 520, 420, rot=-75, shadow=0, light=(.6, .65, .75),
                           alpha=1 - ss(w_("3.10", "laut"), w_("3.10", "laut", 0, .8), t))],
    [FXspeed(CUE["s1"], 1.0)], "night", .55)
ins(w_("3.10", "gulzar"), "cu_kalai", push(1.1, 1.25, (.55, .5)), dim=.6)
ots(a_("3.11"), "bg_neeche_raat", "faraz", 420, "gulzar", 1200, items=[("point", a_("3.11"), None, {"side": "r", "ang": 60}), ("tremble", a_("3.11"), None, {"amp": .5})], look=(.6, .5), dim=lamp(3, .6), flip_l=True, seed=1)
shot(a_("3.12"), "bg_charpai_neeche", hh(push(1.15, 1.35, (.5, .62)), .4), [K_("putla_chhota_khara", 700, 600, 170, shadow=.5)], [FXpool(700, 600, 220)], "night", .45)
solo(a_("3.13"), "bg_neeche_raat", "gulzar", 780, items=[("look_at", a_("3.13"), None, {"x": .2, "y": .8})], look=(.1, .8), dim=lamp(3, .6), seed=3, z=2.6, nerv=.7)
ins(w_("3.13", "kalai"), "cu_kalai", push(1.15, 1.3, (.55, .5)), dim=.7)
again(w_("3.13", "isne", 1), fc(780, FY, FH, 2.9), after=SH[-2])

# ====== 4. SUBAH: Inaam, chhat, machine
TR += [(a_("4.1", -.5), "ink")]
shot(a_("4.1"), "bg_gali", cam(1.1, 1.15, .35, .62, .15), [walk_lat("faraz_walk", 300, 820, 752, 300, a_("4.1"), 4.2, stop="faraz_walk_1")], [], None, 1.)
ots(a_("4.2"), "bg_gali", "faraz", 700, "inaam", 1250, items=[("gesture_talk", a_("4.2", .5), e_("4.2"), {"side": "l", "beats": [w_("4.2", "naam"), w_("4.2", "badla")]})], look=(.8, 0), grade=None, flip_l=True, seed=1)
again(w_("4.2", "apne"), tighter(SH[-1]["cam"]))
INX, INY, INH = 660, 690, 470
def inaam_door(t0, items=(), look=(.3, 0), c=None, mood=None, extra=None):
    shot(t0, "bg_inaam_darwaza", c or cam(1.45, 1.52, .5, (INY - INH * .66) / BH), [P_("inaam", INX, INY, INH, items=items, look=look, seed=4, mood=mood, extra=extra), K_("faraz_peeth", 1080, 980, 760, shadow=0)], [], None, .95)
inaam_door(a_("4.3"), [("look_at", a_("4.3"), None, {"x": .3, "y": .6})])
solo(a_("4.4"), "bg_gali", "faraz", 700, items=[("point", a_("4.4"), None, {"side": "r"})], look=(.7, 0), grade=None, seed=1, mood=None)
inaam_door(a_("4.5"), [], look=(.2, .1), c=cam(2.2, 2.4, INX / BW, (INY - INH * .86) / BH))
ins(w_("4.5", "jis"), "bg_almari", push(1.05, 1.15), grade="sepia", dim=.9)
ins(a_("4.6"), "bg_inaam_darwaza", push(2.6, 2.8, (.75, .8)), acts=[K_("putla_tukda", 1000, 800, 300, shadow=0)], grade=None, dim=.95)
inaam_door(a_("4.7"), [("shake_head", a_("4.7"), w_("4.7", "nikla"), {"n": 2})])
again(w_("4.7", "apne"), cam(2.1, 2.2, INX / BW, (INY - INH * .86) / BH))
solo(a_("4.8"), "bg_gali", "faraz", 700, items=[("look_back", w_("4.8", "mud"), None, {"side": "r"})], grade=None, seed=1, nerv=.5)
ins(w_("4.8", "inaam"), "cu_inaam_khirki", push(1.05, 1.22, (.45, .45)), grade=None, dim=.85)
again(w_("4.8", "sui"), push(1.5, 1.65, (.42, .4)))
shot(a_("4.9"), "bg_chhat_din", cam(1.25, 1.35, .4, .5, .05), [K_("hina_sheet_1", 520, 650, 420)], [], None, 1.)
again(w_("4.9", "rassi"), cam(1.8, 1.95, .48, .4))
shot(w_("4.9", "jo"), "bg_chhat_din", cam(1.5, 1.6, .4, .5), [K_("hina_sheet_1", 520, 650, 420)], [], None, lambda t: 1 - .25 * ss(w_("4.9", "jo"), a_("4.10"), t))
shot(a_("4.10"), "bg_chhat_din", shk(cam(1.55, 1.75, .42, .45), [CUE["s2"]], 1.2), [
    K_("hina_sheet_7", 470, 650, 420),
    lambda f, M, t: cutout(f, M, "putla_haath", lerp(760, 610, out_cubic((t - CUE["s2"]) / .35)), 380, 260 * (1 + .6 * out_cubic((t - CUE["s2"]) / .3)), flip=True, rot=12, shadow=0, alpha=ss(CUE["s2"] - .1, CUE["s2"], t))],
    [FXspeed(CUE["s2"], 1.0)], None, .85)
shot(a_("4.11"), "bg_chhat_din", cam(1.2, 1.25, .45, .55), [K_("hina_sheet_2", 480, 690, 260), walk_lat("faraz_run", 1250, 760, 720, 420, a_("4.11", 1.5), 1.8, .1, stop="faraz_walk_1")], [], None, .95)
ots(a_("4.12"), "bg_chhat_din", "faraz", 760, None, 0, items=[("look_at", a_("4.12", .8), None, {"x": -.7, "y": -.3})], look=(-.6, .4), grade=None, seed=1, z=(1.5, 1.6))
solo(a_("4.13"), "bg_ammi_din", "ammi", 560, items=[("recoil", a_("4.13"), None, {"dist": 14}), ("tremble", a_("4.13", .5), None, {"amp": .5})], look=(-.7, .4), grade=None, mood="fear", nerv=.9, seed=2, z=2.2)
ins(w_("4.13", "machine"), "cu_sherwani", hh(push(1.05, 1.15), .3), grade=None)
ins(a_("4.14"), "cu_sherwani", push(1.2, 1.35, (.55, .55)), acts=[write([("Gulzar", 760, 470, w_("4.14", "gulzar"), (25, 20, 25), 0)], 46)], grade=None)
solo(a_("4.15"), "bg_ammi_din", "faraz", 860, items=[("freeze", w_("4.15", "band"), None), ("look_at", a_("4.15"), None, {"x": 0, "y": .9})], look=(0, .9), grade=None, dim=.9, nerv=0, seed=1)

# ====== 5. GULZAR KI MAUT
TR += [(a_("5.1", -.6), "lights_out", (W * .5, H * .3))]
shot(a_("5.1"), "bg_khana", cam(1.25, 1.35, .45, .6), [K_("gulzar_sheet_5", 560, 720, 330), walk_lat("faraz_walk", 1250, 980, 745, 470, a_("5.1", 1.5), 2.5, stop="faraz_walk_1")], [FXmotes], None, .8)
solo(a_("5.2"), "bg_khana", "faraz", 980, items=[("reach", a_("5.2"), None, {"side": "l", "amt": .8})], look=(-.8, .2), grade=None, dim=.8, nerv=.8, seed=1)
shot(a_("5.3"), "bg_khana", cam(1.6, 1.7, .4, .62), [K_("gulzar_sheet_5", 560, 720, 330)], [], None, .75)
ins(CUE["s3"] - .05, "sc_gulzar_sila", shk(push(1.15, 1.35, (.5, .45)), [CUE["s3"]], 1.2), fx=[FXblood(CUE["s3"] + .3, 560, 520, 3), FXspeed(CUE["s3"], 1.0)], grade=None, dim=.8)
again(w_("5.3", "aankhon"), push(1.7, 1.95, (.5, .38)))
solo(a_("5.4"), "bg_khana", "ammi", 300, items=[("scream", a_("5.4"), w_("5.4", "gali", 0, .4)), ("tremble", a_("5.4"), None, {"amp": .6})], look=(.7, .3), grade=None, mood="fear", nerv=1, seed=2, z=2.2)
shot(w_("5.4", "khane"), "bg_khana", push(1.4, 1.9, (.38, .44)), [K_("putla_sheet_6", 520, 470, 250, shadow=0, light=(.6, .6, .7))], [FXmotes], "night", .7)
shot(a_("5.5"), "bg_khana", push(2.2, 2.4, (.4, .5)), [K_("putla_tukda", 540, 520, 360, shadow=0), write([("Gulzar", 545, 440, w_("5.5", "gulzar"), (230, 230, 235), 0)], 24)], [], "night", .7)
solo(w_("5.5", "magar"), "bg_khana", "faraz", 980, items=[("tremble", w_("5.5", "magar"), None, {"amp": .4})], look=(-.6, .3), grade=None, dim=.78, nerv=.7, seed=1)
ots(a_("5.6"), "bg_khana", "faraz", 980, "ammi", 300, items=[("look_at", a_("5.6"), None, {"x": -.8})], look=(-.8, 0), grade=None, dim=.78, seed=1, flip_l=True)
again(w_("5.6", "jin"), tighter(SH[-1]["cam"], 1.25, .02))
ins(a_("5.7"), "cu_report", push(1.05, 1.18), grade=None, dim=.9)
TR += [(a_("5.8", -.5), "ink")]
ots(a_("5.8"), "bg_sehan", "ammi", 620, "faraz", 1180, items=[("cry", w_("5.8", "neend"), None)], look=(.8, 0), grade=None, dim=.82, mood="sad", seed=2)
ins(w_("5.8", "kalai"), "cu_kalai", push(1.1, 1.25), grade=None, dim=.8)
ots(a_("5.9"), "bg_sehan", "faraz", 900, "ammi", 260, items=[("nod", w_("5.9", "jala"), None, {"n": 1})], look=(-.8, 0), grade=None, dim=.82, seed=1, flip_l=True)
solo(a_("5.10"), "bg_sehan", "ammi", 620, items=[("shake_head", a_("5.10"), None, {"n": 2})], look=(.7, .1), grade=None, dim=.8, mood="fear", seed=2, z=2.4)
solo(a_("5.11"), "bg_sehan", "faraz", 900, items=[("look_at", a_("5.11"), None, {"x": .6, "y": .5})], look=(.5, .5), grade=None, dim=.78, seed=1, z=2.7)

# ====== 6. DOOSRI RAAT: sandooq, chhat
BLK += [(e_("5.11", .4), a_("6.1", -.1))]
ins(a_("6.1"), "cu_sandooq", push(1.02, 1.12), dim=lamp(5, .7))
shot(w_("6.1", "jaagta"), "bg_upar_raat", cam(1.35, 1.42, .45, .7), [K_("faraz_sheet_2", 640, 740, 430)], [FXmotes], "night", .5)
ins(a_("6.2"), "cu_sandooq", shk(push(1.12, 1.3), [w_("6.2", "dastak"), w_("6.2", "dastak") + .5, w_("6.2", "dastak") + 1.], .35), dim=lamp(5, .6))
solo(w_("6.2", "chup"), "bg_upar_raat", "faraz", 640, items=[], look=(.2, .2), z=2.6, nerv=.2, seed=1, extra=SHUT(w_("6.2", "aankh")), dim=.48)
solo(a_("6.3"), "bg_upar_raat", "faraz", 640, items=[], look=(-.3, 0), z=2.8, nerv=.6, seed=1, extra=OPENEYE(a_("6.3", .4)), dim=.48)
solo(a_("6.4"), "bg_upar_raat", "faraz", 640, items=[("look_at", w_("6.4", "chhat"), None, {"x": 0, "y": -1})], look=(0, -.9), z=2.4, nerv=.7, seed=1, dim=.46)
ins(w_("6.4", "chhat"), "bg_chhat_upar", push(1.05, 1.15, (.5, .55)), dim=lamp(6, .55))
shot(a_("6.5"), "bg_upar_raat", shk(cam(1.25, 1.4, .55, .5), [CUE["s4"]], 1.3), [
    P_("faraz", 430, 800, 560, items=[("freeze", a_("6.5"), None), ("tremble", a_("6.5", .5), None, {"amp": .5})], look=(.6, -.8), nerv=0, seed=1),
    lambda f, M, t: cutout(f, M, "putla_ulta", 990, lerp(-200, 560, out_cubic((t - CUE["s4"]) / .4)), 640, shadow=0, light=(.65, .7, .8))],
    [FXspeed(CUE["s4"], 1.2)], "night", .5)
again(w_("6.5", "peeth"), push(1.9, 2.1, (.7, .3)))
again(w_("6.5", "aankh"), push(2.6, 2.9, (.72, .32)))
ins(a_("6.6"), "cu_sandooq", push(1.25, 1.35, (.55, .6)), dim=.55)
shot(a_("6.7"), "bg_upar_raat", hh(push(2.2, 2.3, (.62, .3)), .4), [K_("putla_close1", 940, 560, 520, shadow=0, light=(.7, .75, .85))], [], "night", .5)
solo(a_("6.8"), "bg_upar_raat", "faraz", 560, items=[("scream", a_("6.8"), None)], look=(.5, -.5), z=2.4, nerv=1, seed=1, dim=.5)
shot(a_("6.9"), "bg_seedhi_side", hh(cam(1.15, 1.2, .3, .55), 1.2), [walk_lat("faraz_run", 470, 190, 470, 340, a_("6.9"), 1.9, .1, stop="faraz_sheet_5", y1=690, h1=380)], [], "night", lamp(1, .5))
again(w_("6.9", "gira"), cam(1.6, 1.7, .2, .7))
SH[-1]["acts"] = [K_("faraz_sheet_5", 230, 650, 150)]
solo(w_("6.9", "mud"), "bg_seedhi_side", "faraz", 860, items=[("look_back", w_("6.9", "mud"), None, {"side": "r"})], look=(.6, -.6), z=2.6, nerv=.8, seed=1, dim=lamp(1, .5))
ins(w_("6.9", "chhat"), "bg_chhat_upar", push(1.2, 1.32, (.5, .45)), acts=[hang_thread(690, 0, 360, w_("6.9", "chhat"))], dim=lamp(6, .55))
ins(a_("6.10"), "sc_ammi_hina", push(1.04, 1.14), dim=lamp(7, .75))
again(w_("6.10", "hum", 1), fc(560, FY, FH, 2.4))
SH[-1].update(bg="bg_ammi_raat", acts=[P_("ammi", 560, FY, FH, items=[("shake_head", w_("6.10", "hum", 1), None, {"n": 2})], look=(.6, 0), seed=2, mood="fear")], dim=lamp(7, .6), grade="night")

# ====== 7. SUI NIKAALI
TR += [(a_("7.1", -.5), "ink")]
ins(a_("7.1"), "cu_sandooq", push(1.0, 1.08), grade=None, dim=.9)
shot(w_("7.1", "putla"), "bg_upar_raat", cam(1.6, 1.7, .4, .72), [K_("putla_chhota", 480, 640, 120, shadow=.3), K_("faraz_peeth", 820, 1000, 760, shadow=0)], [], None, .9)
solo(a_("7.2"), "bg_upar_raat", "faraz", 640, items=[("nod", w_("7.2", "todna"), None, {"n": 1})], look=(.5, 0), grade=None, dim=.9, seed=1)
ins(a_("7.3"), "bg_chaukhat", lambda t, p: C.pan_reveal(p, 0, 1, 1.35, (.5, .35), (.5, .7)), acts=[K_("faraz_peeth", 1150, 1120, 860, shadow=0)], grade=None, dim=.9)
again(w_("7.3", "parchi"), push(1.8, 1.95, (.36, .5)))
solo(a_("7.4"), "bg_inaam_darwaza", "faraz", 1000, items=[("head_tilt", a_("7.4"), None, {"ang": 5})], look=(-.7, 0), grade=None, seed=1)
shot(a_("7.5"), "bg_gali", cam(1.1, 1.15, .55, .62, -.1), [walk_lat("faraz_walk", 820, 420, 752, 300, a_("7.5"), 2.6, stop="faraz_walk_1")], [], None, 1.)
solo(w_("7.5", "tareeqa"), "bg_gali", "faraz", 560, items=[("gesture_talk", w_("7.5", "tareeqa"), e_("7.5"), {"side": "r", "beats": [w_("7.5", "nikaal")]})], look=(.4, 0), grade=None, seed=1, z=2.1)
shot(a_("7.6"), "bg_ammi_din", cam(1.5, 1.55, .66, .72), [K_("ammi_sheet_3", 900, 580, 170)], [], None, .82)
ins(w_("7.6", "kalai"), "cu_kalai", push(1.1, 1.22), grade=None, dim=.82)
again(w_("7.6", "bilkul"), fc(560, FY, FH, 2.6))
SH[-1].update(bg="bg_ammi_din", acts=[P_("ammi", 560, FY, FH, items=[], look=(.3, .2), seed=2, mood="sad")], grade=None, dim=.82)
shot(a_("7.7"), "bg_upar_raat", shk(push(2.1, 2.25, (.5, .7)), [w_("7.7", "kaanpa")], .4), [
    lambda f, M, t: cutout(f, M, "putla_chhota", 688, 680, 360, rot=8 * twitch(w_("7.7", "kaanpa"), 2, 1.)(t), shadow=0),
    needle_line(700, 570, 840, 420, w_("7.7", "kheench"), w_("7.7", "kheench", 0, .8)),
    lambda f, M, t: cv2.circle(f, tuple(int(v) for v in C.to_screen(M, 702, 572 + 40 * ss(w_("7.7", "boond"), w_("7.7", "boond", 0, 1.5), t))), int(7 * _scale(M)), (5, 5, 8), -1, cv2.LINE_AA) if t > w_("7.7", "boond") else f],
    [], "night", .7)
solo(a_("7.8"), "bg_ammi_din", "faraz", 860, items=[("nod", a_("7.8"), None, {"n": 1})], look=(-.6, .2), grade=None, dim=.85, seed=1)
ins(a_("7.9"), "cu_sui_jeb", push(1.05, 1.18), grade=None, dim=.8)
solo(a_("7.10"), "bg_upar_raat", "faraz", 640, items=[], look=(-.6, 0), z=2.7, nerv=.6, seed=1, extra=OPENEYE(a_("7.10", .3)), dim=.42)
ins(CUE["s5"] - .05, "sc_putla_ammi", shk(push(1.05, 1.2, (.45, .5)), [CUE["s5"]], 1.1), fx=[FXspeed(CUE["s5"], 1.0)], dim=lamp(8, .7))
again(w_("7.11", "sila"), push(1.0, 1.1, (.4, .45)))
SH[-1].update(bg="sc_putla_ammi3")
again(w_("7.11", "taanke"), push(1.6, 1.8, (.55, .3)))
SH[-1].update(bg="sc_putla_ammi2")
shot(w_("7.11", "andar"), "bg_ammi_raat", hh(push(1.9, 2.05, (.62, .45)), .4), [K_("putla_close2", 840, 640, 520, shadow=0, light=(.85, .8, .75))], [], "night", lamp(8, .62))
shot(a_("7.12"), "bg_ammi_raat", hh(push(2.3, 2.5, (.62, .38)), .3), [K_("putla_close2", 840, 640, 520, shadow=0, light=(.85, .8, .75))], [], "night", lamp(8, .6))
solo(a_("7.13"), "bg_ammi_raat", "ammi", 560, items=[("freeze", a_("7.13"), None)], look=(0, -.6), z=2.8, nerv=0, seed=2, mood="fear",
     extra=lambda t: {"mouth": .35 * max(0, np.sin((t - w_("7.13", "honth")) * 5)) if t > w_("7.13", "honth") else 0}, dim=lamp(8, .58))
solo(a_("7.14"), "bg_ammi_raat", "faraz", 980, items=[("scream", a_("7.14"), None)], look=(-.7, .2), z=2.2, nerv=1, seed=1, dim=lamp(8, .6), c=hh(fc(980, FY, FH, 2.2), 1.))
shot(a_("7.15"), "bg_ammi_raat", shk(push(1.2, 1.3, (.6, .5)), [w_("7.15", "maari"), w_("7.15", "aag")], .8), [K_("faraz_sheet_7", 620, 760, 470)],
     [lambda f, t, M: LT.under_light(f, *C.to_screen(M, 1000, 520), 380 * _scale(M), .9 * ss(w_("7.15", "aag"), w_("7.15", "aag", 0, .4), t))], "night", lamp(8, .6))
shot(w_("7.15", "khidki"), "bg_gali_raat", hh(push(1.15, 1.3, (.5, .58)), .5), [
    K_("putla_jala", 700, 600, 230, shadow=0, light=(1.1, .9, .7)), lambda f, M, t: embers(f, M, t, w_("7.15", "khidki"), 700, 560)],
    [FXunder(700, 560, 400, .7)], "night", lamp(9, .8, .3))
again(w_("7.15", "raakh"), push(1.5, 1.6, (.5, .6)))

# ====== 8. JHOOTI JEET
BLK += [(e_("7.15", .3), a_("8.1", -.1))]
solo(a_("8.1"), "bg_ammi_din", "ammi", 560, items=[], look=(0, 0), grade=None, dim=.95, nerv=0, seed=2, z=2.3, extra=lambda t: {"eyes": 0.})          # neend: aankhen band (sheet wali tasveer mein aankhen khuli thin)
again(w_("8.1", "gali"), fc(560, FY, FH, 2.7))
solo(a_("8.2"), "bg_sehan", "faraz", 760, items=[("look_back", a_("8.2", .3), None, {"side": "l"})], look=(-.7, 0), grade=None, nerv=.8, seed=1, c=shk(fc(760, FY, FH, 2.4), [a_("8.2", .2)], .4))
shot(a_("8.3"), "bg_sehan", cam(1.45, 1.52, .4, .5), [K_("hina_sheet_5", 520, 780, 540), K_("faraz_peeth", 1120, 1060, 800, shadow=0)], [], None, 1.)
solo(a_("8.4"), "bg_sehan", "faraz", 760, items=[("nod", a_("8.4"), None, {"n": 1})], look=(-.6, 0), grade=None, seed=1)
shot(a_("8.5"), "bg_gali_raakh", cam(1.3, 1.36, .5, .66), [K_("faraz_sheet_1", 640, 700, 330)], [], None, .9)
ins(w_("8.5", "raakh", 1), "cu_raakh", push(1.05, 1.2), grade=None, dim=.85)
solo(a_("8.6"), "bg_gali_raakh", "faraz", 640, items=[("look_at", w_("8.6", "loha"), None, {"x": -.6, "y": -.4})], look=(-.5, -.3), grade=None, dim=.85, nerv=.6, seed=1)
shot(a_("8.7"), "bg_gali", shk(cam(1.1, 1.18, .5, .62), [CUE["k4"]], .4), [walk_lat("faraz_run", 300, 760, 752, 300, a_("8.7", .3), 2.2, .1, stop="faraz_run_1")], [], None, .9)

# ====== 9. HINA JAAL MEIN
BLK += [(e_("8.7", .3), a_("9.1", -.1))]
def hina_web(f, M, t, k=0.):
    r = 6 * np.sin(t * 1.3) if t > w_("9.4", "sar") and t < e_("9.4") else 0
    return cutout(f, M, "hina_sheet_8", 840, 330, 150, rot=8 + r, shadow=0, light=(.8, .85, .9))
shot(a_("9.1") - .05, "bg_hina_jaal", shk(push(1.05, 1.25, (.6, .4)), [CUE["s6"]], 1.1), [hina_web], [FXspeed(CUE["s6"], 1.0)], "sick", .75)
again(w_("9.1", "beech"), push(1.8, 1.95, (.6, .38)))
shot(a_("9.2"), "bg_hina_jaal", push(1.3, 1.45, (.55, .35)), [hina_web,
    lambda f, M, t: cutout(f, M, "putla_jala_crawl", lerp(300, 600, np.clip((t - a_("9.2")) / 8, 0, 1)), 150, 230, rot=180, shadow=0, light=(.8, .8, .85))], [], "sick", .7)
shot(w_("9.2", "neela"), "bg_hina_jaal", push(2.0, 2.2, (.5, .5)), [K_("putla_tukda", 688, 640, 420, shadow=0, light=(.5, .5, .55))], [], "sick", .6)
shot(a_("9.3"), "bg_hina_jaal", hh(push(2.4, 2.6, (.6, .42)), .3), [hina_web], [], "sick", .65)
shot(a_("9.4"), "bg_hina_jaal", push(2.6, 2.8, (.61, .42)), [hina_web], [], "sick", .65)
shot(a_("9.5"), "bg_hina_jaal", shk(cam(1.25, 1.3, .38, .6), [w_("9.5", "kat"), w_("9.5", "gira")], .7), [hina_web,
    lambda f, M, t: cutout(f, M, "faraz_sheet_6" if t < w_("9.5", "gira") else "faraz_sheet_8", 520, 620 if t < w_("9.5", "gira") else 720, 420 if t < w_("9.5", "gira") else 150)], [], "sick", .7)
ins(w_("9.5", "dibba"), "cu_dibba", shk(push(1.1, 1.2), [w_("9.5", "khul")], .5), dim=.7)

# ====== 10. KHAT + PALTA
ins(a_("10.1"), "cu_khat", push(1.02, 1.15), dim=lamp(10, .7))
TR += [(a_("10.2", -.5), "ink")]
shot(a_("10.2"), "bg_sepia", push(1.1, 1.2, (.42, .55)), [K_("dada_sepia", 520, 700, 470)], [FXmotes], "sepia", lamp(11, .85))
again(w_("10.2", "nazeer", 1), push(1.2, 1.3, (.6, .55)))
SH[-1]["acts"] = [lambda f, M, t: cutout(f, M, "nazeer_A", 800, 720, 520, alpha=.85 - .4 * ss(w_("10.2", "sookh"), w_("10.2", "sookh", 0, 2), t))]
again(w_("10.2", "magar"), push(1.25, 1.35, (.42, .55)))
SH[-1]["acts"] = [K_("dada_sepia", 520, 700, 470)]
ins(a_("10.3"), "bg_sepia", push(1.4, 1.5, (.5, .6)), acts=[K_("dada_haath", 688, 760, 600, shadow=0)], grade="sepia", dim=lamp(11, .85))
again(w_("10.3", "jameel"), push(1.6, 1.75, (.5, .55)))
SH[-1]["acts"] = [K_("putla_chhota", 688, 640, 380, shadow=0)]
ins(a_("10.4"), "cu_khat", push(1.3, 1.5, (.5, .5)), dim=lambda t: .75 - .2 * ss(e_("10.4"), a_("10.5"), t))
ins(a_("10.5"), "bg_neeche_din", push(2.4, 2.5, (.5, .6)), acts=[K_("putla_chhota", 688, 640, 380, shadow=0)], grade="night", dim=.6)
again(w_("10.5", "gulzar"), push(2.2, 2.3, (.4, .5)))
SH[-1].update(bg="bg_khana", acts=[K_("putla_tukda", 540, 520, 360, shadow=0)])
again(w_("10.5", "ammi"), push(1.05, 1.12))
SH[-1].update(bg="cu_sui_jeb", acts=[], grade=None, dim=.8)
ins(a_("10.6"), "cu_khat", push(1.15, 1.2), acts=[K_("putla_sil", 688, 900, 900, alpha=.0, shadow=0),
    lambda f, M, t: f * (1 - .55 * ss(a_("10.6", .3), a_("10.6", 1.3), t) * np.clip(np.linspace(1.4, -.2, W)[None, :, None], 0, 1))], dim=.7)
shot(w_("10.6", "putla") - .05, "bg_hina_jaal", shk(cam(1.35, 1.45, .45, .5), [CUE["s7"]], 1.), [
    lambda f, M, t: cutout(f, M, "putla_jala", 720, 800, 720 * (1 + .1 * out_cubic((t - CUE["s7"]) / .4)), alpha=.92, shadow=0, light=(.7, .7, .75)),
    P_("faraz", 600, 820, 560, items=[("freeze", a_("10.6"), None)], look=(-.4, .2), nerv=0, seed=1)],
    [FXspeed(CUE["s7"], 1.0)], "sick", .6)
again(w_("10.6", "suiyon"), push(1.9, 2.1, (.5, .25)))
shot(a_("10.7"), "bg_hina_jaal", shk(cam(1.35, 1.45, .4, .7), [w_("10.7", "utar")], .7), [K_("faraz_sheet_5", 450, 730, 150), needle_line(620, 560, 640, 720, w_("10.7", "suiyan"), w_("10.7", "utar"))], [], "sick", .65)
ins(w_("10.7", "muthi"), "cu_khat", push(1.6, 1.8, (.5, .7)), dim=.75)

# ====== 11. MUQABLA + KHATMA
solo(a_("11.1"), "bg_hina_jaal", "faraz", 600, items=[("look_at", a_("11.1"), None, {"x": .5, "y": -.6})], look=(.4, -.6), grade="sick", dim=.65, nerv=.6, seed=1)
shot(a_("11.2"), "bg_hina_jaal", cam(1.3, 1.35, .25, .55), [K_("inaam_sheet_2", 200, 740, 470)], [FXunder(250, 560, 300, .5)], "sick", .7)
shot(a_("11.3"), "bg_hina_jaal", push(1.6, 1.7, (.6, .35)), [K_("putla_jala", 760, 640, 560, shadow=0, light=(.7, .7, .75))], [], "sick", .6)
solo(a_("11.4"), "bg_hina_jaal", "inaam", 260, items=[("freeze", a_("11.4"), None)], look=(.5, -.4), grade="sick", dim=.68, nerv=0, seed=4, z=2.6)
solo(a_("11.5"), "bg_hina_jaal", "inaam", 260, items=[], look=(.5, -.4), grade="sick", dim=.68, nerv=0, seed=4, z=3.0,
     extra=lambda t: {"mouth": .3 * max(0, np.sin((t - w_("11.5", "honth")) * 6)) if t > w_("11.5", "honth") else 0})
solo(a_("11.6"), "bg_hina_jaal", "faraz", 600, items=[("point", a_("11.6"), None, {"side": "l"})], look=(-.8, 0), grade="sick", dim=.68, nerv=1, seed=1, z=2.1)
ins(CUE["s8"] - .05, "sc_putla_inaam", shk(push(1.05, 1.2, (.4, .5)), [CUE["s8"]], 1.2), fx=[FXblood(CUE["s8"] + .5, 520, 300, 3), FXspeed(CUE["s8"], 1.0)], grade="sick", dim=.75)
again(w_("11.7", "lalten"), push(1.5, 1.65, (.75, .6)))
shot(a_("11.8"), "bg_hina_jaal", cam(1.4, 1.5, .5, .4), [K_("faraz_sheet_6", 620, 520, 420), hina_web], [], "sick", .65)
ins(w_("11.8", "sui"), "cu_sui_jeb", push(1.1, 1.2), grade=None, dim=.75)
solo(a_("11.9"), "bg_hina_jaal", "faraz", 600, items=[], look=(0, 0), grade="sick", dim=.6, nerv=.2, seed=1, z=2.8, extra=SHUT(a_("11.9", .2)))
solo(a_("11.10"), "bg_hina_jaal", "faraz", 600, items=[], look=(0, 0), grade="sick", dim=.6, nerv=0, seed=1, z=3.1, mood="angry", extra=lambda t: {"eyes": 0.})
shot(a_("11.11"), "bg_hina_jaal", shk(cam(1.6, 1.8, .5, .42), [CUE["s9"]], 1.3), [
    P_("faraz", 560, 820, 560, items=[("freeze", a_("11.11"), None)], look=(.8, 0), nerv=0, seed=1, mood="fear"),
    lambda f, M, t: cutout(f, M, "putla_close2", lerp(1250, 900, out_cubic((t - CUE["s9"]) / .3)), 700, 520 * (1 + .25 * out_cubic((t - CUE["s9"]) / .3)), flip=True, shadow=0, light=(.75, .75, .8), alpha=ss(CUE["s9"] - .15, CUE["s9"], t))],
    [FXspeed(CUE["s9"], 1.1)], "sick", .6)
shot(a_("11.12"), "bg_hina_jaal", shk(push(2.2, 2.45, (.5, .5)), [CUE["sa"]], 1.2), [K_("putla_tukda", 688, 640, 420, shadow=0, light=(.6, .6, .65)),
    needle_line(760, 360, 700, 450, a_("11.12", .2), w_("11.12", "gaad", 0, .3))], [FXblood(CUE["sa"], 700, 450, 4), FXspeed(CUE["sa"], 1.0)], "sick", .65)
shot(a_("11.13"), "bg_hina_jaal", push(1.6, 1.62, (.6, .4)), [K_("putla_jala", 760, 640, 560, shadow=0, light=(.65, .65, .7))], [], "sick", .55)
ins(a_("11.14"), "cu_lau", push(1.05, 1.15), dim=lamp(12, .8))
solo(a_("11.15"), "bg_hina_jaal", "faraz", 600, items=[], look=(.6, .2), grade="sick", dim=.62, seed=1, z=2.7, mood="angry", fx=[FXunder(640, 420, 260, .5)])
ins(a_("11.16"), "cu_lau", push(1.2, 1.35, (.4, .5)), dim=lamp(12, .85))
shot(a_("11.17"), "bg_hina_jaal", push(1.5, 1.6, (.55, .4)), [
    lambda f, M, t: cutout(f, M, "putla_jala", 760, 640, 560, shadow=0, light=(.7, .65, .6), alpha=1 - ss(w_("11.17", "kapra"), w_("11.17", "kapra", 0, 1.5), t)),
    lambda f, M, t: cutout(f, M, "putla_khatam", 760, 660, 540, shadow=0, alpha=ss(w_("11.17", "kapra"), w_("11.17", "kapra", 0, 1.), t) * (1 - ss(w_("11.17", "aankhein"), e_("11.17"), t))),
    lambda f, M, t: embers(f, M, t, w_("11.17", "dhaage"), 760, 500, 60)], [FXmotes], "sick", .6)
TR += [(a_("11.18", -.4), "ink")]
shot(a_("11.18"), "bg_hina_subah", cam(1.35, 1.42, .45, .55), [K_("hina_khara", 560, 790, 500), P_("faraz", 760, 820, 560, items=[], look=(-.7, 0), seed=1)], [FXmotes], None, .95)

# ====== 12. ANJAAM
TR += [(a_("12.1", -.5), "ink")]
inaam_door(a_("12.1"), [("look_at", a_("12.1"), None, {"x": .5, "y": -.2})])
again(w_("12.1", "abba"), cam(2.2, 2.3, INX / BW, (INY - INH * .86) / BH))
inaam_door(a_("12.2"), [("nod", w_("12.2", "sar"), None, {"n": 1, "amp": 1.4})], look=(.4, .3))
SH[-1]["acts"].append(K_("inaam_sheet_6", 0, 0, 1, alpha=0))
ots(a_("12.3"), "bg_ammi_din", "ammi", 560, "faraz", 1180, items=[], look=(.8, 0), grade=None, dim=.9, mood="sad", seed=2)
again(w_("12.3", "naam"), fc(560, FY, FH, 2.5))
shot(a_("12.4"), "bg_faraz_raat", push(1.3, 1.4, (.5, .55)), [K_("faraz_hatheli", 680, 860, 640, shadow=0)], [], "night", .7)
solo(w_("12.4", "raat"), "bg_faraz_raat", "faraz", 700, items=[("look_back", w_("12.4", "mud"), None, {"side": "r"})], look=(.6, 0), dim=.6, seed=1)
shot(a_("12.5"), "bg_faraz_raat", push(1.0, 1.05), [write([("PUTLA", 688, 380, a_("12.5", .3), (40, 40, 200), 0)], 90, "C:/Windows/Fonts/segoeuib.ttf")], [], "night", lambda t: .25 * (1 - ss(a_("12.5"), a_("12.5", 1), t)) + .02)

# ---- lamba shot (>4.8s) khud toto: har ~2.6s par doosra zaviya
_S = sorted(SH, key=lambda s: s["t"]); _ends = [s["t"] for s in _S[1:]] + [D["dur"]]
for s, e in zip(_S, _ends):
    if e - s["t"] > 4.8:
        n = int((e - s["t"]) / 2.6); base = s["cam"]
        for k in range(1, n + 1):
            q = dict(s); q["t"] = s["t"] + k * (e - s["t"]) / (n + 1); q["cam"] = tighter(base, 1.25 if k % 2 else 1.0, .05 if k % 2 else -.05) if callable(base) else base; SH.append(q)
