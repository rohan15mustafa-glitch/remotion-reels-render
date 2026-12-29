# Ek Zyada: shot list (anim.py exec karta hai). Manzar px 1376x768. Har shot mein koi zinda (palak/nazar/baat/harkat) ya cheez hilti (paani, boond, dhund, roshni).
P_ = lambda *a, **k: (lambda f, M, t: pup(f, M, *a[:1], t, *a[1:], **k))
def _v(q, t): return q(t) if callable(q) else q
K_ = lambda n, *a, **k: (lambda f, M, t: cutout(f, M, _v(n, t), *[_v(q, t) for q in a], **{kk: _v(vv, t) for kk, vv in k.items()}))
def push(z0, z1, c=(.5, .45)): return lambda t, p: C.push_in(p, 0, 1, z0, z1, c)
def pull(z0, z1, c=(.5, .45)): return lambda t, p: C.pull_back(p, 0, 1, z0, z1, c)
def drift(z, c0, c1): return lambda t, p: C.drift(p, 0, 1, z, c0, c1)
def zf(face, z): return lambda t, p: C.push_in(p, 0, 1, max(1., z * .86), z, face)      # chehre par dheema push (1 se shuru nahi: zoom pump MANA)
def pan(z, c0, c1): return lambda t, p: C.pan_reveal(p, 0, 1, z, c0, c1)
def hh(cam, amt=1.): return lambda t, p: C.handheld(cam(t, p), t, amt)
def shk(cam, hits, amp=1.): return lambda t, p: C.shake(cam(t, p), t, hits, amp)
def tube(seed=0, bad=.5, lo=.55): return lambda t: lo + (1 - lo) * LT.tube_flicker(t, seed, bad)
FXfog = lambda f, t, M: FX.fog_layer(f, t, .2, .7, 16)
FXfogw = lambda f, t, M: FX.fog_layer(f, t, .3, .55, 10, (150, 150, 150))
FXmotes = lambda f, t, M: FX.motes(f, t, 30, 3, .3)
def FXbreath(x, y): return lambda f, t, M: FX.breath_vapor(f, t, *C.to_screen(M, x, y), 3.0, .3)
def FXspeed(t0, dur=1.1): return lambda f, t, M: FX.speed_lines(f, t, .8 * (1 - ss(t0 + dur * .5, t0 + dur, t)), int(t0)) if t0 <= t < t0 + dur else f
def FXblood(t0, x, y, n=3): return lambda f, t, M: FX.blood_drip(f, t, t0, *C.to_screen(M, x, y), n) if t >= t0 else f
def FXunder(x, y, a=.75): return lambda f, t, M: LT.under_light(f, *C.to_screen(M, x, y), 320, a)
def FXpool(x, y, r=300, a=.75): return lambda f, t, M: LT.pool(f, *C.to_screen(M, x, y), r, (90, 170, 255), .7, a)
def again(t, cam, after=None):
    q = dict(SH[-1] if after is None else after); q['t'] = t; q['cam'] = cam; SH.append(q)
# --- cheezen jo khud hilti hain (khaali manzar mein bhi zindagi)
def drops(x, y, per=1.1, n=1):
    """geeli boond tapakti (seat/chhat se farsh tak)"""
    def a(f, M, t):
        for k in range(n):
            q = ((t + k * .37) % per) / per; X_, Y_ = C.to_screen(M, x + k * 30, y + q * 90); r = max(2, int(5 * _scale(M)))
            cv2.ellipse(f, (int(X_), int(Y_)), (r, int(r * 1.6)), 0, 0, 360, (150, 150, 140), -1, cv2.LINE_AA)
        return f
    return a
def ripple(x, y, w=160, per=2.2, a=.5):
    """paani par gol lehrein"""
    def g(f, M, t):
        for k in range(3):
            q = ((t + k * per / 3) % per) / per; X_, Y_ = C.to_screen(M, x, y); s = _scale(M)
            cv2.ellipse(f, (int(X_), int(Y_)), (int(w * q * s), int(w * q * s * .28)), 0, 0, 360, (200, 200, 190), 2, cv2.LINE_AA)
        return f
    return g
def water_shimmer(y0=.45):
    """paani ki sateh par halki chamak (jheel zinda lage)"""
    def g(f, t, M):
        h0 = int(H * y0); n = (np.sin(np.arange(W, dtype=np.float32)[None, :] * .035 + t * 1.7 + np.arange(H - h0, dtype=np.float32)[:, None] * .21) > .93).astype(np.float32)
        f[h0:] += n[..., None] * 14; return f
    return g
def card_swing(x, y):
    """sheeshe par latka card dheere ghoomta"""
    def a(f, M, t):
        X_, Y_ = C.to_screen(M, x, y); s = _scale(M); ang = 6 * np.sin(t * 1.4)
        o = f.copy(); R = cv2.getRotationMatrix2D((X_, Y_ - 260 * s), ang, 1.); return cv2.warpAffine(o, R, (W, H), borderMode=cv2.BORDER_REFLECT)
    return a
def jump(n, t0, x, y, h0, h1, flip=False, dur=.25, out=None, alpha=1.):
    """bhoot ka chehra 0.25s mein bara (jhatka)"""
    def a(f, M, t):
        if t < t0 or (out and t > out): return f
        k = out_cubic(min(1, (t - t0) / dur)); return cutout(f, M, n, x, y, lerp(h0, h1, k), flip=flip, shadow=0, alpha=alpha)
    return a
def rise(n, t0, t1, x, y, h, dy=70, a0=0., a1=.95, flip=False, clip=None):
    """dheere ubharna (alpha + upar khiskna)"""
    def a(f, M, t):
        k = ss(t0, t1, t)
        if k <= 0: return f
        return cutout(f, M, n, x, y - dy * k, h, flip=flip, shadow=0, alpha=lerp(a0, a1, k), clip=clip)
    return a
def tally(f, M, t, t0, x, y, n=5, s=60, col=(30, 30, 30), per=.25):
    """ginti ki lakeerein ||||/ khudti hui"""
    for k in range(n):
        if t < t0 + k * per: break
        X_, Y_ = C.to_screen(M, x + k * s * .35, y); sc = _scale(M)
        if k < 4: cv2.line(f, (int(X_), int(Y_ - s * sc / 2)), (int(X_), int(Y_ + s * sc / 2)), col, max(2, int(6 * sc)), cv2.LINE_AA)
        else:
            X0, _ = C.to_screen(M, x - s * .2, y); cv2.line(f, (int(X0), int(Y_ + s * sc * .4)), (int(X_), int(Y_ - s * sc * .4)), col, max(2, int(6 * sc)), cv2.LINE_AA)
    return f
def title(f, M, t):
    f[:] = 6
    u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
    F = ImageFont.truetype(FONT, 120); d.text((W / 2, H / 2 - 30), "EK ZYADA", font=F, fill=(225, 220, 205), anchor="mm")
    o = np.array(u)[..., ::-1].astype(np.float32)
    return tally(o, np.float64([[1, 0, 0], [0, 1, 0]]), t, a_("0.5"), W / 2 - 60, H / 2 + 95, 5, 70, (40, 40, 170), .14)
def reg(rows, circ=None, sig=None):
    """register par likhai (ek ek line), circ=(t, x, y, rx) laal gol; sig=(t, text, x, y) dastakhat"""
    def a(f, M, t):
        u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
        try: F = ImageFont.truetype("C:/Windows/Fonts/segoepr.ttf" if os.name == "nt" else FONT, int(40 * _scale(M)))
        except Exception: F = ImageFont.truetype(FONT, int(40 * _scale(M)))
        for t0, s, x, y in rows:
            if t < t0: continue
            X_, Y_ = C.to_screen(M, x, y); d.text((X_, Y_), s, font=F, fill=(30, 22, 20))
        if sig and t >= sig[0]:
            X_, Y_ = C.to_screen(M, sig[2], sig[3]); F2 = F.font_variant(size=int(F.size * 1.25)); bb = d.textbbox((X_, Y_), sig[1], font=F2)
            d.rectangle((bb[0] - 12, bb[1] - 8, bb[2] + 12, bb[3] + 8), fill=(214, 200, 168)); d.text((X_, Y_), sig[1], font=F2, fill=(30, 25, 110))      # dastakhat saaf parhe jaayen (palta)
        o = np.array(u)[..., ::-1].astype(np.float32)
        if circ and t >= circ[0]:
            X_, Y_ = C.to_screen(M, circ[1], circ[2]); r = int(circ[3] * _scale(M)); p = min(1, (t - circ[0]) / .5)
            cv2.ellipse(o, (int(X_), int(Y_)), (r, int(r * .38)), -4, 0, 360 * p, (30, 30, 200), 4, cv2.LINE_AA)
        return o
    return a

