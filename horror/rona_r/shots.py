# RONA (dobara, rig_lib pattern 2026-12-28). Har line ke shots. Usool: zero extra harkat, har manzar mein banda/harkat,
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

SEED = dict(bashir=1, ghazala=3, bakht=2, gamoo=4)
PEETH = dict(bashir="bashir_peeth", ghazala="ghazala_peeth", bakht="bakht_peeth", gamoo="gamoo_peeth", rona="rona_peeth")
GR = dict(kamra_raat="night", kamra_aakhir="night", darwaza_raat="night", gali_raat="night", ganna_andar="sick", mendh="night", tahli="night", tahli_jali=None,
          bhatti_raat="night", bhatti_shaam=None, aangan=None, aangan_subah=None, sehan=None, khaat_din=None, khet_din=None, kamra_din=None, hosp=None, shaadi84="sepia", bhatti84="sepia")
DIMB = dict(kamra_raat=.75, kamra_aakhir=.7, darwaza_raat=.75, gali_raat=.7, ganna_andar=.65, mendh=.7, tahli=.7, bhatti_raat=.8)
FXB = dict(kamra_raat=[FXmotes], ganna_andar=[FXfog], mendh=[FXfog], tahli=[FXfog], gali_raat=[FXfog], darwaza_raat=[FXmotes], bhatti_raat=[FXmotes])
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

SILIMG = "rona_khara_sil"
TR, BLK = [], []
def tr(kind, t, *o): TR.append((t,) + (kind,) + o)
KK = lambda k: CUE[k]

MVP, MNEAR = (690, 470), (640, 760); GVP, GNEAR = (672, 520), (672, 760)
mpath = lambda s_, sp=0.: BG.depth_point(MVP, MNEAR, s_, sp)
gpath = lambda s_, sp=0.: BG.depth_point(GVP, GNEAR, s_, sp)
def SCUT(t, img, bg, x=672, y=745, h=430, z=(1.0, 1.08), fl=False, dim=None, g="auto", fx=(), rot=None, alpha=1., lift=0., extra=()):
    """kirdar/bhoot ki asal pose tasveer (rigid) manzar mein"""
    shot(t, bg, push(z[0], z[1], (.5, .55)), list(extra) + [lambda f, M, t_: cutout(f, M, img, x, y, h, flip=fl, rot=rot(t_) if rot else 0, alpha=alpha, lift=lift)], _f(bg, fx), _g(bg, g), _d(bg, dim))

# ================================================================ 0 JHALAK
WIDE(0, "kamra_raat", [K_("ghazala_jhukna", 640, 745, 440)], 1.0, 1.1, (.45, .55), dim=.7)
SCUT(w_("0.1", "bacha"), "bacha_ghoor", "kamra_raat", 672, 760, 380, z=(1.2, 1.3), dim=.6)
SOLO(w_("0.1", "aur"), "kamra_raat", "ghazala", items=[("freeze", w_("0.1", "aur"), None)], z=2.4, dim=.6, mood="fear", fx=[FXunder(640, 420, .5)])
SOLO(a_("0.2", -.1), "kamra_raat", "ghazala", items=[("recoil", a_("0.2"), None, {"dist": 20}), ("cover_mouth", a_("0.2", .3), None)], z=2.1, dim=.6, mood="fear")
INS(e_("0.2", .2), "i_palna", 1.0, 1.15, g="night", dim=.6)
SCUT(w_("0.3", "taali"), "bacha_taali", "kamra_raat", 672, 760, 380, z=(1.2, 1.3), dim=.55)
SCUT(KK("s0") - .05, "khol_palna", "kamra_raat", 672, 760, 560, z=(1.0, 1.18), dim=.5, fx=[FXspeed(KK("s0"))])
SH[-1]["cam"] = shk(push(1.0, 1.18), [KK("s0")], 1.3)
TT = e_("0.3", .5)
INS(TT, "kamra_raat", acts=[TITLE("RONA", TT)], g=None, dim=1.)
BLK += [(e_("0.3", .1), TT)]

