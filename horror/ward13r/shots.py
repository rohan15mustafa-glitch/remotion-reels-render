# WARD 13 (dobara, rig_lib pattern 2026-12-28). Har line ke shots. Usool: zero extra harkat, har manzar mein banda/harkat,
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

SEED = dict(nargis=1, tara=3, tej=2, nas=4, tulsi=5)
PEETH = dict(nargis="nargis_peeth", tara="tara_peeth", nas="nas_peeth", tej="tej_peeth", tulsi="tulsi_peeth", noori="noori_peeth")
GR = dict(ward_din=None, ward_subah=None, nurse_din=None, ward_raat="night", ward_bistar="night", nurse_raat="night", record="night",
          gate="cold", gate_police="cold", busstop="cold", canteen="cold", corridor="sick", lift="sick", lift_andar="sick", basement="sick")
DIMB = dict(ward_din=.97, ward_subah=.97, nurse_din=.95, ward_raat=.8, ward_bistar=.7, nurse_raat=.8, record=.85, gate=.85, gate_police=.85,
            busstop=.9, canteen=.9, corridor=.8, lift=.8, lift_andar=.8, basement=.7)
FXB = dict(ward_raat=[FXfog, FXmotes], ward_bistar=[FXmotes], corridor=[FXfog, FXmotes], basement=[FXfog, FXmotes], lift=[FXmotes],
           gate=[FXsnow], busstop=[FXsnow], gate_police=[FXsnow], canteen=[FXmotes], record=[FXmotes])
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
    return lambda f, M, t: cutout(f, M, "noori_sil", x, y, h, alpha=a * ss(t0, t0 + 1.2, t) * (1 - (ss(t1, t1 + .4, t) if t1 else 0)), shadow=0, light=(1, 1, 1), rot=rot(t) if rot else 0)

def FLASHSIL(x, y, h, t0, dur=.45, a=.55):
    """ek pal ki jhalak (chhoti aahat): sirf dur sec"""
    return lambda f, M, t: cutout(f, M, "noori_sil", x, y, h, alpha=a * ss(t0, t0 + .06, t) * (1 - ss(t0 + dur - .1, t0 + dur, t)), shadow=0, light=(1, 1, 1))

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
        d.text((W / 2, H / 2), text, font=F, fill=(int(60 * k), int(60 * k), int(210 * k)), anchor="mm")
        return np.array(u)[..., ::-1].astype(np.float32)
    return a

TR, BLK = [], []
def tr(kind, t, *o): TR.append((t,) + (kind,) + o)
KK = lambda k: CUE[k]

# ================================================================ 0 JHALAK (ward, raat)
INS(0, "i_ghari", 1.0, 1.15, g="night", dim=.8)
WIDE(w_("0.1", "aur"), "ward_bistar", [SIL(1040, 690, 600, w_("0.1", "aur"), None, .5)], 1.05, 1.2, (.34, .62), dim=.55, pre=lambda b, t: sheet_breath(b, t, w_("0.1", "aur")))
WIDE(a_("0.2", -.1), "ward_bistar", [SIL(1040, 690, 640, a_("0.2", -1), None, .75)], 1.2, 1.32, (.4, .62), dim=.45, pre=lambda b, t: sheet_breath(b, t, a_("0.2", -3)))
SOLO(e_("0.2", .2), "ward_raat", "nargis", items=[("tremble", e_("0.2", .2), None, {"amp": .5})], nerv=1, z=2.6, dim=.4, fx=[FXunder(640, 420)], mood="fear")
INS(w_("0.3", "bistar"), "k_jhalak", 1.0, 1.12, g="night")
INS(w_("0.3", "chhat"), "k_jhalak", 1.12, 1.3, (.5, .3), g="night", cam=shk(push(1.12, 1.3, (.5, .3)), [KK("s0")], 1.3), fx=[FXspeed(KK("s0"))])
TT = e_("0.3", .5)
INS(TT, "ward_raat", acts=[TITLE("WARD 13", TT)], g=None, dim=1.)
BLK += [(e_("0.3", .1), TT)]

# ================================================================ 1 GATE, NURSE ROOM (din)
tr("lights_out", a_("1.1", -.7), (W * .5, H * .3))
WIDE(a_("1.1"), "gate", [WALKL("nargis_walk", 150, 520, 700, 300, a_("1.1"), 6.5)], 1.0, 1.08, (.45, .62))
WIDE(w_("1.1", "is"), "ward_din", [WALKL("tej_walk", 200, 560, 745, 440, w_("1.1", "is"), 4)], 1.0, 1.07, (.5, .55))
WIDE(a_("1.2"), "nurse_din", [P_("nargis", 820, 740, 470, items=[("phone_ear", a_("1.2", .4), a_("1.2", 2.6), {"side": "r"})], look=(.8, -.1), seed=1),
                              FLASHSIL(1265, 215, 95, KK("k0"))], 1.1, 1.16, (.55, .5))