# kathputli ki jagahen (bus ki aisle: waist-up, pair frame se neeche)
def ZOYA(x=688, y=1180, h=1100, **k): return P_("ez_zoya", x, y, h, seed=1, **k)
def SUNNY(x=688, y=1170, h=1080, **k): return P_("ez_sunny", x, y, h, seed=2, **k)
def BARKAT(x=688, y=1160, h=1060, **k): return P_("ez_barkat", x, y, h, seed=3, **k)
FACE = (.5, .34)
GVP, GNEAR = (688, 430), (688, 780)        # jheel ki gehrai: kinare se paani ke andar (bg_jheel_gehrai)
def gpath(s_, spread=0.): return BG.depth_point(GVP, GNEAR, s_, spread)
BUS = "bg_bus_raat"; BUSD = "bg_bus_din"
TR, BLK = [], []

# ====== 0. JHALAK (bus andar raat: ungli se ginti, 41)
shot(0, "sc_ginti", push(1.15, 1.3, (.5, .45)), [drops(560, 300, 1.3)], [FXmotes], "night", .55)
again(w_("0.1", "ungli"), push(1.5, 1.7, (.55, .38)))
shot(w_("0.1", "ek", 1), BUS, push(1.0, 1.08, (.5, .45)), [ZOYA(items=[("point", w_("0.1", "ek", 1), None, {"side": "r", "ang": 100})], look=(.3, -.2), nerv=.6, mood="fear")], [FXmotes], "night", tube(1, .4))
shot(a_("0.2"), BUS, zf(FACE, 1.6), [ZOYA(items=[("freeze", a_("0.2", 1.5), None)], look=(.1, 0), nerv=.8, mood="fear")], [FXmotes], "night", tube(1, .5))
shot(a_("0.3"), "kh_jhalak", push(1.1, 1.22, (.4, .45)), [drops(900, 200, .9)], [FXmotes], "night", .8)
again(w_("0.3", "aur"), zf((.42, .38), 1.6))
shot(e_("0.3", .1), BUS, zf(FACE, 1.9), [ZOYA(items=[("tremble", e_("0.3"), None, {"amp": .6})], look=(.6, 0), nerv=1., mood="fear"),
                                          jump("gulnaz_close2", a_("0.4"), 1000, 900, 300, 900, flip=True)], [FXspeed(a_("0.4"))], "night", .6)
shot(a_("0.5") - .1, "bg_bus_andhera", (1, .5, .5, 0), [lambda f, M, t: title(f, M, t)], [], None, 1.)
TR += [(e_("0.5", .2), "ink")]

# ====== 1. COLLEGE GATE, SUBAH
shot(a_("1.1"), "bg_gate", drift(1.05, (.45, .5), (.55, .5)), [K_(lambda t: cyc("sunny_walk", 4, .15, t), lambda t: lerp(300, 600, np.clip((t - a_("1.1")) / 4, 0, 1)), 730, 300)], [FXmotes], None, 1.)
again(w_("1.1", "list"), push(1.2, 1.3, (.7, .58)))
shot(a_("1.2"), "bg_gate", push(1.0, 1.05, (.42, .55)), [P_("ez_zoya", 430, 760, 520, look=(.4, .1), seed=1, mood="smile")], [FXmotes], None, 1.)
shot(w_("1.2", "kaan"), "bg_gate", zf((.31, .35), 2.4), [P_("ez_zoya", 430, 760, 520, look=(.2, .1), seed=1, mood="smile")], [FXmotes], None, 1.)
# 1.3 Sunny OTS (Zoya ki peeth)
shot(a_("1.3"), "bg_gate", push(1.5, 1.56, (.5, .5)), [P_("ez_sunny", 760, 860, 640, items=[("gesture_talk", a_("1.3"), e_("1.3"), {"side": "r", "beats": [w_("1.3", "haazri"), w_("1.3", "picnic")]})], look=(-.8, 0), seed=2, mood="smile"),
                                                         K_("zoya_peeth", 430, 1000, 760)], [], None, 1.)
shot(a_("1.4"), "bg_gate", push(1.5, 1.56, (.5, .5)), [P_("ez_zoya", 620, 860, 640, items=[("point", w_("1.4", "naam"), e_("1.4"), {"side": "r", "ang": 80})], look=(.8, 0), seed=1, mood="smile"),
                                                         K_("sunny_peeth", 1000, 1020, 780)], [], None, 1.)
shot(a_("1.5"), "bg_gate", push(1.15, 1.25, (.66, .55)), [P_("ez_barkat", 860, 750, 470, look=(-.6, 0), seed=3, mood="neutral")], [FXmotes], None, 1.)
again(w_("1.5", "tees"), zf((.62, .38), 2.2))
shot(a_("1.6"), "bg_gate", push(1.5, 1.56, (.5, .5)), [P_("ez_barkat", 640, 860, 650, items=[("gesture_talk", a_("1.6"), e_("1.6"), {"side": "r", "beats": [w_("1.6", "naam"), w_("1.6", "ginna")]})], look=(.7, 0), seed=3, mood="neutral"),
                                                         K_("zoya_peeth", 1040, 1000, 760)], [], None, .95)
shot(a_("1.7"), "bg_gate", push(1.5, 1.56, (.5, .5)), [P_("ez_zoya", 700, 860, 640, items=[("head_tilt", a_("1.7"), None, {"ang": 4})], look=(-.8, 0), seed=1, mood="neutral"),
                                                         K_("barkat_peeth", 330, 1010, 780)], [], None, 1.)
shot(a_("1.8"), "bg_gate", zf((.47, .3), 2.0), [P_("ez_barkat", 640, 860, 650, items=[("shake_head", w_("1.8", "aur"), None, {"n": 2}), ("shake_head", w_("1.8", "koi", 1), None, {"n": 2})], look=(.5, .05), nerv=.4, seed=3, mood="fear")], [], None, lambda t: 1 - .25 * ss(a_("1.8"), e_("1.8"), t))
again(w_("1.8", "aur"), zf((.47, .3), 2.6))
shot(a_("1.9"), "sc_hansi", push(1.05, 1.15, (.55, .5)), [drops(1200, 40, 99)], [FXmotes], None, 1.)
shot(a_("1.10"), BUSD, push(1.0, 1.05, (.5, .45)), [SUNNY(items=[("hand_raise", a_("1.10"), w_("1.10", "waise"), {"side": "r", "ang": 115}), ("look_at", w_("1.10", "zoya"), None, {"x": -1})], look=(-.4, 0), mood="smile")], [FXmotes], None, 1.)
again(w_("1.10", "kal"), zf(FACE, 1.6))
shot(a_("1.11"), "sc_driver", push(1.15, 1.3, (.62, .4)), [], [FXmotes], None, 1.)
shot(w_("1.11", "sheeshe"), "sc_driver", zf((.66, .3), 2.2), [], [FXmotes], None, .9)
shot(w_("1.11", "aur"), "bg_ghat_din", drift(1.05, (.4, .5), (.6, .5)), [], [FXfogw], None, 1.)
BLK += [(e_("1.11", .15), e_("1.11", .6))]

