# REHAT (dobara, rig_lib pattern 2026-12-28). Har line ke shots. Usool: zero extra harkat, har manzar mein banda/harkat,
# raasta usool (depth raaste par cycle farsh line par), horror dugna (k* aahatein + s* bare jhatke), 2.5s median shot.
P_ = lambda *a, **k: (lambda f, M, t: pup(f, M, *a[:1], t, *a[1:], **k))
K_ = lambda n, *a, **k: (lambda f, M, t: cutout(f, M, n if not callable(n) else n(t), *a, **k))
def push(z0, z1, c=(.5, .45)): return lambda t, p: C.push_in(p, 0, 1, z0, z1, c)
def drift(z, c0, c1): return lambda t, p: C.drift(p, 0, 1, z, c0, c1)
def hh(cam, amt=1.): return lambda t, p: C.handheld(cam(t, p), t, amt)
def shk(cam, hits, amp=1.): return lambda t, p: C.shake(cam(t, p), t, hits, amp)
def tube(seed=0, bad=.5, base=.55): return lambda t: base + (1 - base) * LT.tube_flicker(t, seed, bad)
FXsnow = lambda f, t, M: snow(f, t, .75)
FXfog = lambda f, t, M: FX.fog_layer(f, t, .2, .72, 18)
FXmotes = lambda f, t, M: FX.motes(f, t, 36, 3, .35)
def FXspeed(t0, dur=1.2): return lambda f, t, M: FX.speed_lines(f, t, .8 * (1 - ss(t0 + dur * .5, t0 + dur, t)), int(t0)) if t0 <= t < t0 + dur else f
def FXblood(t0, x, y): return lambda f, t, M: FX.blood_drip(f, t, t0, *C.to_screen(M, x, y), 4, seed=int(t0))
def FXunder(x, y, a=.6): return lambda f, t, M: LT.under_light(f, *C.to_screen(M, x, y), 330, a)
def again(t, cam, after=None):
    q = dict(SH[-1] if after is None else after); q['t'] = t; q['cam'] = cam; SH.append(q)

SEED = dict(laajo=1, janki=3, lakh=2)
PEETH = dict(laajo="laajo_peeth", janki="janki_peeth", lakh="lakh_peeth", jamna="jamna_peeth")
GR = dict(kotha_raat="night", aangan_raat="night", rehat_raat="night", rehat_raat2="night", kuan_andar="sick", daraar="night", khirki_pov="night", khirki_pov2="night", kotha_girta="night",
          kotha_din=None, aangan_shaam=None, rehat_din=None, khet_raasta=None, sandook=None, ret_lakeer=None, rehat_band="night", malba_subah=None, rehat_aakhir="night", fb_kuan="sepia", fb_bhara="sepia")
DIMB = dict(kotha_raat=.75, aangan_raat=.7, rehat_raat=.75, rehat_band=.75, kuan_andar=.65, daraar=.7)
FXB = dict(kotha_raat=[FXmotes], rehat_raat=[FXfog], aangan_raat=[FXmotes], kuan_andar=[FXfog], sandook=[FXmotes], kotha_din=[FXmotes])
CVP, CNEAR = (585, 470), (640, 760); LVP, LNEAR = (722, 585), (700, 765); WVP, WNEAR = (650, 400), (650, 760)
cpath = lambda s_, sp=0.: BG.depth_point(CVP, CNEAR, s_, sp)
lpath = lambda s_, sp=0.: BG.depth_point(LVP, LNEAR, s_, sp)
wpath = lambda s_, sp=0.: BG.depth_point(WVP, WNEAR, s_, sp)
_g = lambda bg, g: GR.get(bg) if g == "auto" else g
_d = lambda bg, d: DIMB.get(bg, .9) if d is None else d
_f = lambda bg, fx: list(FXB.get(bg, [])) + list(fx)

def OTS(t, bg, spk, lis, side=1, items=(), look=None, nerv=.3, z=(1.45, 1.52), g="auto", dim=None, fx=(), mood=None, acts2=()):
    xs, xl = (780, 430) if side > 0 else (560, 920)
    lk = look or ((-.8, 0) if side > 0 else (.8, 0))
    acts = [P_(spk, xs, 760, 480, items=items, look=lk, nerv=nerv, seed=SEED[spk], mood=mood)]
    if lis: acts.append(K_(PEETH[lis], xl, 1010, 800, flip=side < 0))
    acts = list(acts2) + acts
    shot(t, bg, push(z[0], z[1], (.5, .5)), acts, _f(bg, fx), _g(bg, g), _d(bg, dim))