INS(w_("1.2", "kalaai"), "i_kada", 1.0, 1.2)
SOLO(w_("1.2", "amma"), "nurse_din", "nargis", items=[("head_tilt", w_("1.2", "amma"), None, {"ang": 3})], look=(.6, 0), z=2.2, x=820)
INS(a_("1.3", -.2), "i_phone", 1.0, 1.2)
SOLO(w_("1.3", "nargis"), "nurse_din", "nargis", items=[("nod", w_("1.3", "nargis", 0, .3), None, {"n": 1})], look=(-.4, .1), z=2.0, x=820)

# ================================================================ 2 WARD DIN: Tara ke usool
tr("ink", a_("2.1", -.6))
INS(a_("2.1", -.1), "sc_tara_mez", 1.0, 1.08)
OTS(w_("2.1", "pehli"), "ward_din", "tara", "nargis", 1, look=(-.6, .35), nerv=.1)
OTS(a_("2.2", -.1), "ward_din", "nargis", "tara", -1)
OTS(a_("2.3", -.1), "ward_din", "tara", "nargis", 1, nerv=.1)
WIDE(w_("2.3", "bistar"), "ward_din", [K_("tara_ishara", 460, 742, 440), P_("nargis", 900, 745, 440, look=(-.7, 0), seed=1)], 1.0, 1.05)
SOLO(w_("2.3", "aur", 0), "ward_din", "tara", look=(.5, 0), z=2.4, nerv=0)
OTS(a_("2.4", -.1), "ward_din", "nargis", "tara", -1, mood="neutral")
INS(a_("2.5", -.3), "sc_gadda", 1.0, 1.1)
SOLO(w_("2.5", "yeh"), "ward_din", "nas", items=[("point", w_("2.5", "yeh"), None, {"side": "r", "ang": 70})], look=(.8, .2), nerv=1, z=2.0)
INS(a_("2.6", -.05), "k_kalaai_patti", 1.0, 1.12, cam=shk(push(1.0, 1.12), [KK("s1")], 1.1))
WIDE(w_("2.6", "tara"), "ward_din", [K_("tara_hamla", 640, 745, 450), K_("nas_dara", 1000, 745, 420, flip=True)], 1.0, 1.06)
INS(w_("2.6", "kata"), "ward_din", 1.2, 1.3, (.45, .9), acts=[lambda f, M, t: cutout(f, M, "i_patti_sira", 600, 740, 200, rot=MO.ghost_twitch.pose(t, w_("2.6", "kata"), None, 2, .4).get("torso", 0) * 2, shadow=.4)] if os.path.exists("c_i_patti_sira.npy") else [], g=None)
OTS(a_("2.7", -.1), "ward_din", "nas", "tara", 1, mood="sad", nerv=.6)
OTS(a_("2.8", -.1), "ward_din", "tara", "nas", -1, nerv=0)

# ================================================================ 3 TULSI AATI HAI
tr("lights_out", a_("3.1", -.7), (W * .5, H * .3))
INS(a_("3.1", -.1), "sc_tulsi_din", 1.0, 1.08)
WIDE(w_("3.1", "teis"), "ward_din", [WALKL("nargis_walk", 280, 640, 745, 440, w_("3.1", "teis"), 3.2)], 1.0, 1.05)
WIDE(w_("3.1", "ward"), "ward_din", [P_("tulsi", 900, 745, 430, look=(-.6, 0), seed=5), FLASHSIL(585, 470, 330, KK("k1"), .6, .5)], 1.0, 1.06,
     sway=[{"poly": [[470, 120], [700, 120], [700, 520], [470, 520]], "amp": 4, "rate": .5}])
OTS(a_("3.2", -.1), "ward_din", "tara", "nargis", 1, nerv=0)
INS(w_("3.2", "terah"), "i_qainchi", 1.0, 1.15)