# ================================================================ 1 KHET, AANGAN, TAANE
tr("lights_out", a_("1.1", -.7), (W * .5, H * .3))
INS(a_("1.1", -.1), "khet_din", 1.0, 1.1)
WIDE(w_("1.1", "isi"), "aangan", [WALKL("bashir_walk", 200, 560, 740, 430, w_("1.1", "isi"), 4)], 1.0, 1.06)
WIDE(w_("1.1", "aur", 1), "aangan", [K_("ghazala_khana", 900, 740, 380)], 1.04, 1.1, (.6, .55))
OTS(a_("1.2", -.1), "aangan", "bakht", "ghazala", 1, items=[("gesture_talk", a_("1.2"), e_("1.2"), {"side": "l", "beats": [w_("1.2", "saat"), w_("1.2", "pota")]})], nerv=.1)
INS(w_("1.2", "baanjh"), "sc_taane", 1.0, 1.1)
OTS(a_("1.3", -.1), "aangan", "ghazala", "bakht", -1, items=[("gesture_talk", a_("1.3"), e_("1.3"), {"side": "r", "beats": [w_("1.3", "peer"), w_("1.3", "sab")]})], nerv=.5, mood="sad")
INS(a_("1.4", -.1), "i_dhaage7", 1.0, 1.15, acts=[FLASHSIL(1100, 500, 160, KK("k0"), .5, .4)])
SOLO(w_("1.4", "ghazala", 1), "aangan", "ghazala", look=(.4, .3), z=2.4, mood="sad")

# ================================================================ 2 BHATTI
tr("ink", a_("2.1", -.6))
OTS(a_("2.1", -.1), "bhatti_shaam", "bashir", "bakht", 1, items=[("point", w_("2.1", "bhatti"), None, {"side": "l", "ang": 70})], nerv=.2, mood="smile")
OTS(a_("2.2", -.1), "bhatti_shaam", "bakht", "bashir", -1, items=[("shake_head", a_("2.2"), None, {"n": 2})], nerv=.2)
SOLO(w_("2.2", "chalees"), "bhatti_shaam", "bakht", look=(.5, 0), z=2.4, nerv=0)

# ================================================================ 3 RAAT, KHET, TAHLI, BACHA
tr("lights_out", a_("3.1", -.7), (W * .3, H * .3))
WIDE(a_("3.1", -.1), "darwaza_raat", [P_("ghazala", 560, 745, 440, look=(.6, 0), seed=3, mood="neutral")], 1.0, 1.05)
INS(w_("3.1", "haath"), "i_katora", 1.0, 1.15, g="night")
OTS(a_("3.2", -.1), "darwaza_raat", "ghazala", "bashir", 1, nerv=.5, mood="smile")
WIDE(a_("3.3", -.1), "mendh", [WALKP("bashir_walk", mpath, .95, .62, a_("3.3"), 4, -.45, 600)], 1.0, 1.06)
SOLO(w_("3.3", "patla"), "mendh", "bashir", items=[("look_back", w_("3.3", "patla"), None, {"side": "r"})], z=2.3, nerv=.8)
WIDE(KK("k1") - .5, "ganna_andar", [FLASHSIL(760, 640, 300, KK("k1"), .5, .5)], 1.1, 1.25, (.55, .55))
OTS(a_("3.4", -.1), "mendh", "gamoo", "bashir", 1, nerv=.2, mood="neutral")
OTS(a_("3.5", -.1), "mendh", "bashir", "gamoo", -1, nerv=.4)
WIDE(a_("3.6", -.1), "tahli", [WALKL("bashir_walk", 200, 480, 735, 430, a_("3.6"), 4)], 1.0, 1.06)
INS(w_("3.6", "tahli", 1), "i_tahli_bacha", 1.0, 1.15)
WIDE(w_("3.6", "aur", 2), "tahli", [K_("bashir_jhukna", 560, 735, 420), K_("bacha_sota", 760, 735, 120)], 1.0, 1.06)
SCUT(a_("3.7", -.1), "bacha_ghoor", "tahli", 672, 760, 380, z=(1.2, 1.32), dim=.6)
WIDE(KK("k2") - .3, "ganna_andar", [FLASHSIL(600, 680, 360, KK("k2"), .7, .5)], 1.2, 1.4, (.5, .55))
SCUT(a_("3.8", -.05), "bacha_ghoor", "tahli", 672, 760, 380, z=(1.3, 1.45), dim=.55)
WIDE(a_("3.9", -.1), "aangan", [WALKL("bashir_walk", 150, 520, 740, 430, a_("3.9"), 4)], 1.0, 1.06, dim=.6, g="night")
OTS(a_("3.10", -.1), "aangan", "ghazala", "bashir", 1, nerv=.3, dim=.7, g="night", mood="smile")
OTS(a_("3.11", -.1), "aangan", "bakht", "bashir", -1, items=[("point", w_("3.11", "wapas"), None, {"side": "r", "ang": 70})], nerv=.2, dim=.7, g="night")
OTS(a_("3.12", -.1), "aangan", "ghazala", "bakht", 1, nerv=.2, dim=.7, g="night", mood="angry")