def SOLO(t, bg, spk, items=(), look=None, nerv=.3, z=2.3, x=640, g="auto", dim=None, fx=(), mood=None, z0=1.0):
    shot(t, bg, lambda t_, p: C.zoom_face(p, 0, 1, (x / 1344, (760 - 480 * .82) / 756), z) if z0 == 1.0 else C.push_in(p, 0, 1, z0, z, (x / 1344, (760 - 480 * .82) / 756)),
         [P_(spk, x, 760, 480, items=items, look=look, nerv=nerv, seed=SEED[spk], mood=mood)], _f(bg, fx), _g(bg, g), _d(bg, dim))

def INS(t, bg, z0=1.0, z1=1.15, c=(.5, .5), acts=(), fx=(), g="auto", dim=None, cam=None):
    shot(t, bg, cam or push(z0, z1, c), list(acts), list(fx), _g(bg, g) if bg in GR else (None if g == "auto" else g), dim if dim is not None else .95)

def WIDE(t, bg, acts=(), z0=1.0, z1=1.06, c=(.5, .55), fx=(), g="auto", dim=None, cam=None, sway=None, pre=None):
    shot(t, bg, cam or push(z0, z1, c), list(acts), _f(bg, fx), _g(bg, g), _d(bg, dim), pre=pre, sway=sway)

def FACECUT(t, img, bg, x=672, y=930, h=780, z=(1.0, 1.08), fl=False, alpha=1., g="auto", dim=.6, fx=(), rot=None):
    shot(t, bg, push(z[0], z[1], (.5, .5)), [lambda f, M, t_: cutout(f, M, img, x, y, h, flip=fl, alpha=alpha, shadow=0, rot=rot(t_) if rot else 0)], list(fx), _g(bg, g), dim)

def SIL(x, y, h, t0, t1=None, a=.6, rot=None):
    """saya: dheere ubharta, chahe to jhoolta (aahat)"""
    return lambda f, M, t: cutout(f, M, SILIMG, x, y, h, alpha=a * ss(t0, t0 + 1.2, t) * (1 - (ss(t1, t1 + .4, t) if t1 else 0)), shadow=0, light=(1, 1, 1), rot=rot(t) if rot else 0)

def FLASHSIL(x, y, h, t0, dur=.45, a=.55):
    """ek pal ki jhalak (chhoti aahat): sirf dur sec"""
    return lambda f, M, t: cutout(f, M, SILIMG, x, y, h, alpha=a * ss(t0, t0 + .06, t) * (1 - ss(t0 + dur - .1, t0 + dur, t)), shadow=0, light=(1, 1, 1))

def WALKP(base, path, s0, s1, t0, dur, sp=-.4, H=640, flip=False, alpha=None, per=None):
    """asal cycle RAASTE ki line par (raasta usool)"""
    n, pr = (4, per or (.1 if base.endswith("run") else .15))
    return lambda f, M, t: (lambda q: cutout(f, M, cyc(base, n, pr, t), q[0], q[1], H * q[2], flip=flip, alpha=alpha(t) if alpha else 1.))(path(lerp(s0, s1, np.clip((t - t0) / dur, 0, 1)), sp))

def WALKL(base, x0, x1, y, h, t0, dur, flip=False, per=None):
    """lateral raasta (khula kamra/sadak): baayen-daayen theek"""
    pr = per or (.1 if base.endswith("run") else .15)
    return lambda f, M, t: cutout(f, M, cyc(base, 4, pr, t), lerp(x0, x1, np.clip((t - t0) / dur, 0, 1)), y, h, flip=flip)

def REG(lines, t0, step=1.3, circ=None, tc=None, size=40, x=470, y=260, dy=62):
    """register par likhai ubharti (roman), circ = kis line ke gird laal gol"""
    def a(f, M, t):
        u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
        try: F = ImageFont.truetype("C:/Windows/Fonts/segoepr.ttf" if os.name == "nt" else FONT, size)
        except Exception: F = ImageFont.truetype(FONT, size)
        boxes = []
        for k, s_ in enumerate(lines):
            if t < t0 + k * step: break
            X_, Y_ = C.to_screen(M, x, y + k * dy); bb = d.textbbox((X_, Y_), s_, font=F); boxes.append(bb)
            d.rectangle((bb[0] - 10, bb[1] - 6, bb[2] + 10, bb[3] + 6), fill=(200, 184, 150)); d.text((X_, Y_), s_, font=F, fill=(25, 15, 12))
        o = np.array(u)[..., ::-1].astype(np.float32)
        if circ is not None and tc is not None and t > tc and circ < len(boxes):
            bb = boxes[circ]; p = min(1, (t - tc) / .5); cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            cv2.ellipse(o, (int(cx), int(cy)), (int((bb[2] - bb[0]) * .62), int((bb[3] - bb[1]) * 1.1)), -3, 0, 360 * p, (30, 30, 200), 4, cv2.LINE_AA)
        return o
    return a