# ================================================================ 4 PEHLI RAAT
tr("ink", a_("4.1", -.6))
INS(a_("4.1", -.1), "i_ghari", 1.0, 1.15, g="night", dim=.85)
WIDE(w_("4.1", "pankha"), "ward_raat", [P_("nargis", 900, 740, 430, look=(-.4, -.4), seed=1)], 1.0, 1.04, dim=tube(1, .5))
INS(w_("4.1", "drip"), "i_drip", 1.0, 1.2, g="night")
WIDE(a_("4.2"), "ward_raat", [P_("nargis", 900, 740, 430, items=[("look_back", a_("4.2", .5), None, {"side": "l"})], nerv=.8, seed=1)], 1.0, 1.25, (.42, .5), dim=tube(2, .4))
WIDE(a_("4.3", -.1), "ward_raat", [SIL(520, 600, 460, a_("4.3", -.3), None, .7)], 1.3, 1.42, (.4, .5), dim=.45)
INS(a_("4.4", -.1), "sc_tulsi_soti", 1.0, 1.08, g="night", dim=.75)
WIDE(w_("4.4", "parde"), "ward_raat", [SIL(520, 600, 470, w_("4.4", "parde"), None, .8, rot=lambda t: 3 * np.sin(t * 1.4))], 1.35, 1.5, (.4, .5), dim=.45)
SOLO(a_("4.5", -.1), "ward_raat", "nargis", items=[("tremble", a_("4.5"), None, {"amp": .6}), ("reach", a_("4.5", 1.5), None, {"side": "l", "amt": .7})], nerv=1, z=2.3, dim=.5, fx=[FXunder(640, 420, .5)])
INS(w_("4.5", "bistar"), "ward_bistar", 1.0, 1.12, (.34, .6), g="night", dim=.55)
INS(w_("4.5", "qainchi"), "i_qainchi", 1.05, 1.2, g="night", dim=.7)
SOLO(a_("4.6"), "ward_raat", "nargis", items=[("look_back", w_("4.6", "peeche"), None, {"side": "r"}), ("freeze", a_("4.6"), None)], nerv=1, z=2.4, dim=lambda t: .5 - .25 * ss(e_("4.6"), KK("s2"), t))
WIDE(KK("s2"), "ward_raat", [K_("noori_jhuk", 960, 760, 720, flip=True), P_("tulsi", 520, 745, 300, seed=5, alpha=0.)], 1.1, 1.22, (.6, .45),
     cam=shk(push(1.1, 1.22, (.6, .45)), [KK("s2")], 1.3), dim=.5, fx=[FXspeed(KK("s2"))])
FACECUT(w_("4.7", "chehre"), "noori_munh", "ward_raat", dim=.45)
FACECUT(w_("4.7", "daraar"), "noori_f_khula", "ward_raat", z=(1.0, 1.18), dim=.45)
SOLO(a_("4.8", -.05), "ward_raat", "nargis", items=[("point", a_("4.8"), None, {"side": "l", "ang": 80}), ("tremble", a_("4.8"), None, {"amp": .5})], nerv=1, z=2.0, dim=.5, mood="fear")
again(w_("4.8", "door"), shk(lambda t, p: C.zoom_face(p, 0, 1, (640 / 1344, .485), 2.6), [w_("4.8", "door")], .6))
WIDE(a_("4.9", -.1), "ward_raat", [lambda f, M, t: (lambda q: cutout(f, M, "noori_khara", q[0], q[1], 760 * q[2], rot=MO.ghost_twitch.pose(t, a_("4.9"), None, 4, .2).get("torso", 0), shadow=.3))(wpath(lerp(.5, .78, np.clip((t - a_("4.9")) / 4, 0, 1))))], 1.05, 1.15, dim=.45)
FACECUT(w_("4.9", "baazu"), "noori_god", "ward_raat", x=672, y=860, h=640, dim=.45)
WIDE(a_("4.10", -.1), "ward_raat", [P_("nargis", 820, 740, 430, items=[("flinch", KK("k4"), None)], nerv=1, seed=1)], 1.0, 1.05, dim=lambda t: .35 + 1.1 * LT.lightning(t, [KK("k4")]))
INS(w_("4.10", "nishan"), "i_nishan", 1.0, 1.2, g="night", dim=.75)
OTS(a_("4.11", -.1), "ward_raat", "tara", "nargis", 1, nerv=.2, dim=.75, mood="angry")
OTS(a_("4.12", -.1), "ward_raat", "nargis", "tara", -1, items=[("gesture_talk", a_("4.12"), e_("4.12"), {"side": "r", "beats": [w_("4.12", "tulsi"), w_("4.12", "pet")]})], nerv=.9, dim=.75)
OTS(a_("4.13", -.1), "ward_raat", "tara", "nargis", 1, nerv=0, dim=.75, mood="sad")
INS(w_("4.13", "zachgi"), "sc_god_noori", 1.0, 1.1, g="sepia")
INS(w_("4.13", "tab"), "ward_bistar", 1.0, 1.12, (.34, .6), acts=[SIL(1040, 690, 600, w_("4.13", "tab"), None, .45)], g="night", dim=.55)
SOLO(a_("4.14", -.1), "ward_raat", "nargis", items=[("point", a_("4.14", .2), None, {"side": "l", "ang": 80})], nerv=.9, z=2.0, dim=.75)
OTS(a_("4.15", -.1), "ward_raat", "tara", "nargis", 1, nerv=.1, dim=.75)
INS(w_("4.15", "sadak"), "busstop", 1.0, 1.1, acts=[], fx=[FXsnow])
SOLO(w_("4.15", "tab"), "ward_raat", "tara", look=(.5, .1), z=2.4, nerv=0, dim=.75)