# ================================================================ 4 PEHLI RAAT
tr("ink", a_("4.1", -.6))
INS(a_("4.1", -.1), "sc_doodh", 1.0, 1.1, g="night")
SCUT(w_("4.1", "bacha"), "bacha_ghoor", "kamra_raat", 672, 760, 380, z=(1.15, 1.25), dim=.65)
INS(KK("k3") - .3, "i_dhaaga1", 1.0, 1.2, g="night")
INS(a_("4.2", -.1), "sc_sote", 1.0, 1.08, g="night", dim=.7)
SOLO(w_("4.2", "kamre"), "kamra_raat", "bashir", items=[("freeze", w_("4.2", "kamre"), None)], look=(.7, 0), z=2.3, dim=.55, nerv=1)
INS(w_("4.2", "palna"), "kamra_aakhir", 1.0, 1.15, g="night", dim=.6)
SCUT(w_("4.2", "palne"), "khol_palna", "kamra_raat", 672, 760, 520, z=(1.1, 1.2), dim=.55)
INS(KK("s1") - .05, "sc_kona", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s1")], 1.3), g="night", fx=[FXspeed(KK("s1"))])
SCUT(w_("4.3", "phir"), "rona_matka", "kamra_raat", 900, 745, 560, z=(1.05, 1.12), dim=.5)
INS(w_("4.3", "chehre"), "rona_cu1", 1.0, 1.15, g="night")
INS(w_("4.3", "aankhon"), "rona_cu2", 1.0, 1.2, g="night")
SOLO(a_("4.4", -.05), "kamra_raat", "bashir", items=[("point", a_("4.4"), None, {"side": "r", "ang": 80}), ("tremble", a_("4.4"), None)], z=2.0, dim=.55, nerv=1)
INS(a_("4.5", -.1), "kamra_raat", 1.0, 1.08, acts=[P_("ghazala", 520, 745, 430, look=(.6, 0), seed=3, mood="neutral")], g="night", dim=.75)
SCUT(w_("4.5", "palne"), "bacha_sota", "kamra_raat", 672, 760, 300, z=(1.2, 1.3), dim=.7)
OTS(a_("4.6", -.1), "kamra_raat", "ghazala", "bashir", 1, nerv=.1, dim=.75, mood="neutral")
WIDE(a_("4.7", -.1), "kamra_din", [P_("bashir", 820, 745, 430, look=(-.6, .4), seed=1, mood="fear")], 1.0, 1.06)
INS(w_("4.7", "subah"), "i_ghutne", 1.0, 1.2, g=None)

# ================================================================ 5 GAMOO KI BAAT, HAATH
tr("lights_out", a_("5.1", -.7), (W * .5, H * .3))
INS(a_("5.1", -.1), "sc_gamoo_khaat", 1.0, 1.08)
OTS(w_("5.1", "teen"), "khaat_din", "gamoo", "bashir", 1, nerv=.2, mood="neutral")
SOLO(w_("5.1", "phir"), "khaat_din", "gamoo", look=(.6, .1), z=2.5, nerv=0)
OTS(a_("5.2", -.1), "khaat_din", "bashir", "gamoo", -1, nerv=.6, mood="fear")
OTS(a_("5.3", -.1), "khaat_din", "gamoo", "bashir", 1, nerv=.1)
WIDE(a_("5.4", -.1), "aangan", [WALKL("bakht_walk", 300, 650, 740, 440, a_("5.4"), 4)], 1.0, 1.05)
WIDE(w_("5.4", "ghazala", 1), "aangan", [WALKL("ghazala_run", 1250, 950, 740, 430, w_("5.4", "ghazala", 1), 1.5, flip=True), K_("bakht", 650, 740, 440)], 1.0, 1.05)
OTS(a_("5.5", -.1), "aangan", "ghazala", "bakht", 1, items=[("reach", a_("5.5"), None, {"side": "l"})], nerv=.6, mood="angry")
OTS(a_("5.6", -.1), "aangan", "bakht", "ghazala", -1, items=[("point", w_("5.6", "haath"), None, {"side": "r", "ang": 70})], nerv=.3)
INS(a_("5.7", -.1), "rona_haath", 1.0, 1.2, g="night")
SCUT(w_("5.7", "saaton"), "bacha_taali", "aangan", 672, 760, 380, z=(1.2, 1.3))
OTS(a_("5.8", -.1), "aangan", "ghazala", "bakht", 1, nerv=.2, mood="sad")

# ================================================================ 6 DOOSRI RAAT: NAQAL
tr("ink", a_("6.1", -.6))
INS(a_("6.1", -.1), "i_dhaage5", 1.0, 1.15, g="night")
WIDE(w_("6.1", "aadhi"), "gali_raat", [SIL(900, 700, 520, w_("6.1", "aadhi"), None, .35)], 1.0, 1.1, dim=.6)
WIDE(a_("6.2", -.1), "darwaza_raat", [SIL(1150, 700, 480, a_("6.2"), None, .45, rot=lambda t: 2 * np.sin(t * 2))], 1.15, 1.3, (.75, .5), dim=.6)
SOLO(a_("6.3", -.1), "kamra_raat", "bashir", items=[("look_at", a_("6.3", 1), None, {"x": -1})], z=2.2, dim=.6, nerv=.7)
INS(w_("6.3", "amma"), "sc_bakht_soti", 1.0, 1.1, g="night", dim=.7)
SOLO(a_("6.4", -.1), "kamra_raat", "bashir", items=[("freeze", a_("6.4"), None)], z=2.5, dim=.55, nerv=0, mood="fear")
INS(KK("s2") - .2, "darwaza_raat", 1.2, 1.4, (.35, .5), acts=[FLASHSIL(470, 600, 420, KK("s2") - .05, 1.4, .85)], cam=shk(push(1.2, 1.4, (.35, .5)), [KK("s2")], 1.), g="night", dim=.55)

# ================================================================ 7 SIKURTI KHAAL, LORI, DARANTI
tr("lights_out", a_("7.1", -.7), (W * .4, H * .5))
INS(a_("7.1", -.1), "sehan", 1.0, 1.08, acts=[P_("ghazala", 900, 745, 430, look=(-.6, .3), seed=3, mood="smile")])
SCUT(KK("k6") - .3, "bacha_sikur", "sehan", 672, 760, 380, z=(1.2, 1.32))
OTS(a_("7.2", -.1), "sehan", "ghazala", "bashir", 1, nerv=.3, mood="smile")
INS(a_("7.3", -.1), "sc_lori", 1.0, 1.08, g="night")
SCUT(w_("7.3", "chup"), "bacha_rota", "kamra_raat", 672, 760, 380, z=(1.15, 1.25), dim=.65)
SCUT(a_("7.4", -.1), "ghazala_lori", "kamra_raat", 672, 745, 450, z=(1.0, 1.08), dim=.7)
INS(a_("7.5", -.1), "sc_lori", 1.05, 1.15, g="night")
OTS(a_("7.6", -.1), "kamra_raat", "bashir", "ghazala", 1, nerv=.5, dim=.7)
OTS(a_("7.7", -.1), "kamra_raat", "ghazala", "bashir", -1, nerv=.1, dim=.7, mood="smile")
INS(a_("7.8", -.1), "sc_lori2", 1.0, 1.1, g="night", dim=.75)
INS(w_("7.8", "jis"), "sc_lori2", 1.15, 1.3, (.6, .4), g="night", dim=.7)
INS(a_("7.9", -.1), "sc_daranti", 1.0, 1.08, g="night")
INS(w_("7.9", "ghis"), "i_daranti", 1.0, 1.15, g="night")
OTS(a_("7.10", -.1), "kamra_raat", "ghazala", "bakht", 1, nerv=.4, dim=.7, mood="angry")
OTS(a_("7.11", -.1), "kamra_raat", "bakht", "ghazala", -1, nerv=0, dim=.7)

# ================================================================ 8 GAMOO KI MAUT
tr("ink", a_("8.1", -.6))
WIDE(a_("8.1", -.1), "darwaza_raat", [K_("gamoo_khara", 700, 745, 450)], 1.0, 1.06, dim=.7)
OTS(a_("8.2", -.1), "darwaza_raat", "gamoo", "bashir", 1, nerv=.2)
OTS(a_("8.3", -.1), "darwaza_raat", "ghazala", "gamoo", -1, items=[("point", a_("8.3", .3), None, {"side": "r", "ang": 75})], nerv=.8, mood="angry")
INS(a_("8.4", -.1), "aangan", 1.0, 1.08, g="night", dim=.55, acts=[lambda f, M, t: cutout(f, M, "bacha_reng", lerp(500, 900, np.clip((t - w_("8.4", "rengta")) / 4, 0, 1)), 740, 150)])
WIDE(w_("8.4", "khet"), "mendh", [WALKP("gamoo_walk", mpath, .9, .6, w_("8.4", "khet"), 3.5, -.4, 600)], 1.0, 1.06)
SOLO(a_("8.5", -.1), "ganna_andar", "gamoo", items=[("look_back", a_("8.5"), None, {"side": "l"})], z=2.2, nerv=.8, mood="fear")
WIDE(a_("8.6", -.1), "ganna_andar", [SIL(560, 700, 380, a_("8.6", -.3), None, .55)], 1.1, 1.25, dim=.6)
SOLO(a_("8.7", -.1), "ganna_andar", "gamoo", items=[("tremble", a_("8.7"), None, {"amp": .7})], z=2.0, nerv=1, mood="fear")
SCUT(w_("8.7", "maaf"), "gamoo_ghutna", "ganna_andar", 700, 745, 380, dim=.6)
SCUT(a_("8.8", -.1), "bacha_reng", "ganna_andar", 672, 745, 200, z=(1.2, 1.3), dim=.6)
SCUT(KK("s3") - .05, "rona_phaar", "ganna_andar", 672, 760, 620, z=(1.0, 1.15), dim=.6, fx=[FXspeed(KK("s3"))])
SH[-1]["cam"] = shk(push(1.0, 1.15), [KK("s3")], 1.3)
WIDE(w_("8.8", "aath"), "ganna_andar", [K_("gamoo_dara", 900, 745, 400), K_("rona_khara", 500, 745, 640)], 1.0, 1.06, dim=.6)
INS(w_("8.8", "rona"), "rona_haath", 1.0, 1.15, g="night")
INS(KK("s4") - .05, "k_gamoo", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s4")], 1.3), fx=[FXspeed(KK("s4")), FXblood(w_("8.9", "khoon"), 672, 300)], g="night")
WIDE(a_("8.10", -.1), "ganna_andar", [SIL(672, 720, 440, a_("8.10"), None, .4)], 1.1, 1.3, dim=.55)
INS(a_("8.11", -.1), "i_lalten", 1.0, 1.15, g=None)

# ================================================================ 9 BARKAT KA SACH
tr("ink", a_("9.1", -.6))
SCUT(a_("9.1", -.1), "bacha_silai", "kamra_din", 672, 760, 380, z=(1.15, 1.25), extra=[FLASHSIL(1150, 520, 220, KK("k8"), .5, .35)])
OTS(a_("9.2", -.1), "aangan", "bashir", "bakht", 1, nerv=.4, mood="angry")
OTS(a_("9.3", -.1), "aangan", "bakht", "bashir", -1, nerv=.3, mood="sad")
SCUT(w_("9.3", "shaadiyon"), "barkat_naqal", "shaadi84", 672, 745, 450, g="sepia")
INS(a_("9.4", -.1), "shaadi84", 1.0, 1.08, g="sepia")
SCUT(w_("9.4", "bache"), "barkat_naqal", "shaadi84", 672, 745, 450, z=(1.1, 1.2), g="sepia")
INS(w_("9.4", "sab"), "i_pagri", 1.0, 1.15, g="sepia")
INS(a_("9.5", -.1), "bhatti84", 1.0, 1.1, g="sepia")
SCUT(w_("9.5", "aur", 1), "barkat_darr", "bhatti84", 672, 745, 450, g="sepia")
INS(a_("9.6", -.1), "k_barkat", 1.0, 1.15, g="sepia")
INS(w_("9.6", "sab", 1), "bhatti84", 1.1, 1.2, g="sepia")
OTS(a_("9.7", -.1), "aangan", "bakht", "bashir", 1, nerv=.2, mood="sad")
SOLO(w_("9.7", "isi"), "aangan", "bakht", look=(.5, .2), z=2.5, nerv=0, mood="sad")
OTS(a_("9.8", -.1), "aangan", "bashir", "bakht", -1, items=[("gesture_talk", a_("9.8"), e_("9.8"), {"side": "r", "beats": [w_("9.8", "saat")]})], nerv=.5, mood="angry")
OTS(a_("9.9", -.1), "aangan", "bakht", "bashir", 1, nerv=.1, mood="sad")
SOLO(w_("9.9", "sharm"), "aangan", "bakht", look=(.3, .4), z=2.6, nerv=0, mood="sad")

# ================================================================ 10 TAHLI KO AAG
tr("lights_out", a_("10.1", -.7), (W * .3, H * .5))
INS(a_("10.1", -.1), "kamra_raat", 1.0, 1.06, acts=[P_("ghazala", 520, 745, 430, seed=3, look=(.3, .3), mood="neutral")], g="night", dim=.7)
INS(w_("10.1", "saat"), "i_dhaage5", 1.0, 1.15, g="night")
OTS(a_("10.2", -.1), "kamra_raat", "bashir", "ghazala", 1, nerv=.5, dim=.7, mood="angry")
OTS(a_("10.3", -.1), "kamra_raat", "ghazala", "bashir", -1, nerv=.1, dim=.7, mood="neutral")
SOLO(a_("10.4", -.1), "kamra_raat", "bashir", look=(.3, .2), z=2.4, dim=.65, nerv=.2, mood="angry")
WIDE(w_("10.4", "aadhi"), "mendh", [WALKP("bashir_run", mpath, .98, .55, w_("10.4", "aadhi"), 3, -.5, 620)], 1.0, 1.08)
SOLO(w_("10.4", "rondi"), "ganna_andar", "bashir", items=[("tremble", w_("10.4", "rondi"), None, {"amp": .4})], z=2.2, nerv=1, mood="fear")
WIDE(a_("10.5", -.1), "tahli", [K_("bashir_jhukna", 520, 735, 420)], 1.0, 1.06)
WIDE(w_("10.5", "aag"), "tahli", [lambda f, M, t: LT.pool(f, *C.to_screen(M, 672, 500), 380, (40, 140, 255), 1.2, .2)], 1.05, 1.15, dim=lambda t: .9 + .1 * LT.candle(t), fx=[lambda f, t, M: f + np.float32((0, 30, 90)) * (.5 + .1 * LT.candle(t))])
SOLO(a_("10.6", -.1), "tahli", "bashir", items=[("cover_mouth", a_("10.6", .3), None)], z=2.0, nerv=1, mood="fear", fx=[lambda f, t, M: f + np.float32((0, 30, 90)) * .5])
INS(a_("10.7", -.1), "tahli", 1.0, 1.1, g="night", fx=[lambda f, t, M: f + np.float32((0, 25, 80)) * .4])
INS(w_("10.7", "subah"), "tahli_jali", 1.0, 1.1, g=None)

# ================================================================ 11 BAKHTAWAR KI MAUT
tr("ink", a_("11.1", -.6))
INS(a_("11.1", -.1), "aangan_subah", 1.0, 1.06, acts=[P_("ghazala", 950, 745, 420, seed=3, look=(-.5, .3), mood="sad")])
WIDE(w_("11.1", "bashir", 1), "aangan_subah", [K_("bashir_kursi", 600, 745, 420)], 1.0, 1.05)
OTS(a_("11.2", -.1), "aangan_subah", "bakht", "bashir", 1, nerv=.1, mood="smile")
INS(a_("11.3", -.1), "kamra_din", 1.0, 1.06, acts=[P_("ghazala", 900, 745, 400, seed=3, look=(0, .4), mood="neutral")], g="night", dim=.7)
INS(KK("k10") - .3, "i_dhaage6", 1.0, 1.15, g="night")
INS(a_("11.4", -.1), "i_palna", 1.0, 1.25, g="night", dim=.6, cam=shk(push(1.0, 1.25), [KK("s5")], .6))
INS(a_("11.5", -.1), "kamra_aakhir", 1.0, 1.1, g="night", dim=.6)
INS(a_("11.6", -.1), "sc_bakht_soti", 1.0, 1.08, g="night", dim=.65)
SOLO(a_("11.7", -.1), "kamra_raat", "bakht", look=(.7, -.2), z=2.3, nerv=.6, dim=.55, mood="neutral")
INS(KK("s6") - .05, "k_bakht", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s6")], 1.3), fx=[FXspeed(KK("s6")), FXblood(w_("11.8", "khoon"), 672, 260)], g="night")
WIDE(a_("11.9", -.1), "kamra_raat", [K_("rona_jhuk", 500, 745, 600), K_("bashir_hamla", 950, 745, 440, flip=True)], 1.0, 1.06, dim=.55)
INS(a_("11.10", -.1), "i_daranti", 1.0, 1.15, g="night")
WIDE(KK("s7") - .1, "kamra_raat", [K_("rona_hamla", 520, 745, 620), K_("bashir_zakhmi", 950, 745, 400, flip=True)], 1.0, 1.08, cam=shk(push(1.0, 1.08), [KK("s7")], 1.2), dim=.55)
INS(a_("11.11", -.1), "k_dupatta", 1.0, 1.15, g="night")
FACECUT(a_("11.12", -.1), "bakht_f_blink", "kamra_raat", dim=.45)
INS(a_("11.13", -.1), "sc_lori", 1.0, 1.1, g="night", dim=.7)

# ================================================================ 12 SACH: GHAZALA NE BULAYA
OTS(a_("12.1", -.1), "kamra_raat", "bashir", "ghazala", 1, items=[("point", a_("12.1", .2), None, {"side": "l", "ang": 75})], nerv=.8, dim=.65, mood="fear")
OTS(a_("12.2", -.1), "kamra_raat", "ghazala", "bashir", -1, nerv=.2, dim=.65, mood="sad")
SOLO(w_("12.2", "main", 1), "kamra_raat", "ghazala", look=(.3, .4), z=2.5, nerv=0, dim=.6, mood="sad")
INS(a_("12.3", -.1), "i_katora", 1.0, 1.12, g="night")
INS(w_("12.3", "tahli"), "tahli", 1.0, 1.08, acts=[K_("ghazala_jhukna", 560, 735, 420)], g="night", dim=.6)
OTS(a_("12.4", -.1), "kamra_raat", "ghazala", "bashir", -1, nerv=.1, dim=.6, mood="sad")
INS(w_("12.4", "woh", 1), "sc_lori2", 1.1, 1.2, g="night", dim=.7)
OTS(a_("12.5", -.1), "kamra_raat", "ghazala", "bashir", -1, items=[("point", w_("12.5", "bhatti"), None, {"side": "r", "ang": 70})], nerv=.1, dim=.65, mood="angry")
INS(w_("12.5", "karhai"), "i_karhai", 1.0, 1.15, g="night")

# ================================================================ 13 KARHAI
tr("ink", a_("13.1", -.6))
INS(a_("13.1", -.1), "bhatti_raat", 1.0, 1.06, acts=[K_("bashir_jhukna", 400, 745, 420)], g="night")
INS(w_("13.1", "karhai"), "i_karhai", 1.0, 1.15, g="night")
INS(w_("13.1", "saatvan"), "i_dhaage6", 1.0, 1.15, g="night")
SCUT(a_("13.2", -.1), "ghazala_lori", "bhatti_raat", 520, 745, 430, dim=.8)
INS(a_("13.3", -.1), "sc_bhatti", 1.0, 1.1, g="night")
SCUT(w_("13.3", "karhai"), "bacha_sikur", "bhatti_raat", 600, 760, 300, z=(1.2, 1.3), dim=.75)
SCUT(w_("13.3", "rona"), "rona_peeche", "bhatti_raat", 640, 745, 560, dim=.7)
SCUT(a_("13.4", -.1), "bacha_ghoor", "bhatti_raat", 672, 760, 380, z=(1.2, 1.3), dim=.7)
SCUT(a_("13.5", -.1), "bacha_taali", "bhatti_raat", 672, 760, 380, z=(1.2, 1.3), dim=.7)
OTS(a_("13.6", -.1), "bhatti_raat", "ghazala", "bashir", 1, nerv=.1, dim=.75, mood="angry")
SCUT(KK("s8") - .05, "rona_phaar", "bhatti_raat", 672, 760, 620, z=(1.0, 1.15), dim=.65, fx=[FXspeed(KK("s8"))])
SH[-1]["cam"] = shk(push(1.0, 1.15), [KK("s8")], 1.3)
INS(w_("13.7", "aath"), "sc_muqabla", 1.0, 1.1, g="night")
INS(w_("13.7", "magar"), "sc_muqabla", 1.12, 1.22, (.5, .4), g="night")
SOLO(a_("13.8", -.05), "bhatti_raat", "ghazala", items=[("scream", a_("13.8"), e_("13.8", .3))], z=2.0, dim=.75, mood="fear")
WIDE(a_("13.9", -.1), "bhatti_raat", [K_("bashir_hamla", 420, 745, 440)], 1.0, 1.08, cam=shk(push(1.0, 1.08), [w_("13.9", "ras")], .8))
INS(w_("13.9", "ghazala", 1), "k_baazu", 1.0, 1.15, g="night")
INS(a_("13.10", -.1), "i_karhai", 1.05, 1.2, g="night")
SCUT(KK("s9") - .05, "rona_pighal", "bhatti_raat", 672, 760, 520, z=(1.0, 1.12), dim=.7, rot=lambda t: 2 * np.sin(t * 6))
INS(w_("13.10", "khaal"), "i_karhai", 1.15, 1.3, g="night")
INS(w_("13.10", "aakhir"), "i_aankhein", 1.0, 1.25, g="night", dim=lambda t: .9 - .6 * ss(w_("13.10", "aakhir", 0, 2), e_("13.10"), t))

# ================================================================ 14 SUBAH
tr("ink", a_("14.1", -.6))
INS(a_("14.1", -.1), "khet_din", 1.0, 1.08, acts=[WALKL("bashir_walk", 300, 600, 740, 300, a_("14.1"), 5)])
INS(a_("14.2", -.1), "sc_hosp", 1.0, 1.08)
SCUT(w_("14.2", "magar"), "ghazala_hosp", "hosp", 672, 745, 450)
INS(a_("14.3", -.1), "sc_aakhir", 1.0, 1.08, g="night")
WIDE(w_("14.3", "aur", 1), "khet_din", [FLASHSIL(1100, 600, 260, KK("k11"), .6, .3)], 1.0, 1.06, g="night", dim=.6)
WIDE(a_("14.4", -.1), "khet_din", [WALKL("bashir_walk", 300, 700, 740, 300, a_("14.4"), 6)], 1.08, 1.0, dim=lambda t: .9 - .5 * ss(e_("14.4"), D["dur"], t))