# ====== 2. BUS ANDAR DIN: Ammi ka phone, khaai, card
shot(a_("2.1"), "sc_phone", push(1.05, 1.15, (.4, .5)), [], [FXmotes], None, 1.)
again(w_("2.1", "ammi", 1), zf((.32, .4), 1.8))
shot(a_("2.2"), BUSD, zf(FACE, 1.5), [ZOYA(look=(.2, .2), nerv=.5, mood="neutral")], [FXmotes], None, 1.)
again(w_("2.2", "jheel"), zf(FACE, 2.0))
shot(w_("2.2", "aur"), BUSD, zf(FACE, 2.3), [ZOYA(items=[("freeze", w_("2.2", "aur"), None)], look=(0, .1), nerv=.7, mood="fear")], [FXmotes], None, .95)
shot(a_("2.3"), BUSD, push(1.2, 1.28, (.5, .4)), [ZOYA(look=(.4, .3), nerv=.6, mood="fear")], [FXmotes], None, 1.)
shot(a_("2.4"), "bg_khaai_pov", pan(1.25, (.5, .35), (.5, .65)), [], [FXfogw], None, 1.)
again(w_("2.4", "zoya"), push(1.2, 1.35, (.48, .62)))
shot(w_("2.4", "paani"), BUSD, zf(FACE, 1.9), [ZOYA(items=[("tremble", w_("2.4", "paani"), None, {"amp": .3})], look=(-.7, .3), nerv=.8, mood="fear")], [FXmotes], None, .95)
shot(a_("2.5"), "cu_card", push(1.05, 1.15, (.6, .45)), [card_swing(1200, 600)], [], None, 1.)
shot(w_("2.5", "saal"), BUSD, zf(FACE, 1.6), [SUNNY(look=(.4, -.4), nerv=.4, mood="neutral")], [FXmotes], None, 1.)
shot(w_("2.5", "tasveer"), "cu_card", zf((.73, .45), 2.2), [card_swing(1200, 600)], [], None, 1.)
shot(a_("2.6"), BUSD, push(1.0, 1.05, (.5, .45)), [SUNNY(items=[("point", a_("2.6"), e_("2.6"), {"side": "r", "ang": 85})], look=(.6, -.1), mood="neutral")], [], None, 1.)
shot(a_("2.7"), "sc_driver", zf((.66, .32), 1.6), [], [FXmotes], None, .95)
BLK += [(e_("2.7", .2), a_("3.1"))]

# ====== 3. NEELKUND, DIN
JS = [{"poly": [[0, 0], [1376, 0], [1376, 260], [0, 260]], "amp": 2.5, "rate": .5}]
shot(a_("3.1"), "bg_jheel_din", drift(1.05, (.42, .5), (.58, .5)), [ripple(500, 560, 120)], [water_shimmer(.5)], None, 1., sway=JS)
again(w_("3.1", "kinare"), push(1.3, 1.45, (.6, .7)))
shot(a_("3.2"), "bg_kinara_din", push(1.0, 1.06, (.4, .55)), [P_("ez_zoya", 430, 770, 520, look=(.3, .2), seed=1, mood="smile"), K_("sunny_s_2", 1020, 620, 300)], [water_shimmer(.5)], None, 1., sway=JS)
again(w_("3.2", "zoya"), zf((.31, .36), 2.2))
shot(a_("3.3"), "bg_kinara_din", zf((.31, .36), 2.0), [P_("ez_zoya", 430, 770, 520, look=(.5, 0), seed=1, mood="smile", items=[("look_at", w_("3.3", "sunny"), None, {"x": 1})])], [water_shimmer(.5)], None, 1., sway=JS)
shot(a_("3.4"), "bg_kinara_din", push(1.6, 1.7, (.74, .6)), [K_("sunny_s_2", 1020, 620, 300)], [water_shimmer(.5)], None, 1., sway=JS)
shot(a_("3.5"), "bg_kinara_din", zf((.31, .36), 2.1), [P_("ez_zoya", 430, 770, 520, look=(.6, 0), seed=1, mood="smile")], [water_shimmer(.5)], None, 1., sway=JS)
shot(a_("3.6"), "bg_kinara_din", zf((.31, .36), 2.3), [P_("ez_zoya", 430, 770, 520, items=[("hand_raise", a_("3.6") - .2, e_("3.6", .3), {"side": "r", "ang": 115})], look=(.6, 0), seed=1, mood="smile")], [water_shimmer(.5)], None, 1., sway=JS)
# 3.7 hawa ruki: paani theher gaya (shimmer band, darakht saakit)
shot(a_("3.7"), "bg_jheel_din", push(1.0, 1.12, (.5, .55)), [], [], None, lambda t: 1 - .15 * ss(a_("3.7"), e_("3.7"), t))
again(w_("3.7", "jaise"), push(1.15, 1.3, (.7, .6)))
shot(a_("3.8"), "bg_kinara_din", push(1.5, 1.6, (.72, .55)), [K_("sunny_s_2", 1020, 620, 300),
     rise("gulnaz_ch_1", wd := w_("3.8", "sar"), w_("3.8", "sar", 0, 2.5), 1120, 640, 150, 60, 0, .95, clip=None)], [], None, .9)