def TITLE(text, t0):
    def a(f, M, t):
        f = f * 0.05; u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
        F = ImageFont.truetype(FONT, 170); k = min(1, (t - t0) / .4)
        d.text((W / 2, H / 2), text, font=F, fill=(int(215 * k), int(35 * k), int(35 * k)), anchor="mm")
        return np.array(u)[..., ::-1].astype(np.float32)
    return a

SILIMG = "jamna_khara_sil"
TR, BLK = [], []
def tr(kind, t, *o): TR.append((t,) + (kind,) + o)
KK = lambda k: CUE[k]

MVP, MNEAR = (690, 470), (640, 760); GVP, GNEAR = (672, 520), (672, 760)
mpath = lambda s_, sp=0.: BG.depth_point(MVP, MNEAR, s_, sp)
gpath = lambda s_, sp=0.: BG.depth_point(GVP, GNEAR, s_, sp)
def SCUT(t, img, bg, x=672, y=745, h=430, z=(1.0, 1.08), fl=False, dim=None, g="auto", fx=(), rot=None, alpha=1., lift=0., extra=()):
    """kirdar/bhoot ki asal pose tasveer (rigid) manzar mein"""
    shot(t, bg, push(z[0], z[1], (.5, .55)), list(extra) + [lambda f, M, t_: cutout(f, M, img, x, y, h, flip=fl, rot=rot(t_) if rot else 0, alpha=alpha, lift=lift)], _f(bg, fx), _g(bg, g), _d(bg, dim))

KVP, KNEAR = (620, 340), (440, 760)
kpath = lambda s_, sp=0.: BG.depth_point(KVP, KNEAR, s_, sp)