# ================================================================ 5 TEJPAL, LIFT
tr("lights_out", a_("5.1", -.7), (W * .55, H * .2))
INS(a_("5.1", -.1), "sc_stretcher", 1.0, 1.08, g="sick", dim=.8)
WIDE(w_("5.1", "bais"), "lift", [WALKP("tej_walk", lpath, .95, .55, w_("5.1", "bais"), 4.5, -.4, 600)], 1.0, 1.1, (.52, .55), dim=tube(3, .5))
INS(w_("5.1", "lori"), "lift", 1.2, 1.45, (.53, .48), acts=[SIL(722, 600, 140, w_("5.1", "lori"), None, .35)], g="sick", dim=.7)
INS(KK("s3") - .05, "k_tejpal", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s3")], 1.3), fx=[FXspeed(KK("s3")), FXblood(w_("5.2", "khoon"), 672, 300)], g="sick")
INS(w_("5.2", "khoon"), "k_daant", 1.0, 1.15, g="sick", fx=[FXblood(w_("5.2", "khoon"), 640, 380)])
INS(w_("5.2", "tejpal", 1), "lift_andar", 1.0, 1.08, acts=[lambda f, M, t: doors(f, min(.98, ss(w_("5.2", "tejpal", 1), w_("5.2", "tejpal", 1) + 1.2, t)))], g="sick", dim=.7)
INS(a_("5.3", -.1), "i_register", 1.0, 1.12, acts=[REG(["Report: Tejpal", "Maut: dil ka daura"], a_("5.3"), .9, 1, w_("5.3", "daura"), x=460, y=300)], g=None)
OTS(a_("5.4", -.1), "nurse_din", "nargis", "tara", -1, items=[("gesture_talk", a_("5.4"), e_("5.4"), {"side": "r", "beats": [w_("5.4", "daanton")]})], nerv=.9, mood="fear")
SOLO(a_("5.5", -.1), "nurse_din", "tara", look=(.6, .2), z=2.5, nerv=0, mood="sad")

# ================================================================ 6 CANTEEN: Naseeban
tr("ink", a_("6.1", -.6))
INS(a_("6.1", -.3), "sc_canteen", 1.0, 1.08)
OTS(w_("6.1", "tejpal"), "canteen", "nargis", "nas", 1, nerv=.5, acts2=[FLASHSIL(200, 420, 260, KK("k5"), .55, .5)])
OTS(a_("6.2", -.1), "canteen", "nas", "nargis", -1, mood="sad", nerv=.4)
INS(w_("6.2", "shauhar"), "sc_god_noori", 1.0, 1.1, g="sepia")
FACECUT(w_("6.2", "poori"), "noori_a_face", "canteen", g="sepia", dim=.6)
OTS(a_("6.3", -.1), "canteen", "nargis", "nas", 1, mood="neutral")
SOLO(a_("6.4", -.1), "canteen", "nas", look=(.4, .3), z=2.6, nerv=0, mood="sad")

# ================================================================ 7 RECORD ROOM
tr("ink", a_("7.1", -.6))
INS(a_("7.1", -.1), "sc_record", 1.0, 1.08)
INS(w_("7.1", "panna"), "i_register", 1.0, 1.15, acts=[REG(["Bistar 13 - Noori", "Zachgi. Maa: maut", "Bacha: murda. Larki", "Dastakhat:  T"], w_("7.1", "bistar"), 1.4, 3, KK("k6"), x=440, y=230)], g=None)
again(w_("7.2", "haashiye"), push(1.18, 1.32, (.55, .62)))
INS(w_("7.2", "kada"), "i_kada", 1.0, 1.15, g=None)
SOLO(a_("7.3", -.1), "record", "nargis", items=[("freeze", a_("7.3"), None)], look=(0, .3), nerv=0, z=2.4, mood="fear")
SOLO(a_("7.4", -.1), "nurse_din", "nargis", look=(-.5, 0), z=2.2, x=820, mood="neutral")
INS(w_("7.4", "kada"), "i_kada", 1.0, 1.15, g=None)

# ================================================================ 8 DOOSRI RAAT
tr("lights_out", a_("8.1", -.7), (W * .5, H * .3))
INS(a_("8.1", -.1), "sc_tulsi_dard", 1.0, 1.08, g="night", dim=.8)
INS(w_("8.1", "ghari"), "i_ghari", 1.0, 1.15, g="night", dim=.8)
INS(w_("8.1", "drip"), "i_drip", 1.0, 1.2, g="night")
INS(a_("8.2", -.1), "k_neeche", 1.0, 1.12, g="night", dim=.75)
INS(w_("8.2", "pattiyan"), "sc_kheench", 1.0, 1.1, cam=hh(lambda t, p: C.drift(p, 0, 1, 1.12, (.55, .5), (.42, .5)), .8), g="night", dim=.75)
SOLO(a_("8.3", -.1), "ward_raat", "nargis", items=[("reach", a_("8.3"), None, {"side": "l"}), ("tremble", a_("8.3"), None, {"amp": .5})], nerv=1, z=2.0, dim=.55, mood="fear")
FACECUT(KK("s4") - .05, "noori_munh", "ward_raat", x=672, y=930, h=780, z=(1.0, 1.25), dim=.45, fx=[FXspeed(KK("s4"))])
SH[-1]["cam"] = shk(push(1.0, 1.25), [KK("s4")], 1.3)
FACECUT(w_("8.4", "daraar"), "noori_f_ungli", "ward_raat", z=(1.0, 1.2), dim=.45)
FACECUT(a_("8.5", -.1), "noori_f_still", "ward_raat", x=760, z=(1.05, 1.15), fl=True, dim=.4)
SOLO(a_("8.6", -.1), "ward_raat", "nargis", items=[("shake_head", a_("8.6"), None, {"n": 3}), ("hands_up", a_("8.6", .2), None)], nerv=1, z=1.9, dim=.55, mood="angry")
INS(a_("8.7", -.1), "sc_kheench", 1.12, 1.16, g="night", dim=.7)
WIDE(w_("8.7", "baalisht"), "ward_raat", [P_("nargis", 820, 740, 430, look=(-.5, .2), nerv=.7, seed=1)], 1.0, 1.04, dim=.6)
SOLO(a_("8.8", -.1), "ward_raat", "nargis", look=(-.3, .2), z=2.2, dim=.6, mood="neutral")
INS(w_("8.8", "drip"), "i_drip", 1.05, 1.3, g="blood")

# ================================================================ 9 NAMAK, TUBE PHATIN
OTS(a_("9.1", -.1), "ward_raat", "tara", "nargis", 1, items=[], nerv=.4, dim=1., mood="fear")
INS(w_("9.1", "namak"), "i_namak", 1.0, 1.15, g="night")
INS(w_("9.1", "qainchi"), "i_qainchi", 1.0, 1.15, g="night")
OTS(a_("9.2", -.1), "ward_raat", "nargis", "tara", -1, items=[("point", w_("9.2", "register"), None, {"side": "r", "ang": 75})], nerv=.6, dim=1., mood="angry")
SOLO(a_("9.3", -.1), "ward_raat", "tara", look=(.3, .3), z=2.5, nerv=.3, dim=.95, mood="sad")
WIDE(a_("9.4", -.1), "ward_raat", [K_("tara_jhukna", 560, 742, 400), P_("nargis", 950, 742, 430, look=(-.6, .2), seed=1)], 1.0, 1.05, dim=1.)
INS(w_("9.4", "batiyaan"), "i_namak", 1.05, 1.18, g="night")
INS(w_("9.4", "guzar"), "i_ghari", 1.0, 1.12, g="night")
WIDE(a_("9.5", -.1), "ward_raat", [FLASHSIL(330, 160, 140, KK("k8"), .8, .6)], 1.4, 1.6, (.25, .2), dim=tube(9, .9, .7))
WIDE(KK("s5") - .05, "ward_raat", [K_("noori_jaal", 672, 520, 520, alpha=1., shadow=0), P_("tara", 560, 745, 430, items=[("tremble", KK("s5"), None)], seed=3, alpha=1.)], 1.0, 1.1,
     cam=shk(push(1.0, 1.1), [KK("s5")], 1.4), dim=lambda t: .4 + .6 * (LT.tube_flicker(t, 11, 1.) > .7), fx=[lambda f, t, M: FX.glitch(f, t, .6), FXspeed(KK("s5"))])
INS(w_("9.6", "haathon"), "k_tara_ungli", 1.0, 1.15, g="night", fx=[FXblood(w_("9.6", "khoon"), 672, 380)])
INS(w_("9.6", "khoon"), "i_namak", 1.05, 1.2, g="blood", fx=[FXblood(w_("9.6", "khoon"), 600, 200)])
SOLO(a_("9.7", -.1), "ward_raat", "tara", items=[("scream", a_("9.7"), e_("9.7")), ("tremble", a_("9.7"), None, {"amp": .8})], z=2.2, dim=.6, mood="fear")
WIDE(a_("9.8", -.1), "ward_raat", [K_("noori_pakar", 420, 745, 520), P_("nargis", 900, 745, 450, items=[("point", w_("9.8", "torch"), None, {"side": "l", "ang": 85})], look=(-1, 0), nerv=.6, seed=1)], 1.0, 1.06, dim=.55,
     fx=[lambda f, t, M: LT.pool(f, *C.to_screen(M, 470, 520), 260, (90, 170, 255), .8, .5) if t > w_("9.8", "torch") else f])
INS(a_("9.9", -.1), "sc_god_patti", 1.0, 1.1, g="night", dim=.8)
OTS(a_("9.10", -.1), "ward_raat", "nas", "nargis", 1, mood="neutral", dim=.75)
INS(w_("9.10", "kade"), "i_kada", 1.0, 1.15, g="night")

# ================================================================ 10 SACH: teen kaun
tr("ink", a_("10.1", -.6))
INS(a_("10.1", -.1), "sc_stretcher", 1.0, 1.08, g="sick", dim=.8)
SOLO(a_("10.2", -.1), "ward_raat", "nas", look=(.5, .1), z=2.2, nerv=.5, dim=.75, mood="sad")
INS(KK("k9"), "sc_tulsi_dard", 1.05, 1.12, g="night", dim=.8)
OTS(a_("10.3", -.1), "ward_raat", "nargis", "nas", 1, nerv=.5, dim=.75, mood="angry")
OTS(a_("10.4", -.1), "ward_raat", "nas", "nargis", -1, nerv=.4, dim=.75, mood="sad")
INS(w_("10.4", "bacha"), "sc_dibba", 1.0, 1.1, g="sepia")
INS(w_("10.4", "basement"), "basement", 1.0, 1.1, g="sepia", acts=[WALKL("tej_walk", 300, 600, 742, 420, w_("10.4", "basement"), 3)])
FACECUT(w_("10.4", "qasam"), "noori_a_face", "ward_raat", g="sepia", dim=.6)
SOLO(a_("10.5", -.1), "ward_raat", "nargis", look=(.5, 0), z=2.4, dim=.75, mood="fear")
SOLO(a_("10.6", -.1), "ward_raat", "nas", look=(.3, .3), z=2.7, nerv=0, dim=.7, mood="sad")
OTS(a_("10.7", -.1), "ward_raat", "nargis", "nas", 1, items=[("gesture_talk", a_("10.7"), e_("10.7"), {"side": "l", "beats": [w_("10.7", "dibba"), w_("10.7", "basement")]})], nerv=.3, dim=.75, mood="neutral")
WIDE(w_("10.7", "basement"), "corridor", [WALKP("nargis_walk", cpath, .95, .6, w_("10.7", "basement"), 2.5, -.5, 640), WALKP("nas_walk", cpath, 1.05, .7, w_("10.7", "basement"), 2.5, .15, 620)], 1.1, 1.18, (.47, .55), dim=tube(5, .5))

# ================================================================ 11 BASEMENT
tr("ink", a_("11.1", -.6))
WIDE(a_("11.1", -.1), "basement", [WALKL("nargis_walk", 280, 560, 742, 430, a_("11.1"), 4), WALKL("nas_walk", 120, 380, 742, 410, a_("11.1"), 4)], 1.0, 1.06, dim=.7)
INS(w_("11.1", "kone"), "sc_basement", 1.0, 1.1, g="sick", dim=.85)
SOLO(a_("11.2", -.1), "basement", "nas", items=[("point", a_("11.2", .2), None, {"side": "r", "ang": 60})], look=(.8, .4), z=2.0, dim=.7)
INS(KK("s6") - .05, "k_naseeban", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s6")], 1.3), fx=[FXspeed(KK("s6")), FXblood(w_("11.3", "gardan"), 672, 330)], g="sick")
WIDE(w_("11.3", "paon"), "basement", [lambda f, M, t: cutout(f, M, "nas_zakhmi" if os.path.exists("c_nas_zakhmi.npy") else "nas_dara", 600, 742, 430, lift=150, rot=3 * np.sin(t * 9), shadow=.5)], 1.15, 1.25, (.45, .4), dim=.6)
SOLO(a_("11.4", -.1), "basement", "nargis", items=[("hands_up", a_("11.4"), None), ("tremble", a_("11.4"), None, {"amp": .5})], nerv=1, z=2.0, dim=.65)
INS(a_("11.5", -.1), "sc_god_patti", 1.0, 1.1, g="sick", dim=.8)
WIDE(w_("11.5", "naseeban"), "basement", [K_("nas_zameen", 600, 745, 300)], 1.0, 1.06, dim=.65)
SOLO(a_("11.6", -.1), "basement", "nas", look=(.6, .1), z=2.3, nerv=.2, dim=.7, mood="neutral")

# ================================================================ 12 DIBBA, PALTA
INS(a_("12.1", -.1), "sc_dibba", 1.0, 1.08, g="night", dim=.8)
WIDE(w_("12.1", "bistar"), "ward_raat", [K_("nargis_jhukna", 520, 742, 420)], 1.0, 1.06, dim=.6)
SOLO(a_("12.2", -.1), "ward_raat", "nargis", look=(-.5, .3), z=2.3, dim=.6, mood="sad")
INS(a_("12.3", -.1), "i_ghari", 1.0, 1.12, g=None)
WIDE(w_("12.3", "pankha"), "ward_raat", [P_("nargis", 820, 740, 430, look=(-.3, -.3), seed=1, mood="neutral")], 1.0, 1.05, dim=.95)
INS(w_("12.3", "tulsi"), "sc_tulsi_soti", 1.0, 1.08, g=None)
OTS(a_("12.4", -.1), "ward_raat", "nas", "nargis", 1, mood="neutral", dim=.9)
WIDE(a_("12.5", -.1), "ward_subah", [WALKL("nargis_walk", 300, 520, 745, 430, a_("12.5"), 3)], 1.0, 1.06, dim=.9)
SOLO(w_("12.5", "saans"), "ward_subah", "nargis", look=(-.6, -.2), z=2.2, mood="smile")
WIDE(KK("k10") - .4, "ward_raat", [lambda f, M, t: cutout(f, M, "i_dibba", 560, 600, 220, rot=4 * np.sin((t - KK("k10")) * 40) * (0 <= t - KK("k10") < .6), shadow=.3) if os.path.exists("c_i_dibba.npy") else f], 1.2, 1.3, (.42, .6), dim=.7)
INS(a_("12.7", -.1), "i_dibba", 1.0, 1.25, g="night", dim=.8)
WIDE(KK("s7") - .05, "ward_raat", [K_("noori_badtar", 672, 560, 600, shadow=0)], 1.0, 1.15, cam=shk(push(1.0, 1.15, (.5, .4)), [KK("s7")], 1.4), dim=.5, fx=[FXspeed(KK("s7"))])
WIDE(a_("12.9", -.1), "ward_raat", [K_("noori_jaal", 672, 460, 520, shadow=0)], 1.1, 1.25, (.5, .35), dim=.45)
FACECUT(w_("12.9", "pet"), "noori_x20" if os.path.exists("c_noori_x20.npy") else "noori_full", "ward_raat", x=672, y=900, h=700, dim=.45)
INS(a_("12.10", -.1), "sc_tulsi_dard", 1.0, 1.1, g="night", dim=.75)
FACECUT(w_("12.10", "sar"), "noori_f_still", "ward_raat", x=760, fl=True, dim=.45, rot=lambda t: 25 * ss(w_("12.10", "sar"), w_("12.10", "sar") + 2.5, t))
WIDE(a_("12.11", -.1), "ward_raat", [WALKL("nas_run", 500, 1250, 742, 420, a_("12.11"), 1.6)], 1.0, 1.05, dim=.6)
WIDE(a_("12.12", -.1), "ward_raat", [WALKL("tara_walk", 1250, 860, 742, 440, a_("12.12"), 2.5, flip=True), P_("nargis", 420, 742, 430, look=(.8, 0), seed=1)], 1.0, 1.05, dim=.65)
OTS(a_("12.13", -.1), "ward_raat", "tara", "nargis", 1, nerv=.2, dim=.65, mood="sad")
OTS(a_("12.14", -.1), "ward_raat", "nargis", "tara", -1, nerv=.8, dim=.65, mood="fear")
INS(KK("s8") - .05, "k_tara_chehra", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s8")], 1.3), fx=[FXspeed(KK("s8")), FXblood(w_("12.15", "khoon"), 672, 300)], g="night")
WIDE(w_("12.15", "farsh"), "ward_raat", [lambda f, M, t: cutout(f, M, "tara_zameen" if os.path.exists("c_tara_zameen.npy") else "tara_zakhmi", 640, 745, 260, rot=2 * np.sin(t * 11), shadow=.5)], 1.1, 1.2, (.48, .75), dim=.55)
SOLO(a_("12.16", -.1), "ward_raat", "nargis", items=[("hands_up", a_("12.16"), None)], nerv=1, z=2.0, dim=.6)
INS(a_("12.17", -.1), "k_tara_chehra", 1.15, 1.2, g="night", dim=.7)
SOLO(a_("12.18", -.1), "ward_raat", "tara", look=(.5, .2), z=2.6, nerv=0, dim=.5, mood="sad")
INS(a_("12.19", -.1), "i_phone", 1.0, 1.12, g="night")
INS(w_("12.19", "register"), "i_register", 1.1, 1.2, acts=[REG(["Kada, maa ke saath dafan"], w_("12.19", "register"), 1., x=440, y=420)], g=None)
INS(w_("12.19", "magar"), "i_kada", 1.0, 1.15, g="night")
WIDE(w_("12.19", "aur", 1), "ward_raat", [K_("noori_khara", 400, 745, 560, flip=True), P_("nargis", 900, 745, 450, look=(-.8, 0), seed=1)], 1.0, 1.06, dim=.5)
SOLO(a_("12.20", -.1), "ward_raat", "tara", look=(.4, .3), z=2.6, nerv=0, dim=.5, mood="sad")
INS(w_("12.20", "paise"), "sc_god_noori", 1.0, 1.1, g="sepia")
INS(w_("12.20", "patti"), "k_kalaai_patti", 1.0, 1.1, g="sepia")
INS(w_("12.20", "amma"), "i_kada", 1.0, 1.15, g="sepia")
INS(a_("12.21", -.1), "k_tara_chehra", 1.0, 1.1, g="night", dim=lambda t: .7 - .6 * ss(a_("12.21"), e_("12.21"), t))

# ================================================================ 13 GOD, ANJAAM
INS(a_("13.1", -.1), "k_noori_tulsi", 1.0, 1.1, g="night", dim=.8)
SOLO(a_("13.2", -.1), "ward_raat", "nargis", look=(-.5, .1), z=2.3, dim=.6, mood="sad")
SOLO(a_("13.3", -.1), "ward_raat", "nargis", items=[("point", a_("13.3", .2), None, {"side": "l", "ang": 80})], nerv=.5, z=2.0, dim=.6, mood="angry")
FACECUT(a_("13.4", -.1), "noori_f_still", "ward_raat", x=760, fl=True, dim=.45, rot=lambda t: -18 * ss(a_("13.4"), a_("13.4", 1.5), t))
INS(w_("13.4", "kada"), "i_kada", 1.0, 1.15, g="night")
OTS(a_("13.5", -.1), "ward_raat", "nargis", "noori", -1, items=[("reach", a_("13.5"), None, {"side": "r", "amt": .6})], nerv=.3, dim=.6, mood="sad")
INS(a_("13.6", -.1), "ward_bistar", 1.0, 1.12, (.34, .6), acts=[K_("nargis_sona" if os.path.exists("c_nargis_sona.npy") else "nargis_karwat", 460, 560, 220, shadow=0)], g="night", dim=.55)
INS(w_("13.6", "god"), "sc_god_patti", 1.0, 1.1, g="night", dim=.75)
SOLO(a_("13.7", -.1), "ward_raat", "nargis", z=2.8, dim=.5, nerv=0, mood="sad", items=[("freeze", a_("13.7"), None)])
INS(KK("s9") - .05, "k_nargis_lipti", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("s9")], 1.1), fx=[FXspeed(KK("s9"))], g="night")
FACECUT(a_("13.9", -.1), "noori_a_face", "ward_raat", g="warm" if 0 else None, dim=.7)
FACECUT(a_("13.10", -.1), "noori_a_face", "ward_subah", z=(1.08, 1.16), dim=.8)
INS(a_("13.11", -.1), "i_kada", 1.0, 1.15, g=None)
INS(w_("13.11", "kalaai"), "i_kada", 1.1, 1.25, (.55, .5), g=None)
FACECUT(a_("13.12", -.1), "noori_dhool", "ward_raat", x=672, y=760, h=620, dim=.55, fx=[FXmotes])
SH[-1]["acts"] = [lambda f, M, t: cutout(f, M, "noori_dhool", 672, 760, 620, alpha=1 - ss(a_("13.12", 2), e_("13.12"), t), shadow=0)]
INS(a_("13.13", -.1), "i_saaf_patti", 1.0, 1.15, g=None)
INS(a_("13.14", -.1), "sc_tulsi_bacha", 1.0, 1.1, g=None)

# ================================================================ 14 SUBAH
tr("ink", a_("14.1", -.6))
WIDE(a_("14.1", -.1), "ward_subah", [P_("nargis", 900, 745, 430, look=(-.6, -.2), seed=1, mood="sad")], 1.0, 1.06, dim=1., fx=[FXmotes])
INS(a_("14.2", -.1), "gate_police", 1.0, 1.08, fx=[FXsnow])
WIDE(w_("14.2", "naseeban"), "busstop", [WALKL("nas_walk", 200, 620, 702, 300, w_("14.2", "naseeban"), 3.5)], 1.0, 1.05)
INS(w_("14.2", "ward"), "ward_din", 1.0, 1.06, acts=[SIL(585, 470, 330, w_("14.2", "ward"), None, .25)], g=None)
INS(a_("14.3", -.1), "i_kalaai", 1.0, 1.15, g=None)
WIDE(a_("14.4", -.1), "nurse_din", [P_("nargis", 820, 740, 470, items=[("phone_ear", a_("14.4"), None, {"side": "r"}), ("cry", a_("14.4", 1.5), None)], look=(.5, .2), seed=1, mood="sad")], 1.1, 1.18, (.55, .5))
INS(a_("14.5", -.1), "i_register_patti", 1.0, 1.15, acts=[REG(["Murda", "Zinda"], w_("14.5", "murda"), max(.5, KK("k11") - w_("14.5", "murda")), 1, KK("k11"), size=52, x=500, y=330, dy=90)], g=None)
WIDE(a_("14.6", -.1), "gate", [WALKL("nargis_walk", 420, 900, 700, 300, a_("14.6"), 6)], 1.08, 1.0, fx=[FXsnow], dim=lambda t: .85 - .5 * ss(e_("14.6"), D["dur"], t))