shot(w_("3.8", "kaale"), "sc_selfie", push(1.4, 1.75, (.42, .78)), [ripple(560, 715, 90, 1.6)], [], None, .9)
again(w_("3.8", "aur", 1), zf((.43, .78), 3.2))
shot(a_("3.9"), "bg_kinara_din", zf((.31, .36), 2.2), [P_("ez_zoya", 430, 770, 520, items=[("flinch", a_("3.9"), a_("3.9", .5))], look=(.8, 0), nerv=.9, seed=1, mood="fear")], [], None, 1.)
again(w_("3.9", "wahan"), push(1.5, 1.6, (.74, .6)))
shot(a_("3.10"), "sc_barkat_khirki", push(1.1, 1.25, (.55, .4)), [], [FXmotes], None, .95)
shot(a_("3.11"), "sc_barkat_khirki", zf((.56, .36), 2.0), [], [], None, .95)
shot(a_("3.12"), "bg_kinara_din", zf((.31, .36), 2.0), [P_("ez_zoya", 430, 770, 520, items=[("recoil", a_("3.12"), None, {"dist": .3})], look=(-.8, -.1), nerv=.8, seed=1, mood="fear")], [], None, 1.)
shot(a_("3.13"), "sc_barkat_khirki", hh(zf((.56, .36), 2.3), .8), [], [], None, .95)
# 3.14 geele qadam paani se bus tak (viewer ko pata)
shot(a_("3.14"), "bg_kinara_din", push(1.0, 1.08, (.6, .62)), [lambda f, M, t: footprints(footprints(f, M, t, a_("3.14", 1.5), [(x + 3, y + 3, r) for x, y, r in [(1150 - 75 * (k // 2 * 2) - 30 * (k % 2), 590 + 19 * k, 26 + 3 * k) for k in range(10)]], .5), M, t, a_("3.14", 1.5), [(1150 - 75 * (k // 2 * 2) - 30 * (k % 2), 590 + 19 * k, 26 + 3 * k) for k in range(10)], .5)], [water_shimmer(.5)], None, .95)
shot(w_("3.14", "ret"), "cu_qadam", push(1.05, 1.2, (.45, .65)), [ripple(250, 700, 90)], [], None, .95)
TR += [(e_("3.14", .2), "ink")]

# ====== 4. VIEW POINT, SHAAM (ginti 41)
shot(a_("4.1"), "bg_viewpoint", pull(1.25, 1.0, (.5, .5)), [], [FXmotes], None, .9)
shot(a_("4.1", 2.0), "bg_khirki_raat", push(1.1, 1.2), [drops(400, 300, 1.4, 2)], [FXmotes], None, .7)   # jhoota: shaakh ki thap (sirf aawaz + jhatka)
shot(a_("4.2"), "sc_driver", zf((.62, .33), 1.5), [], [FXmotes], None, .9)
shot(a_("4.3"), "sc_ginti", push(1.05, 1.2, (.5, .45)), [], [FXmotes], None, .95)
shot(a_("4.4"), "bg_aakhri_seat", push(1.0, 1.15, (.5, .55)), [drops(520, 380, 1.0, 3)], [FXmotes], None, .85)
again(w_("4.4", "khaali"), push(1.25, 1.4, (.5, .55)))
shot(a_("4.5"), BUSD, zf(FACE, 2.0), [ZOYA(items=[("flinch", a_("4.5") - .4, a_("4.5", .2))], look=(0, .3), nerv=.9, mood="fear")], [], None, .8)
shot(a_("4.6"), BUSD, push(1.0, 1.05), [SUNNY(items=[("gesture_talk", a_("4.6"), e_("4.6"), {"side": "r", "beats": [w_("4.6", "phir"), w_("4.6", "dost")]})], look=(-.5, 0), mood="smile")], [], None, .85)
shot(a_("4.7"), BUSD, push(1.5, 1.56, (.5, .5)), [ZOYA(x=560, items=[("tremble", w_("4.7", "magar"), None, {"amp": .3})], look=(.7, 0), nerv=.7, mood="fear"), K_("sunny_peeth", 1180, 1300, 1180)], [], None, .85)
again(w_("4.7", "magar"), zf((.4, .34), 1.8))
shot(a_("4.8"), "bg_aakhri_seat", push(1.1, 1.25, (.5, .6)), [drops(520, 380, 1.2), lambda f, M, t: f * (1 - .06 * max(0, np.sin(t * 2.4)) ** 8)], [FXmotes], None, .8)
shot(w_("4.8", "tap"), BUSD, zf(FACE, 1.9), [ZOYA(items=[("flinch", w_("4.8", "tap"), w_("4.8", "tap", 0, .4)), ("tremble", w_("4.8", "tap", 0, .4), None, {"amp": .4})], look=(.7, 0), nerv=.9, mood="fear")], [], None, .8)
shot(w_("4.8", "jaise", 0, .9), "bg_aakhri_seat", push(1.35, 1.5, (.5, .62)), [drops(520, 380, .9, 3)], [FXmotes], None, .75)
shot(a_("4.9"), "sc_driver", zf((.62, .33), 1.8), [], [], None, .85)
shot(a_("4.10"), BUSD, push(1.5, 1.56, (.5, .5)), [ZOYA(x=560, items=[("gesture_talk", a_("4.10"), e_("4.10"), {"side": "r", "beats": [w_("4.10", "sab"), w_("4.10", "kise")]})], look=(.7, -.1), nerv=.7, mood="fear"), K_("barkat_peeth", 1190, 1320, 1180)], [], None, .85)
shot(a_("4.11"), "sc_driver", push(1.2, 1.3, (.6, .4)), [], [], None, .8)
shot(w_("4.11", "sheeshe", 1), "cu_mirror", push(1.1, 1.3, (.55, .45)), [], [FXmotes], None, .85)
again(w_("4.11", "sar"), zf((.6, .4), 2.2))
shot(a_("4.12"), "bg_ghat_raat", drift(1.06, (.4, .5), (.6, .5)), [], [FXfog], "night", .85)
TR += [(e_("4.12", .2), "ink")]

# ====== 5. BUS RAAT: sheeshe mein aks
shot(a_("5.1"), BUS, push(1.0, 1.1, (.5, .45)), [drops(560, 520, 1.0, 2)], [FXmotes], "night", tube(2, .7))
shot(w_("5.1", "aur"), BUS, zf(FACE, 1.6), [ZOYA(items=[("look_back", w_("5.1", "aur", 0, .5), None, {"side": "r"})], look=(.5, 0), nerv=.8, mood="fear"), drops(1100, 300, .9)], [FXmotes], "night", tube(2, .6))
shot(a_("5.2"), "bg_bus_andhera", push(1.1, 1.25, (.5, .45)), [drops(700, 400, 1.2)], [FXmotes], "night", .7)
again(w_("5.2", "ek"), BUS and zf(FACE, 2.0), {**SH[-1], "bg": BUS, "acts": [ZOYA(items=[("freeze", w_("5.2", "ek"), None)], look=(0, 0), nerv=1., mood="fear")], "dim": tube(3, .5)})
shot(a_("5.3"), BUS, push(1.0, 1.05), [SUNNY(items=[("look_back", a_("5.3"), None, {"side": "l"})], look=(-.6, 0), nerv=.6, mood="fear")], [FXmotes], "night", tube(3, .5))
shot(a_("5.4"), "bg_khirki_raat", push(1.0, 1.1, (.5, .5)), [K_("zoya_s_1", 520, 700, 520, alpha=.45, shadow=0)], [FXmotes], "night", .8)
again(w_("5.4", "sheeshe"), push(1.15, 1.25, (.55, .5)))
shot(w_("5.4", "bhari"), "sc_aks", push(1.0, 1.1, (.55, .45)), [drops(900, 500, 1.4)], [FXmotes], "night", .8)
shot(a_("5.5"), "sc_aks", zf((.54, .38), 1.6), [], [FXmotes], "night", .8)
again(w_("5.5", "neela"), zf((.54, .36), 2.2))
again(w_("5.5", "aur"), zf((.54, .45), 2.6))
shot(a_("5.6"), BUS, push(1.0, 1.06), [ZOYA(items=[("tremble", a_("5.6"), None, {"amp": .5})], look=(-.4, 0), nerv=1., mood="fear")], [FXmotes], "night", tube(3, .5))
shot(a_("5.7"), "sc_aks", zf((.54, .36), 2.6), [drops(760, 350, .7)], [], "night", .75)
shot(a_("5.8"), BUS, zf(FACE, 2.2), [ZOYA(items=[("tremble", a_("5.8") - .5, None, {"amp": .6})], look=(-.6, 0), nerv=1., mood="fear")], [FXunder(688, 330)], "night", .55)
shot(a_("5.9"), "bg_khirki_raat", push(1.25, 1.4, (.5, .48)), [K_("gulnaz_ch_3", 690, 640, 380, alpha=.6, shadow=0)], [FXmotes], "night", .7)
shot(w_("5.9", "chehra") - .6, "bg_khirki_raat", push(1.4, 1.5, (.5, .48)), [K_("gulnaz_ch_3", 690, lambda t: lerp(640, 900, ss(w_("5.9", "chehra") - .6, w_("5.9", "chipka"), t)), lambda t: lerp(380, 720, ss(w_("5.9", "chehra") - .6, w_("5.9", "chipka"), t)), alpha=lambda t: .7 if t < w_("5.9", "chipka") else 0, shadow=0), jump("gulnaz_ch_6", w_("5.9", "chipka"), 690, 1060, 420, 1000)], [FXspeed(w_("5.9", "chipka"))], "night", .7)
shot(a_("5.10"), "sc_gira", push(1.05, 1.15, (.4, .6)), [], [FXmotes], "night", .8)
shot(w_("5.10", "seat"), "cu_gaddi", push(1.05, 1.2, (.5, .5)), [drops(700, 420, .8, 2)], [FXmotes], "night", .8)
again(w_("5.10", "bas"), push(1.25, 1.4, (.52, .45)))
shot(a_("5.11"), BUS, push(1.5, 1.56, (.5, .5)), [ZOYA(x=560, items=[("point", a_("5.11"), e_("5.11"), {"side": "l", "ang": 100})], look=(.7, .2), nerv=.9, mood="fear"), K_("sunny_peeth", 1180, 1300, 1180)], [FXmotes], "night", .8)
shot(a_("5.12"), "cu_gaddi", zf((.5, .5), 1.6), [drops(700, 420, .8)], [], "night", .8)
again(w_("5.12", "jaise"), BUS and push(1.0, 1.05), {**SH[-1], "bg": BUS, "acts": [SUNNY(look=(-.2, .4), nerv=.7, mood="fear")], "fx": [FXmotes], "dim": .8})
BLK += [(e_("5.12", .15), e_("5.12", .55))]

# ====== 6. Barkat ka sach (1998 flashback), ungli
shot(a_("6.1"), BUS, push(1.5, 1.56, (.5, .5)), [SUNNY(x=600, items=[("gesture_talk", a_("6.1"), e_("6.1"), {"side": "r", "beats": [w_("6.1", "sach"), w_("6.1", "kaise")]})], look=(.7, 0), nerv=.7, mood="fear"), K_("barkat_peeth", 1190, 1320, 1180)], [FXmotes], "night", .8)
TR += [(a_("6.2") - .4, "ink")]
shot(a_("6.2"), "sc_1998_bus", push(1.05, 1.18, (.4, .5)), [], [FXmotes], "sepia", .95)
again(w_("6.2", "shaam"), push(1.2, 1.32, (.35, .45)))
shot(a_("6.3"), "sc_1998_gulnaz", push(1.05, 1.2, (.35, .45)), [], [FXmotes], "sepia", .95)
again(w_("6.3", "hum"), pull(1.25, 1.05, (.6, .5)))
TR += [(a_("6.4") - .4, "ink")]
shot(a_("6.4"), "sc_driver", zf((.64, .33), 1.4), [], [FXmotes], "night", .8)
again(w_("6.4", "shayad"), zf((.64, .33), 2.0))
shot(a_("6.5"), BUS, zf((.5, .3), 1.6), [BARKAT(items=[("gesture_talk", a_("6.5"), e_("6.5"), {"side": "r", "beats": [w_("6.5", "haazri"), w_("6.5", "jhooti"), w_("6.5", "le")]})], look=(.4, 0), nerv=.4, mood="sad")], [FXmotes], "night", .8)
again(w_("6.5", "aur"), zf((.5, .3), 2.2))
shot(a_("6.6"), "sc_hansi", push(1.2, 1.3, (.62, .55)), [], [], "night", .55)
shot(w_("6.6", "sunny", 1), BUS, zf(FACE, 1.6), [SUNNY(look=(-.5, 0), nerv=.5, mood="smile" if 0 else "neutral")], [FXmotes], "night", .8)
shot(a_("6.7"), BUS, zf(FACE, 2.0), [SUNNY(items=[("look_at", a_("6.7"), None, {"x": -1})], look=(-.8, 0), nerv=.9, mood="fear")], [FXmotes], "night", .78)
shot(a_("6.8"), BUS, zf((.5, .3), 1.8), [BARKAT(items=[("freeze", w_("6.8", "jab"), None)], look=(.2, 0), nerv=.6, mood="fear")], [FXmotes], "night", .78)
TR += [(w_("6.9", "bujhi", 0, -.2), "lights_out", (W * .5, 6))]
shot(a_("6.9"), BUS, push(1.0, 1.06), [ZOYA(look=(.2, -.2), nerv=.8, mood="fear")], [FXmotes], "night", lambda t: .8 if t < w_("6.9", "bujhi") else .3)
shot(w_("6.9", "ab"), "sc_ungli_saron", push(1.05, 1.15, (.4, .45)), [], [FXmotes], "night", tube(5, .6))
shot(w_("6.9", "aur"), BUS, zf(FACE, 2.0), [ZOYA(items=[("tremble", w_("6.9", "aur"), None, {"amp": .5})], look=(.5, .1), nerv=1., mood="fear")], [FXmotes], "night", tube(5, .5))
shot(w_("6.9", "ungli", 1), "sc_ungli_saron", zf((.62, .4), 1.9), [drops(900, 250, .7)], [FXmotes], "night", tube(5, .6))
shot(a_("6.10"), "sc_ungli_saron", push(1.3, 1.5, (.6, .4)), [drops(700, 200, .8)], [FXmotes], "night", tube(5, .7))
shot(w_("6.10", "geeli"), BUS, zf(FACE, 2.2), [ZOYA(items=[("freeze", w_("6.10", "geeli"), None)], look=(.6, 0), nerv=1., mood="fear")], [FXunder(688, 330, .6)], "night", .6)
shot(w_("6.10", "aur"), "sc_ungli_saron", hh(pan(1.5, (.35, .45), (.75, .4)), .7), [drops(900, 250, .7)], [FXspeed(w_("6.10", "aage"))], "night", tube(6, .7))
shot(a_("6.11"), BUS, push(1.0, 1.04), [ZOYA(items=[("tremble", a_("6.11"), None, {"amp": .5})], look=(.3, 0), nerv=1., mood="fear")], [FXmotes], "night", .8)
TR += [(e_("6.11", .3), "ink")]

# ====== 7. DHABA (railing, khaai)
shot(a_("7.1"), "bg_dhaba", drift(1.05, (.45, .5), (.55, .5)), [P_("ez_barkat", 560, 740, 360, look=(.6, 0), seed=3, mood="neutral")], [FXfog, lambda f, t, M: BG.glow(f, *C.to_screen(M, 1090, 360), 140, (120, 220, 255), .25)], "night", .9)
again(w_("7.1", "asal"), push(1.2, 1.3, (.55, .6)))
shot(a_("7.2"), "bg_dhaba", push(1.4, 1.5, (.3, .55)), [P_("ez_zoya", 330, 760, 420, look=(.6, 0), seed=1, mood="fear")], [FXfog], "night", .85)
shot(w_("7.2", "tabhi"), "bg_dhaba", zf((.24, .4), 2.4), [P_("ez_zoya", 330, 760, 420, look=(.6, 0), nerv=.6, seed=1, mood="fear"), K_("sunny_s_8", 270, 560, 300, alpha=0, shadow=0)], [FXfog], "night", .85)
shot(a_("7.3"), "bg_dhaba", push(1.5, 1.56, (.32, .55)), [P_("ez_sunny", 430, 800, 520, items=[("gesture_talk", a_("7.3"), e_("7.3"), {"side": "l", "beats": [w_("7.3", "bhoo")]})], look=(-.6, 0), seed=2, mood="smile"), K_("zoya_peeth", 160, 880, 600)], [FXfog], "night", .85)
shot(a_("7.4"), "bg_dhaba", push(1.5, 1.56, (.32, .55)), [P_("ez_zoya", 300, 800, 520, items=[("gesture_talk", a_("7.4"), e_("7.4"), {"side": "r", "beats": [w_("7.4", "pagal")]})], look=(.6, 0), seed=1, mood="angry"), K_("sunny_peeth", 620, 880, 600)], [FXfog], "night", .85)
shot(a_("7.5"), "bg_dhaba", push(1.5, 1.56, (.32, .55)), [P_("ez_sunny", 430, 800, 520, items=[("point", w_("7.5", "railing"), e_("7.5"), {"side": "r", "ang": 80})], look=(-.6, 0), seed=2, mood="smile"), K_("zoya_peeth", 160, 880, 600)], [FXfog], "night", .85)
shot(a_("7.6"), "bg_dhaba", push(1.0, 1.05, (.5, .55)), [K_(lambda t: cyc("sunny_walk", 4, .15, t) if t < a_("7.6", 3.5) else "sunny_s_5", lambda t: lerp(420, 760, np.clip((t - a_("7.6")) / 3.5, 0, 1)), lambda t: lerp(760, 700, np.clip((t - a_("7.6")) / 3.5, 0, 1)), 330),
                                                     P_("ez_zoya", 250, 770, 430, look=(.7, 0), seed=1, mood="fear")], [FXfog], "night", .85)
again(w_("7.6", "tap"), zf((.19, .42), 2.4))
shot(a_("7.7"), "bg_dhaba", zf((.19, .42), 2.4), [P_("ez_zoya", 250, 770, 430, items=[("flinch", wd2 := w_("7.7", "bhonka"), wd2 + .5)], look=(.7, 0), nerv=.9, seed=1, mood="fear")], [FXfog], "night", .85)
again(w_("7.7", "bas"), push(1.0, 1.05, (.5, .55)))
shot(a_("7.8"), "bg_railing", push(1.05, 1.15, (.5, .6)), [K_("sunny_s_5", 760, 760, 420, flip=True)], [FXfogw], "night", .85)
again(w_("7.8", "magar"), push(1.3, 1.4, (.55, .5)))
shot(a_("7.9"), "bg_railing", push(1.3, 1.5, (.5, .75)), [], [FXfogw], "night", .7)
shot(a_("7.10"), "sc_railing_ungli", push(1.05, 1.2, (.6, .45)), [], [FXfogw], "night", .85)
again(w_("7.10", "aur"), zf((.4, .35), 1.7))
shot(a_("7.11"), "bg_railing", shk(push(1.1, 1.2, (.5, .55)), [CUE["s4"]], 1.2), [K_(lambda t: "sunny_s_6" if t < a_("7.11", 2.5) else "sunny_s_7", lambda t: lerp(760, 820, ss(CUE["s4"] - .2, CUE["s4"] + .6, t)), lambda t: lerp(780, 600, ss(CUE["s4"] - .2, CUE["s4"] + .6, t)), 420)],
     [FXspeed(CUE["s4"]), FXfogw], "night", .85)
shot(w_("7.11", "barkat"), "bg_dhaba", push(1.0, 1.06, (.5, .6)), [K_(lambda t: cyc("barkat_run", 4, .1, t), lambda t: lerp(380, 860, np.clip((t - w_("7.11", "barkat")) / 2, 0, 1)), 760, 360)], [FXfog], "night", .85)
shot(w_("7.11", "aakhri"), "sc_collar", push(1.05, 1.2, (.55, .45)), [], [FXfog], "night", .85)
shot(a_("7.12"), "bg_dhaba", push(1.3, 1.4, (.6, .6)), [K_("sunny_s_3", 820, 760, 260)], [FXfog], "night", .8)
shot(w_("7.12", "aur"), "cu_gardan", push(1.05, 1.18, (.5, .55)), [], [FXblood(w_("7.12", "khoon"), 700, 420, 3)], "blood", .85)
shot(a_("7.13"), BUS, zf(FACE, 1.8), [SUNNY(items=[("tremble", a_("7.13"), None, {"amp": .6})], look=(-.4, .1), nerv=1., mood="fear")], [FXmotes], "night", .75)
shot(a_("7.14"), BUS, zf((.5, .3), 1.8), [BARKAT(items=[("point", a_("7.14"), e_("7.14"), {"side": "r", "ang": 70})], look=(.3, 0), nerv=.6, mood="angry")], [FXmotes], "night", .8)
BLK += [(e_("7.14", .15), e_("7.14", .6))]

# ====== 8. Dabba, register, chhat se ulti
shot(a_("8.1"), "cu_dabba", push(1.05, 1.2, (.45, .5)), [drops(860, 520, 1.3)], [FXmotes], "night", .85)
again(w_("8.1", "andar"), push(1.25, 1.4, (.4, .5)))
shot(a_("8.2"), "sc_register", push(1.05, 1.15, (.45, .45)), [], [FXmotes], "night", .9)
again(w_("8.2", "aur"), zf((.32, .35), 1.7))
REGR = [(0, "Neelkund Picnic  -  1998", 380, 170), (0, "Gulnaz Bano      Jaana  /     Wapsi  /", 330, 300)]
shot(a_("8.3"), "cu_register", push(1.05, 1.15, (.5, .45)), [reg(REGR, (w_("8.3", "wapsi"), 1090, 322, 110))], [], "night", .95)
again(w_("8.3", "magar"), zf((.6, .42), 1.6))
shot(a_("8.4"), "cu_register", push(1.3, 1.45, (.7, .7)), [reg(REGR, None, (0, "CR:  S. Akhtar", 760, 505))], [FXpool(880, 530, 300, .5)], "night", 1.05)
shot(w_("8.4", "magar"), "cu_dabba", zf((.6, .52), 1.8), [drops(860, 520, .9)], [], "night", .85)
shot(a_("8.5"), BUS, push(1.5, 1.56, (.5, .5)), [ZOYA(x=560, items=[("reach", a_("8.5"), e_("8.5"), {"side": "r", "amt": .5})], look=(.7, .1), nerv=.7, mood="fear"), K_("barkat_peeth", 1190, 1320, 1180)], [FXmotes], "night", .8)
shot(a_("8.6"), BUS, zf(FACE, 2.0), [ZOYA(items=[("freeze", w_("8.6", "zoya"), None)], look=(.6, 0), nerv=1., mood="fear")], [FXbreath(800, 300), FXmotes], "night", .75)
shot(a_("8.7"), BUS, zf(FACE, 2.3), [ZOYA(items=[("tremble", a_("8.7"), None, {"amp": .5})], look=(.8, -.1), nerv=1., mood="fear"),
                                     rise("gulnaz_ch_2", a_("8.7"), e_("8.7"), 900, 660, 340, 40, 0, .75, flip=True)], [FXbreath(800, 300)], "night", .7)
shot(a_("8.8"), "sc_ulti", push(1.0, 1.08, (.6, .4)), [drops(900, 380, .6, 2)], [], "night", .8)
shot(w_("8.8", "munh"), "sc_ulti", zf((.6, .45), 1.7), [drops(900, 380, .5, 3)], [FXspeed(CUE["s5"] - .3)], "night", .8)
shot(a_("8.9"), "cu_chhat", push(1.05, 1.2, (.5, .4)), [drops(500, 450, 1.0, 2)], [FXmotes], "night", .85)
again(w_("8.9", "chhatis"), push(1.3, 1.5, (.55, .35)))
TR += [(e_("8.9", .2), "ink")]

# ====== 9. Radio, andhera, Sunny ki maut
shot(a_("9.1"), "cu_radio", push(1.05, 1.2, (.5, .5)), [lambda f, M, t: BG.glow(f, *C.to_screen(M, 900, 380), 110, (60, 160, 255), .25 + .2 * LT.tube_flicker(t, 9, .6))], [FXmotes], "night", .85)
again(w_("9.1", "phir", 1), zf((.6, .5), 1.7))
shot(a_("9.2"), "cu_radio", zf((.6, .5), 2.1), [lambda f, M, t: BG.glow(f, *C.to_screen(M, 900, 380), 130, (60, 160, 255), .5 * LT.tube_flicker(t, 11, .9))], [], "night", .8)
TR += [(w_("9.3", "bujh", 0, -.3), "lights_out", (W * .5, 6))]
shot(a_("9.3"), BUS, push(1.0, 1.05), [ZOYA(look=(0, -.2), nerv=.8, mood="fear")], [FXmotes], "night", lambda t: .75 if t < w_("9.3", "bujh") else .3)
shot(w_("9.3", "andhere"), "sc_ungli_saron", hh(pan(1.45, (.3, .45), (.7, .42)), .6), [drops(900, 250, .8)], [FXmotes], "night", .38)
again(w_("9.3", "phir"), push(1.25, 1.35, (.62, .45)))
shot(a_("9.4"), "bg_bus_andhera", zf(FACE, 2.0), [SUNNY(items=[("reach", a_("9.4"), None, {"side": "l", "amt": 1})], look=(-.6, 0), nerv=1., mood="fear")], [FXunder(688, 320, .9)], "night", .45)
shot(a_("9.5"), "bg_bus_andhera", zf(FACE, 2.4), [SUNNY(items=[("freeze", a_("9.5"), None)], look=(.6, 0), nerv=1., mood="fear")], [FXunder(688, 320, .9)], "night", .35)
shot(a_("9.6"), "sc_badtar", shk(push(1.15, 1.0, (.4, .45)), [CUE["s6"]], 1.), [], [FXspeed(CUE["s6"])], "night", .8)
again(w_("9.6", "aur"), zf((.32, .35), 1.6))
shot(w_("9.6", "jism"), BUS, push(1.0, 1.06), [K_("gulnaz_badtar", lambda t: 640 + (0 if int(t * 1.7) % 2 else 14), 900, 760, shadow=0)], [], "night", tube(7, .8, .45))
again(w_("9.6", "jism", 0, 3.5), push(1.3, 1.4, (.48, .3)))
again(w_("9.6", "jism", 0, 7), zf((.5, .25), 1.9))
# KHOONI (Sunny): saya pehle, phir 1.5s
shot(a_("9.7"), BUS, hh(zf(FACE, 1.9), .7), [SUNNY(items=[("tremble", a_("9.7"), None, {"amp": .7})], look=(.5, -.1), nerv=1., mood="fear"), drops(820, 380, .5, 2)], [FXunder(688, 330, .8)], "night", tube(9, .8, .5))
shot(w_("9.7", "aur"), "bg_bus_andhera", push(1.0, 1.08), [K_("gulnaz_sil", 600, 700, 560, alpha=.9, shadow=0, tint=(.05, .05, .05)), K_("sunny_s_6", 860, 720, 470, alpha=.85, shadow=0, tint=(.45, .45, .55))], [], "night", tube(9, .9, .55))
shot(w_("9.7", "katne"), "kh_sunny", shk(push(1.05, 1.15, (.45, .4)), [CUE["s7"]], .8), [], [FXblood(w_("9.7", "katne"), 650, 300, 4)], "blood", .85)
again(w_("9.7", "katne", 0, 2.2), zf((.6, .35), 1.6))
shot(a_("9.8"), "sc_sunny_mara", push(1.05, 1.15, (.6, .45)), [drops(1000, 520, 1.1)], [], "night", .8)
again(w_("9.8", "geela"), zf((.68, .32), 1.8))
shot(w_("9.8", "aur"), "sc_ginti", push(1.3, 1.45, (.5, .4)), [], [], "night", .45)
shot(a_("9.9"), "sc_sunny_mara", zf((.3, .45), 1.7), [drops(1000, 520, 1.1)], [], "night", .8)
shot(a_("9.10"), "sc_driver", zf((.62, .33), 1.6), [], [FXmotes], "night", .8)
TR += [(e_("9.10", .2), "ink")]

# ====== 10. Jhooti jeet
shot(a_("10.1"), "bg_ghat_raat", drift(1.08, (.6, .5), (.4, .5)), [], [FXfog], "night", .9)
shot(a_("10.2"), BUS, push(1.0, 1.06), [ZOYA(items=[("point", a_("10.2"), w_("10.2", "chacha"), {"side": "r", "ang": 100})], look=(.3, -.1), nerv=.5, mood="smile")], [FXmotes], "night", .9)
shot(a_("10.3"), "sc_sukoon", push(1.05, 1.12, (.5, .45)), [], [FXmotes], None, .85)
shot(a_("10.4"), "cu_haath", push(1.05, 1.18, (.5, .5)), [drops(560, 520, 1.0), drops(830, 520, 1.3)], [], "night", .85)
again(w_("10.4", "us"), zf((.5, .5), 1.4))
shot(a_("10.5"), BUS, zf(FACE, 1.8), [ZOYA(items=[("freeze", w_("10.5", "aur"), None)], look=(0, -.4), nerv=.9, mood="fear"), K_("gulnaz_sil", 1060, 980, 700, alpha=lambda t: .45 * ss(w_("10.5", "aur"), e_("10.5"), t), shadow=0, tint=(.05, .05, .05))], [FXmotes], "night", .75)
again(w_("10.5", "iktalis"), zf(FACE, 2.4))
BLK += [(e_("10.5", .1), e_("10.5", .5))]

# ====== 11. Bus peeche, Neelkund wapas, sheeshe toote
shot(a_("11.1"), "bg_ghat_raat", hh(push(1.1, 1.2, (.5, .5)), 1.2), [], [FXfog], "night", .85)
shot(w_("11.1", "aur"), "sc_driver", hh(push(1.1, 1.2, (.6, .4)), 1.), [], [], "night", .8)
shot(a_("11.2"), "sc_driver", hh(zf((.62, .33), 1.7), 1.3), [], [], "night", .8)
shot(a_("11.3"), "sc_driver", push(1.2, 1.3, (.62, .4)), [rise("gulnaz_ch_3", a_("11.3"), a_("11.3", 4), 1040, 520, 420, 70, 0, .85, flip=True)], [], "night", .75)
shot(w_("11.3", "aur"), "sc_kaan", push(1.05, 1.15, (.5, .4)), [], [], "night", .8)
shot(a_("11.4"), "sc_kaan", zf((.42, .4), 2.0), [drops(560, 380, .7)], [], "night", .75)
shot(a_("11.5"), "sc_kaan", zf((.6, .38), 2.2), [], [], "night", .75)
shot(a_("11.6"), "cu_steering", hh(push(1.05, 1.15), .8), [lambda f, M, t: (lambda R: cv2.warpAffine(f, R, (W, H), borderMode=cv2.BORDER_REFLECT))(cv2.getRotationMatrix2D(C.to_screen(M, 688, 470), -9 * np.sin(t * 1.7), 1.1))], [], "night", .8)
shot(w_("11.6", "bus"), "bg_ghat_raat", hh(pull(1.3, 1.1, (.5, .5)), 1.4), [], [FXfog], "night", .8)
shot(w_("11.6", "jhatke") - .4, BUS, shk(push(1.05, 1.1), [CUE["s8"]], 1.8), [drops(600, 300, .5, 3)], [FXspeed(CUE["s8"])], "night", tube(8, .9, .4))
shot(a_("11.7"), "bg_jheel_raat", push(1.0, 1.08, (.5, .55)), [K_("zoya_peeth", 1180, 1300, 1000), ripple(900, 560, 150)], [FXfog], "night", .9)
shot(a_("11.8"), "sc_paani_par", push(1.0, 1.15, (.3, .5)), [ripple(400, 640, 120)], [FXfog], "night", .9)
again(w_("11.8", "bus"), zf((.27, .55), 2.2))
shot(a_("11.9"), "sc_aks", push(1.05, 1.15, (.3, .45)), [], [FXmotes], "night", .7)
shot(w_("11.9", "us"), BUS, zf(FACE, 1.6), [ZOYA(items=[("reach", w_("11.9", "khirki"), None, {"side": "l", "amt": .8})], look=(-.7, 0), nerv=.8, mood="fear")], [FXmotes], "night", .8)
shot(a_("11.10"), BUS, zf(FACE, 2.0), [ZOYA(items=[("tremble", a_("11.10"), e_("11.10", .5), {"amp": .5})], look=(-.8, 0), nerv=1., mood="fear")], [FXmotes], "night", .8)
shot(a_("11.11"), "sc_sheeshe", shk(push(1.0, 1.12, (.5, .45)), [CUE["s9"]], 1.4), [], [FXspeed(CUE["s9"])], "night", .85)
again(w_("11.11", "aur"), zf((.5, .4), 1.5))
shot(a_("11.12"), BUS, hh(zf(FACE, 1.8), .8), [ZOYA(items=[("recoil", a_("11.12"), None, {"dist": .4})], look=(.6, 0), nerv=1., mood="fear"), K_("gulnaz_s_5", 1250, 900, 620, shadow=0, alpha=.85)], [FXmotes], "night", .8)
BLK += [(e_("11.12", .1), e_("11.12", .5))]

# ====== 12. Palta: register, dastakhat
REGS = REGR + [(0, "Wapsi:  haazir", 330, 400)]
shot(a_("12.1"), "cu_register", push(1.0, 1.1, (.5, .5)), [reg(REGS)], [FXpool(900, 520, 320)], "night", .9)
again(w_("12.1", "torch"), push(1.25, 1.35, (.65, .65)))
shot(a_("12.2"), "cu_register", zf((.62, .68), 1.6), [reg(REGS, (w_("12.2", "shabnam"), 975, 528, 250), (0, "CR:  Shabnam Akhtar", 700, 505))], [FXpool(900, 530, 330)], "night", 1.0)
again(w_("12.2", "zoya"), zf((.64, .68), 2.1))
# teen saboot flash (sepia)
shot(a_("12.3"), "sc_phone", push(1.15, 1.25, (.38, .45)), [], [], "sepia", .9)
shot(w_("12.3", "gulnaz"), "sc_aks", zf((.54, .38), 1.8), [], [], "sepia", .9)
shot(w_("12.3", "aur"), "sc_hansi", push(1.2, 1.3, (.6, .5)), [], [], "sepia", .9)
shot(a_("12.4"), BUS, zf(FACE, 2.0), [ZOYA(items=[("freeze", a_("12.4"), None)], look=(0, .2), nerv=.3, mood="sad")], [FXmotes], "night", .75)
again(w_("12.4", "aur"), zf(FACE, 2.5))

# ====== 13. Jheel mein: Barkat ki qurbani, wapsi ki haazri
shot(a_("13.1"), BUS, zf((.5, .3), 1.7), [BARKAT(items=[("point", w_("13.1", "andar", 1), e_("13.1"), {"side": "l", "ang": 90})], look=(-.3, 0), nerv=.6, mood="fear")], [FXmotes], "night", .8)
again(w_("13.1", "us", 1), zf((.5, .3), 2.2))
shot(a_("13.2"), "bg_jheel_gehrai", push(1.0, 1.08, (.5, .55)), [lambda f, M, t: (lambda q: cutout(f, M, cyc("zoya_wb", 4, .15, t), q[0], q[1], 620 * q[2], shadow=0))(gpath(lerp(.98, .72, np.clip((t - a_("13.2")) / 5, 0, 1)))),
     ripple(688, 700, 140, 1.5)], [FXfog, water_shimmer(.5)], "night", .85)
again(w_("13.2", "kamar"), push(1.15, 1.25, (.5, .6)))
shot(a_("13.3"), "bg_jheel_gehrai", push(1.2, 1.3, (.5, .55)), [lambda f, M, t: (lambda q: cutout(f, M, "zoya_wb_1", q[0], q[1], 620 * q[2], shadow=0, clip=None))(gpath(.72)),
     rise("gulnaz_B", a_("13.3", 1), CUE["s10"], 688, 640, 300, 60, 0, .9)], [FXfog], "night", .8)
shot(CUE["s10"] - .1, "sc_jheel_ungli", shk(push(1.0, 1.1, (.5, .45)), [CUE["s10"]], 1.), [ripple(700, 700, 200)], [FXspeed(CUE["s10"])], "night", .85)
again(w_("13.3", "zoya"), zf((.4, .35), 1.8))
shot(a_("13.4"), "kh_jhalak", zf((.62, .38), 1.8), [drops(900, 300, .6)], [], "night", .8)
shot(a_("13.5"), "sc_jheel_ungli", hh(push(1.1, 1.2, (.4, .55)), 1.), [ripple(400, 720, 220, 1.2)], [], "night", .8)
shot(w_("13.5", "tabhi"), "bg_jheel_raat", push(1.0, 1.06, (.5, .6)), [K_(lambda t: cyc("barkat_run", 4, .1, t), lambda t: lerp(200, 700, np.clip((t - w_("13.5", "tabhi")) / 1.8, 0, 1)), 700, 340)], [FXfog], "night", .85)
shot(w_("13.5", "aur"), "sc_barkat_paani", push(1.05, 1.15, (.55, .45)), [ripple(500, 680, 220, 1.3)], [], "night", .85)
shot(a_("13.6"), "sc_barkat_paani", zf((.68, .35), 1.7), [ripple(700, 700, 180, 1.4)], [], "night", .85)
shot(a_("13.7"), "bg_jheel_gehrai", push(1.1, 1.2, (.5, .55)), [K_("gulnaz_sil", 760, 620, 520, alpha=.75, shadow=0, tint=(.05, .05, .05)), K_("barkat_s_6", 600, 640, 260, shadow=0, tint=(.4, .4, .5))], [FXfog], "night", .6)
shot(w_("13.7", "utar") - .2, "kh_barkat", shk(push(1.05, 1.15, (.5, .45)), [CUE["s11"]], .9), [], [FXblood(w_("13.7", "utar"), 700, 300, 4)], "blood", .85)
shot(w_("13.7", "paani"), "kh_haath", push(1.05, 1.2, (.5, .45)), [ripple(688, 560, 200, 1.6)], [], "blood", .85)
shot(w_("13.7", "barkat", 1), "bg_jheel_raat", push(1.1, 1.2, (.62, .62)), [K_("zoya_s_7", 860, 760, 300), ripple(500, 640, 200, 2.2)], [FXfog], "night", .8)
shot(w_("13.7", "bas"), "kh_haath", zf((.5, .4), 1.6), [ripple(688, 560, 200, 1.6)], [], "blood", .85)
shot(a_("13.8"), "sc_wapsi", push(1.0, 1.1, (.4, .5)), [ripple(1000, 640, 160)], [FXfog], "night", .85)
again(w_("13.8", "aur"), zf((.3, .45), 1.6))
shot(a_("13.9"), "sc_wapsi", push(1.2, 1.3, (.35, .5)), [ripple(1000, 640, 160)], [FXfog], "night", .85)
shot(a_("13.10"), "gulnaz_bg_dummy" if 0 else "bg_jheel_gehrai", zf((.5, .5), 1.8), [K_("gulnaz_ch_8", 688, 720, 520, shadow=0, alpha=.95), ripple(688, 720, 260, 2.4)], [FXfog], "night", .75)
shot(a_("13.11"), "bg_jheel_gehrai", push(1.3, 1.4, (.5, .55)), [K_("gulnaz_ch_8", 688, 720, 520, shadow=0, alpha=.95),
     lambda f, M, t: BG.glow(f, *C.to_screen(M, 688, 560), 260, (120, 220, 255), .45 * ss(w_("13.11", "nishan"), w_("13.11", "nishan", 0, 2), t))], [FXfog], "night", .75)
shot(w_("13.11", "aakhri"), "sc_wapsi", zf((.3, .42), 1.7), [ripple(1000, 640, 160)], [FXfog], "night", .85)
shot(w_("13.11", "ginti"), "bg_jheel_gehrai", zf((.5, .55), 2.0), [K_("gulnaz_ch_8", 688, 720, 520, shadow=0, alpha=.95), lambda f, M, t: BG.glow(f, *C.to_screen(M, 688, 560), 260, (120, 220, 255), .45)], [FXfog], "night", .75)
shot(a_("13.12"), "sc_khatma", push(1.05, 1.15, (.5, .45)), [ripple(688, 700, 260, 2.0)], [FXfog], "night", .85)
shot(w_("13.12", "phir", 1), "sc_khatma", pull(1.15, 1.0, (.5, .5)), [ripple(688, 700, 300, 1.6), ripple(560, 720, 200, 1.9)], [FXfog], "night", .85,
     pre=lambda b, t: b * (1 - ss(w_("13.12", "phir", 1), w_("13.12", "phir", 1, 3.5), t)) + bgimg("bg_jheel_raat") * ss(w_("13.12", "phir", 1), w_("13.12", "phir", 1, 3.5), t))      # paani ban kar bikharna
TR += [(e_("13.12", .2), "ink")]

# ====== 14. Subah, ghar, agle saal
shot(a_("14.1"), "bg_jheel_subah", drift(1.06, (.45, .5), (.55, .5)), [ripple(560, 650, 120, 2.6)], [FXfogw], "cold", .95)
shot(w_("14.1", "sunny"), "cu_topi", push(1.05, 1.2, (.5, .55)), [ripple(688, 560, 180, 2.4)], [FXfogw], "cold", .95)
shot(a_("14.2"), "sc_subah", push(1.05, 1.15, (.45, .5)), [], [FXfogw, FXbreath(560, 300)], "cold", .95)
again(w_("14.2", "woh"), zf((.38, .4), 1.6))
shot(a_("14.3"), "sc_ammi", push(1.05, 1.15, (.5, .45)), [], [FXmotes], None, .95)
again(w_("14.3", "ammi", 1), zf((.42, .35), 1.7))
shot(a_("14.4"), "sc_agle_saal", push(1.05, 1.15, (.4, .5)), [], [FXmotes], None, .95)
again(w_("14.4", "magar"), zf((.35, .38), 1.8))
shot(a_("14.5"), "sc_agle_saal", push(1.4, 1.55, (.7, .45)), [], [FXmotes], None, .9)
shot(w_("14.5", "aur"), "bg_jheel_din", push(1.0, 1.12, (.5, .55)), [ripple(700, 560, 140, 2.4), K_("gulnaz_sil", 720, 560, 190, alpha=lambda t: .35 * ss(w_("14.5", "aur", 0, 2), w_("14.5", "aur", 0, 5), t), shadow=0, tint=(.05, .05, .05))], [water_shimmer(.5)], "cold", .9, sway=JS)      # aakhri: jheel par door ek saya
BLK += [(e_("14.5", .6), D["dur"])]