# ================================================================ 0 JHALAK
INS(0, "khirki_pov", 1.0, 1.1, g="night", dim=.8)
INS(w_("0.1", "aur"), "rehat_raat2", 1.0, 1.12, g="night", acts=[SIL(980, 520, 260, w_("0.1", "aur"), None, .3)])
INS(a_("0.2", -.1), "sc_sote", 1.0, 1.08, g="night", dim=.75)
SOLO(a_("0.3", -.1), "kotha_raat", "laajo", items=[("tremble", a_("0.3", 1), None, {"amp": .4})], z=2.3, dim=.6, nerv=.9, fx=[FXunder(640, 420, .5)])
INS(KK("s0") - .05, "k_khirki", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s0")], 1.3), g="night", fx=[FXspeed(KK("s0"))])
TT = e_("0.4", .5)
INS(TT, "kotha_raat", acts=[TITLE("REHAT", TT)], g=None, dim=1.)
BLK += [(e_("0.4", .1), TT)]

# ================================================================ 1 JOGIWAS, KUAN
tr("lights_out", a_("1.1", -.7), (W * .5, H * .3))
WIDE(a_("1.1", -.1), "khet_raasta", [WALKP("laajo_walk", kpath, .95, .6, a_("1.1"), 6, -.2, 560)], 1.0, 1.06)
INS(a_("1.2", -.1), "i_angootha", 1.0, 1.15)
SOLO(w_("1.2", "laajo"), "khet_raasta", "laajo", look=(.4, .3), z=2.3, mood="sad")
INS(a_("1.3", -.1), "rehat_din", 1.0, 1.08)
WIDE(w_("1.3", "din"), "rehat_din", [WALKL("bail_walk" if os.path.exists("c_bail_walk_1.npy") else "laajo_walk", 300, 520, 740, 380, w_("1.3", "din"), 4)] if os.path.exists("c_bail_walk_1.npy") else [K_("bail_chalna", 420, 740, 380)], 1.0, 1.06)
INS(a_("1.4", -.1), "sc_ghara", 1.0, 1.08)
OTS(w_("1.4", "paani"), "rehat_din", "laajo", "janki", 1, nerv=.3)
OTS(a_("1.5", -.1), "rehat_din", "janki", "laajo", -1, nerv=.1, mood="sad")
INS(w_("1.5", "tab"), "kuan_andar", 1.0, 1.15, g="sick", dim=.8)
INS(a_("1.6", -.1), "kuan_andar", 1.1, 1.25, g="sick", dim=.8, acts=[FLASHSIL(700, 600, 300, KK("k0"), .9, .5)])
INS(w_("1.6", "aur", 1), "k_aks", 1.0, 1.15, g="sick")
SOLO(a_("1.7", -.1), "rehat_din", "laajo", items=[("look_back", a_("1.7", .2), None, {"side": "r"})], z=2.2, nerv=.8, mood="fear")
SCUT(w_("1.7", "magar"), "laajo_dari", "rehat_din", 640, 745, 440)

# ================================================================ 2 AANGAN: TAANE, USOOL
tr("ink", a_("2.1", -.6))
INS(a_("2.1", -.1), "sc_hookah", 1.0, 1.08)
OTS(w_("2.1", "shehar"), "aangan_shaam", "lakh", "laajo", 1, nerv=.1)
OTS(a_("2.2", -.1), "aangan_shaam", "janki", "laajo", 1, nerv=.2)
INS(w_("2.2", "saat"), "aangan_shaam", 1.1, 1.2, acts=[K_("janki_ishara", 600, 740, 440)])
OTS(a_("2.3", -.1), "aangan_shaam", "laajo", "lakh", -1, nerv=.4)
OTS(a_("2.4", -.1), "aangan_shaam", "lakh", "laajo", 1, nerv=0)

# ================================================================ 3 THAMBA, PEHLI RAAT
tr("lights_out", a_("3.1", -.7), (W * .25, H * .3))
INS(a_("3.1", -.1), "i_thamba", 1.0, 1.15, g="night")
OTS(w_("3.1", "jaise"), "kotha_raat", "laajo", "janki", 1, nerv=.4, dim=.8)
OTS(a_("3.2", -.1), "kotha_raat", "janki", "laajo", -1, nerv=.1, dim=.8)
INS(w_("3.2", "ghar"), "i_thamba", 1.1, 1.2, g="night")
OTS(w_("3.2", "bekaar"), "kotha_raat", "janki", "laajo", -1, nerv=.2, dim=.8, mood="angry")
INS(a_("3.3", -.1), "sc_sote", 1.0, 1.08, g="night", dim=.7)
SOLO(w_("3.3", "laajo"), "kotha_raat", "laajo", z=2.4, dim=.6, nerv=.6, mood="fear")
SOLO(a_("3.4", -.1), "kotha_raat", "laajo", items=[("look_at", KK("k2") - .3, None, {"x": .5, "y": 1})], z=2.6, dim=.55, nerv=.9, mood="fear")
INS(KK("k2"), "sc_sote", 1.12, 1.2, g="night", dim=.65)
INS(a_("3.5", -.1), "kotha_din", 1.0, 1.08, g=None)
INS(KK("k3") - .3, "i_nishan", 1.0, 1.2, g=None)
OTS(a_("3.6", -.1), "kotha_din", "janki", "laajo", 1, nerv=.5, mood="neutral")

# ================================================================ 4 JODHA KI MAUT
tr("ink", a_("4.1", -.6))
INS(a_("4.1", -.1), "sc_jodha", 1.0, 1.1)
INS(a_("4.2", -.1), "i_matka", 1.0, 1.2, cam=shk(push(1.0, 1.2), [KK("s1")], .8))
INS(w_("4.2", "teesre"), "i_matka", 1.2, 1.3)
INS(a_("4.3", -.1), "k_jodha", 1.0, 1.15)
INS(KK("s2") - .05, "k_pahiya", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s2")], 1.3), fx=[FXspeed(KK("s2"))])
FACECUT(a_("4.5", -.1), "jamna_cu3", "rehat_din", dim=.6)
FACECUT(w_("4.5", "chehre"), "jamna_cheekh", "rehat_din", z=(1.05, 1.2), dim=.55)
WIDE(a_("4.6", -.1), "rehat_din", [WALKL("lakh_run", 200, 600, 740, 430, a_("4.6"), 1.8)], 1.0, 1.05)
SOLO(w_("4.6", "ullu"), "rehat_din", "lakh", items=[("point", w_("4.6", "ullu"), None, {"side": "l", "ang": 90})], z=2.0, nerv=.9, mood="fear")
WIDE(a_("4.7", -.1), "rehat_din", [K_("ullu_d", 760, 330, 160, shadow=0)], 1.1, 1.25, (.55, .45))
INS(w_("4.7", "jodha", 1), "kuan_andar", 1.0, 1.15, g="sick", fx=[FXblood(w_("4.7", "jodha", 1), 672, 200)])
OTS(a_("4.8", -.1), "rehat_din", "laajo", "janki", 1, nerv=.6, mood="fear")
OTS(a_("4.9", -.1), "rehat_din", "janki", "laajo", -1, nerv=.2, mood="angry")
INS(a_("4.10", -.1), "sc_kalai", 1.0, 1.1)
OTS(w_("4.10", "jodha"), "aangan_shaam", "lakh", "laajo", 1, nerv=.2)
SOLO(a_("4.11", -.1), "aangan_shaam", "lakh", items=[("tremble", a_("4.11"), None, {"amp": .3}), ("look_at", w_("4.11", "kotha"), None, {"x": -1})], z=2.3, nerv=.8, mood="fear")
INS(w_("4.11", "aur"), "kotha_din", 1.0, 1.1)

# ================================================================ 5 DOOSRI RAAT: THAMBA HILTA
tr("lights_out", a_("5.1", -.7), (W * .25, H * .3))
INS(a_("5.1", -.1), "kotha_raat", 1.0, 1.06, g="night", dim=.7, acts=[P_("laajo", 900, 745, 420, seed=1, nerv=.7, mood="fear")])
SOLO(w_("5.1", "charr"), "kotha_raat", "laajo", z=2.4, dim=.6, nerv=.8, mood="fear")
INS(a_("5.2", -.1), "i_thamba", 1.0, 1.2, g="night", cam=shk(push(1.0, 1.2), [KK("k5"), KK("k5") + .6], .5))
SOLO(w_("5.2", "farsh"), "kotha_raat", "laajo", items=[("tremble", w_("5.2", "farsh"), None)], z=2.5, dim=.55, nerv=.9, mood="fear")
INS(w_("5.2", "thambe"), "i_thamba", 1.05, 1.25, g="night", cam=shk(push(1.05, 1.25), [w_("5.2", "ghoomna")], .6))
OTS(a_("5.3", -.1), "kotha_raat", "laajo", "janki", 1, nerv=1, dim=.7, items=[("tremble", a_("5.3"), None)])
OTS(a_("5.4", -.1), "kotha_raat", "janki", "laajo", -1, nerv=.8, dim=.7, mood="fear")
SOLO(a_("5.5", -.1), "kotha_raat", "laajo", items=[("freeze", a_("5.5"), None)], z=2.7, dim=.5, nerv=0, mood="fear")
INS(KK("s3") - .3, "khirki_pov2", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s3")], .7), g="night")
FACECUT(a_("5.7", -.1), "jamna_side", "khirki_pov2", x=760, fl=True, dim=.55)
OTS(a_("5.8", -.1), "kotha_raat", "laajo", "janki", 1, nerv=1, dim=.7, mood="fear")
SOLO(w_("5.8", "aap", 1), "kotha_raat", "janki", z=2.4, dim=.65, nerv=.9, mood="fear")

# ================================================================ 6 LAKEER, TASVEER
tr("ink", a_("6.1", -.6))
INS(a_("6.1", -.1), "ret_lakeer", 1.0, 1.15)
OTS(a_("6.2", -.1), "ret_lakeer", "laajo", "janki", 1, nerv=.5, items=[("point", w_("6.2", "ulti"), None, {"side": "l", "ang": 60})])
OTS(a_("6.3", -.1), "ret_lakeer", "janki", "laajo", -1, nerv=.5)
WIDE(a_("6.4", -.1), "sandook", [WALKL("laajo_walk", 900, 600, 740, 420, a_("6.4"), 3, flip=True)], 1.0, 1.05)
INS(w_("6.4", "ek", 1), "i_tasveer", 1.0, 1.15, acts=[FLASHSIL(1100, 500, 180, KK("k7"), .5, .35)])
INS(a_("6.5", -.1), "i_chooriyan", 1.0, 1.15)
INS(a_("6.6", -.1), "sc_sandook", 1.0, 1.08)
OTS(w_("6.6", "jamna"), "sandook", "janki", "laajo", 1, nerv=.4, mood="sad")
OTS(a_("6.7", -.1), "sandook", "laajo", "janki", -1, nerv=.4)
OTS(a_("6.8", -.1), "sandook", "janki", "laajo", 1, nerv=.3, mood="sad")

# ================================================================ 7 DHAAGA, FARSH KE NEECHE
INS(a_("7.1", -.1), "sc_dhaaga", 1.0, 1.08)
INS(w_("7.1", "aur", 1), "i_dhaaga", 1.0, 1.15)
OTS(a_("7.2", -.1), "aangan_shaam", "lakh", "laajo", 1, nerv=.3)
tr("lights_out", a_("7.3", -.7), (W * .25, H * .3))
INS(a_("7.3", -.1), "kotha_raat", 1.0, 1.06, g="night", dim=.65, acts=[K_("laajo_sona" if os.path.exists("c_laajo_sona.npy") else "laajo_karwat", 640, 745, 220)])
SOLO(a_("7.4", -.1), "kotha_raat", "laajo", z=2.6, dim=.55, nerv=.3, mood="neutral")
INS(KK("k8") - .3, "daraar", 1.0, 1.15, g="night", cam=shk(push(1.0, 1.15), [KK("k8"), KK("k8") + .45, KK("k8") + .9], .5))
INS(w_("7.5", "aur", 1), "i_paani", 1.0, 1.2, g="night")
INS(a_("7.6", -.1), "sc_khaali", 1.0, 1.1, g="night", dim=.7)

# ================================================================ 8 JANKI KUAN MEIN
tr("ink", a_("8.1", -.6))
WIDE(a_("8.1", -.1), "rehat_raat", [WALKL("laajo_run", 150, 560, 740, 420, a_("8.1"), 2)], 1.0, 1.06)
INS(w_("8.1", "janki"), "sc_neend", 1.0, 1.1, g="night")
SOLO(a_("8.2", -.05), "rehat_raat", "laajo", items=[("reach", a_("8.2"), None, {"side": "l"})], z=2.0, nerv=1, mood="fear")
SCUT(KK("s4") - .05, "jamna_baazu", "rehat_raat", 600, 760, 560, dim=.6, fx=[FXspeed(KK("s4"))])
SH[-1]["cam"] = shk(push(1.0, 1.08), [KK("s4")], 1.3)
INS(w_("8.3", "us"), "sc_neend", 1.1, 1.2, g="night")
INS(KK("s5") - .05, "k_chooriyan", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s5")], 1.2), fx=[FXblood(w_("8.4", "khoon"), 672, 300)], g="night")
WIDE(a_("8.5", -.1), "rehat_raat", [K_("lakh_hamla", 600, 745, 440)], 1.0, 1.06)
OTS(a_("8.6", -.1), "rehat_raat", "lakh", "janki", 1, nerv=.7, items=[("point", w_("8.6", "kuan"), None, {"side": "l", "ang": 70})])

# ================================================================ 9 SACH KI TALAASH
tr("ink", a_("9.1", -.6))
INS(a_("9.1", -.1), "sc_patti", 1.0, 1.08)
OTS(a_("9.2", -.1), "aangan_shaam", "laajo", "janki", 1, nerv=.3)
OTS(a_("9.3", -.1), "aangan_shaam", "janki", "laajo", -1, nerv=.6, mood="fear")
WIDE(a_("9.4", -.1), "kotha_din", [WALKL("laajo_walk", 300, 560, 745, 420, a_("9.4"), 2.5)], 1.0, 1.05)
SCUT(w_("9.4", "thambe"), "laajo_ghutna", "kotha_din", 620, 745, 330, extra=[FLASHSIL(760, 745, 120, KK("k9"), .5, .4)])
SOLO(a_("9.5", -.05), "kotha_din", "lakh", items=[("point", a_("9.5"), None, {"side": "l", "ang": 80})], z=2.0, nerv=.4)
INS(a_("9.6", -.1), "sc_thodi", 1.0, 1.08)
OTS(w_("9.6", "teri"), "kotha_din", "lakh", "laajo", 1, nerv=0)
INS(a_("9.7", -.1), "kotha_din", 1.0, 1.06)
WIDE(w_("9.7", "woh", 1), "kotha_din", [K_("ullu_b", 500, 300, 150, shadow=0)], 1.15, 1.3, (.4, .35))

# ================================================================ 10 KUAN BAND, THAMBA GHOOMTA
SOLO(a_("10.1", -.1), "kotha_raat", "laajo", z=2.3, dim=.7, nerv=.2, mood="angry")
INS(a_("10.2", -.1), "i_hasiya", 1.0, 1.15, g="night")
INS(w_("10.2", "phir"), "rehat_band", 1.0, 1.08, g="night", acts=[K_("laajo_jhukna", 520, 745, 420)])
SOLO(a_("10.3", -.1), "rehat_band", "laajo", z=2.2, dim=.75, nerv=.1, mood="angry")
INS(a_("10.4", -.1), "rehat_band", 1.0, 1.08, g="night", acts=[P_("laajo", 520, 745, 420, seed=1, mood="smile")])
INS(a_("10.5", -.1), "sc_sote", 1.0, 1.08, g="night", dim=.7)
INS(a_("10.6", -.1), "i_thamba", 1.0, 1.2, g="night", cam=shk(push(1.0, 1.2), [a_("10.6", 1), a_("10.6", 3)], .6), acts=[lambda f, M, t: f])
SOLO(w_("10.6", "kamre"), "kotha_raat", "laajo", items=[("tremble", w_("10.6", "kamre"), None)], z=2.5, dim=.55, nerv=.9, mood="fear")
INS(w_("10.6", "mota"), "i_thamba", 1.05, 1.25, g="night", cam=shk(push(1.05, 1.25), [w_("10.6", "ghoom")], .6))
INS(KK("s6") - .05, "daraar", 1.0, 1.2, cam=shk(push(1.0, 1.2), [KK("s6")], 1.2), g="night", fx=[FXspeed(KK("s6"))])
SOLO(a_("10.8", -.1), "kotha_raat", "laajo", look=(-.6, .3), z=2.3, dim=.6, nerv=.5, mood="fear")
INS(w_("10.8", "bistar"), "i_rassi", 1.0, 1.15, g="night")
SOLO(w_("10.8", "lamba"), "kotha_raat", "laajo", look=(.2, 1), z=2.4, dim=.6, nerv=.8, mood="fear")
INS(a_("10.9", -.1), "i_nishan", 1.0, 1.15, g="night")
INS(w_("10.9", "takiye"), "sc_sote", 1.12, 1.2, g="night", dim=.65)
INS(w_("10.9", "aur", 1), "aangan_raat", 1.0, 1.08, g="night", acts=[K_("lakh_khara", 900, 745, 400, light=(.6, .6, .7))])
SOLO(a_("10.10", -.1), "kotha_raat", "laajo", items=[("freeze", a_("10.10"), None)], z=2.4, dim=.6, nerv=0, mood="fear")
SOLO(a_("10.11", -.1), "kotha_raat", "laajo", look=(0, .5), z=2.8, dim=.55, nerv=0, mood="fear")

# ================================================================ 11 JAMNA KA SACH, LAKHPAT KI MAUT
tr("ink", a_("11.1", -.6))
INS(a_("11.1", -.1), "fb_kuan", 1.0, 1.1, g="sepia")
INS(w_("11.1", "ek"), "k_fb", 1.0, 1.15, g="sepia")
INS(a_("11.2", -.1), "fb_bhara", 1.0, 1.1, g="sepia", acts=[K_("lakh_khara", 900, 745, 420, light=(.8, .7, .55))])
INS(a_("11.3", -.1), "i_thamba", 1.0, 1.15, g="sepia", acts=[K_("jamna_khara", 380, 745, 420, light=(.8, .7, .55))])
INS(w_("11.3", "aur"), "fb_kuan", 1.0, 1.08, g="sepia", acts=[K_("lakh_khara", 880, 745, 420, light=(.8, .7, .55))])
INS(a_("11.4", -.1), "daraar", 1.1, 1.25, g="night", cam=shk(push(1.1, 1.25), [w_("11.4", "cheekh")], .8))
INS(a_("11.5", -.1), "kuan_andar", 1.0, 1.15, g="sick", acts=[K_("janki_zameen" if os.path.exists("c_janki_zameen.npy") else "janki_dara", 672, 700, 260, light=(.6, .65, .6))])
SOLO(a_("11.6", -.05), "kotha_raat", "laajo", items=[("reach", a_("11.6"), None, {"side": "l"})], z=2.0, dim=.6, nerv=1, mood="fear")
INS(KK("s7") - .05, "k_jamna_laajo", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s7")], 1.3), g="night", fx=[FXspeed(KK("s7"))])
FACECUT(w_("11.7", "chehra"), "jamna_cu1", "kotha_raat", dim=.5)
FACECUT(a_("11.8", -.1), "jamna_cheekh", "kotha_raat", z=(1.05, 1.18), dim=.5)
WIDE(a_("11.9", -.1), "kotha_raat", [WALKL("lakh_walk", 1250, 900, 745, 440, a_("11.9"), 2.5, flip=True)], 1.0, 1.05, dim=.65)
INS(w_("11.9", "us"), "sc_mashaal", 1.0, 1.1, g="night")
SOLO(a_("11.10", -.1), "kotha_raat", "lakh", items=[("recoil", a_("11.10"), None, {"dist": 25}), ("tremble", a_("11.10"), None)], z=2.1, dim=.65, nerv=1, mood="fear")
INS(KK("s8") - .05, "k_lakh_gala", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s8")], 1.3), g="night", fx=[FXspeed(KK("s8")), FXblood(w_("11.11", "khoon"), 672, 330)])
INS(a_("11.12", -.1), "k_lakh_daraar", 1.0, 1.15, g="night")

# ================================================================ 12 THAMBA UKHARNA
WIDE(a_("12.1", -.1), "kotha_raat", [K_("jamna_reng", 520, 745, 420), P_("laajo", 950, 745, 420, seed=1, nerv=1, mood="fear")], 1.0, 1.06, dim=.6)
SOLO(a_("12.2", -.1), "kotha_raat", "laajo", look=(-.6, -.3), z=2.3, dim=.6, nerv=.5, mood="fear")
WIDE(a_("12.3", -.1), "aangan_raat", [WALKL("laajo_run", 300, 800, 745, 420, a_("12.3"), 2)], 1.0, 1.05)
INS(w_("12.3", "aangan"), "sc_bail", 1.0, 1.08, g="night")
INS(w_("12.3", "aur", 1), "i_bailrassi", 1.0, 1.15, g="night")
FACECUT(a_("12.4", -.1), "jamna_cheekh", "kotha_raat", z=(1.0, 1.15), dim=.5)
INS(a_("12.5", -.1), "k_takhna", 1.0, 1.15, g="night")
INS(w_("12.5", "magar"), "i_takhna", 1.0, 1.15, g="night")
SOLO(a_("12.6", -.05), "kotha_raat", "laajo", items=[("scream", a_("12.6"), e_("12.6"))], z=2.0, dim=.6, mood="angry")
INS(a_("12.7", -.1), "k_thamba", 1.0, 1.15, g="night", cam=shk(push(1.0, 1.15), [w_("12.7", "ukhar")], 1.))
INS(KK("s9") - .05, "kotha_girta", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s9")], 1.4), g="night", fx=[FXspeed(KK("s9"))])
INS(w_("12.8", "jamna"), "k_chhat", 1.0, 1.15, g="night")
INS(a_("12.9", -.1), "malba_subah", 1.0, 1.08, g="night", dim=.7)
INS(w_("12.9", "aur", 1), "i_haath_malba", 1.0, 1.15, g="night")
INS(a_("12.10", -.1), "k_tukre", 1.0, 1.15, g="night")
INS(a_("12.11", -.1), "malba_subah", 1.05, 1.12, g=None)

# ================================================================ 13 SUBAH
tr("ink", a_("13.1", -.6))
INS(a_("13.1", -.1), "sc_malba", 1.0, 1.08)
OTS(a_("13.2", -.1), "malba_subah", "janki", "laajo", 1, nerv=.2, mood="sad")
OTS(a_("13.3", -.1), "malba_subah", "laajo", "janki", -1, nerv=.1, mood="sad")
INS(a_("13.4", -.1), "i_takhna", 1.0, 1.15)
WIDE(w_("13.4", "us"), "khet_raasta", [WALKP("laajo_walk", kpath, .6, .95, w_("13.4", "us"), 5, -.2, 560, flip=True)], 1.0, 1.06)
INS(a_("13.5", -.1), "rehat_aakhir", 1.0, 1.08, g="night")
WIDE(w_("13.5", "aur", 1), "rehat_aakhir", [K_("ullu_d", 700, 330, 160, shadow=0), FLASHSIL(1100, 600, 200, KK("k11"), .6, .3)], 1.1, 1.22, (.55, .45), g="night")
WIDE(a_("13.6", -.1), "khet_raasta", [WALKP("laajo_walk", kpath, .7, .45, a_("13.6"), 6, -.2, 560)], 1.06, 1.0, dim=lambda t: .9 - .5 * ss(e_("13.6"), D["dur"], t))
