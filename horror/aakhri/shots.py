# AAKHRI ORDER (rig_lib pattern 2026-12-29). Har line ke shots. Usool: zero extra harkat (bazu locked, sirf palak/nazar/munh/sar),
# har manzar mein banda/harkat, raasta usool (corridor = gehrai: cycle farsh line par vp ki taraf), horror dugna (k* aahat + s* bare jhatke), 2.5s median.
P_ = lambda *a, **k: (lambda f, M, t: pup(f, M, *a[:1], t, *a[1:], **k))
K_ = lambda n, *a, **k: (lambda f, M, t: cutout(f, M, n if not callable(n) else n(t), *a, **k))
def push(z0, z1, c=(.5, .45)): return lambda t, p: C.push_in(p, 0, 1, z0, z1, c)
def pull(z0, z1, c=(.5, .45)): return lambda t, p: C.pull_back(p, 0, 1, z0, z1, c)
def drift(z, c0, c1): return lambda t, p: C.drift(p, 0, 1, z, c0, c1)
def hh(cam, amt=1.): return lambda t, p: C.handheld(cam(t, p), t, amt)
def shk(cam, hits, amp=1.): return lambda t, p: C.shake(cam(t, p), t, hits, amp)
def tube(seed=0, bad=.5, base=.55): return lambda t: base + (1 - base) * LT.tube_flicker(t, seed, bad)
FXfog = lambda f, t, M: FX.fog_layer(f, t, .18, .72, 18)
FXmotes = lambda f, t, M: FX.motes(f, t, 36, 3, .35)
FXvhs = lambda f, t, M: FX.cctv_stamp(FX.vhs(f, t, .9, 4), t, "REC  SONU")
def FXspeed(t0, dur=1.2): return lambda f, t, M: FX.speed_lines(f, t, .8 * (1 - ss(t0 + dur * .5, t0 + dur, t)), int(t0)) if t0 <= t < t0 + dur else f
def FXblood(t0, x, y, col=(10, 10, 120)): return lambda f, t, M: FX.blood_drip(f, t, t0, *C.to_screen(M, x, y), 4, col=col, seed=int(t0))
def FXunder(x, y, a=.55): return lambda f, t, M: LT.under_light(f, *C.to_screen(M, x, y), 330, a)
def FXflash(t0, a=.7): return lambda f, t, M: FX.flash(f, t - t0, a) if 0 <= t - t0 < .25 else f

# ---- dhuan (naya fx): jhiri/darwaze se rengta kaala dhuan, upar ya side mein behta. Noise ki tah, koi kirdar warp nahi.
_SN = cv2.GaussianBlur(np.random.default_rng(11).uniform(0, 1, (384, 384)).astype(np.float32), (0, 0), 9)
_SN = (_SN - _SN.min()) / (_SN.max() - _SN.min()); _SN = np.tile(_SN, (2, 2))
def SMOKE(x, y, w, hgt, t0=-99., a=.85, up=1., grow=1.5, col=(26, 24, 26), t1=None):
    """(x,y) = dhuen ki jarr (bg px), w chaurai, hgt unchai. up=1 upar uthta, 0 farsh par phailta"""
    def act(f, M, t):
        k = ss(t0, t0 + grow, t) * (1 - (ss(t1, t1 + .8, t) if t1 else 0)) * a
        if k <= .01: return f
        X0, Y0 = C.to_screen(M, x - w / 2, y - hgt); X1, Y1 = C.to_screen(M, x + w / 2, y + 20)
        X0, Y0, X1, Y1 = int(max(0, X0)), int(max(0, Y0)), int(min(W, X1)), int(min(H, Y1))
        if X1 - X0 < 4 or Y1 - Y0 < 4: return f
        hh_, ww_ = Y1 - Y0, X1 - X0; oy = int(t * 22 * up) % 384; ox = int(t * 9) % 384
        n = cv2.resize(_SN[oy:oy + 384, ox:ox + 384], (ww_, hh_))
        n2 = cv2.resize(_SN[(oy * 2 + 90) % 384:(oy * 2 + 90) % 384 + 384, 100:484], (ww_, hh_))
        yy = np.linspace(0, 1, hh_, dtype=np.float32)[:, None]; xx = np.linspace(-1, 1, ww_, dtype=np.float32)[None, :]
        rise = np.clip((yy - (1 - min(1, (t - t0) / max(grow, .1)) if up else 0)), 0, 1) if up else np.clip(yy * 1.6 - .5, 0, 1)
        m = np.clip((n * .65 + n2 * .5 - .35) * 1.8, 0, 1) * np.exp(-xx ** 2 * 1.6) * (yy ** .6 if up else rise) * k
        f[Y0:Y1, X0:X1] = f[Y0:Y1, X0:X1] * (1 - m[..., None]) + np.float32(col) * m[..., None]
        return f
    return act

def PHONE(lines, t0, step=.7, col=(30, 30, 30), x=405, y=250, dy=42, size=28, head=None):
    """phone ki screen par likhai (roman), ek ek line"""
    def a(f, M, t):
        u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
        F = ImageFont.truetype(FONT, int(size * _scale(M))); Fh = ImageFont.truetype(FONT, int(size * 1.15 * _scale(M)))
        if head:
            X_, Y_ = C.to_screen(M, x, y - 10); d.text((X_, Y_), head, font=Fh, fill=(40, 40, 200))
        for k, s_ in enumerate(lines):
            if t < t0 + k * step: break
            X_, Y_ = C.to_screen(M, x, y + (k + (1 if head else 0)) * dy); d.text((X_, Y_), s_, font=F, fill=col)
        return np.array(u)[..., ::-1].astype(np.float32)
    return a

def TITLE(text, t0):
    def a(f, M, t):
        f = f * 0.05; u = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(u)
        F = ImageFont.truetype(FONT, 170); k = min(1, (t - t0) / .4)
        d.text((W / 2, H / 2), text, font=F, fill=(int(60 * k), int(70 * k), int(235 * k)), anchor="mm")
        if t - t0 > .5: cv2.circle(u_ := np.array(u), (int(W / 2 + 640), int(H / 2 - 60)), 16, (40, 40, 255), -1, cv2.LINE_AA); return u_[..., ::-1].astype(np.float32)
        return np.array(u)[..., ::-1].astype(np.float32)
    return a

def again(t, cam, after=None):
    q = dict(SH[-1] if after is None else after); q['t'] = t; q['cam'] = cam; SH.append(q)

SEED = dict(ao_kabir=1, ao_bunty=3, ao_ramzan=2, ao_imran=4)
PEETH = dict(ao_kabir="kabir_peeth", ao_bunty="bunty_peeth", ao_ramzan="ramzan_peeth", ao_imran="kabir_peeth")
SEP = {"pehle_4c", "dhuan_4c", "sc_bunty_pehle", "sc_taala_lagana", "sc_call_kaat", "sc_imran_order", "kh_imran_pehle"}
GR = dict(khokha="night", khokha_close="night", khokha_subah="cold", gate="night", gate_subah="cold", gulmohar="night", seedhi="sick", stairwell="sick",
          corridor="sick", darwaza="sick", jhiri="sick", kamra="night", kamra_chhat="night", chulha="night", gali_side="night", sadak_side="cold", pul="night",
          khirki=None, aaj_4c=None, naya_kamra="night", **{k: "sepia" for k in SEP})
DIMB = dict(khokha=.92, khokha_close=.92, khokha_subah=.95, gate=.85, gulmohar=.85, seedhi=.8, stairwell=.8, corridor=.8, darwaza=.8, jhiri=.75, kamra=.85,
            kamra_chhat=.75, chulha=.85, gali_side=.85, sadak_side=.85, pul=.85, khirki=1., aaj_4c=1., naya_kamra=.85)
FXB = dict(corridor=[FXfog, FXmotes], darwaza=[FXmotes], jhiri=[FXmotes], seedhi=[FXmotes], stairwell=[FXfog], gate=[FXmotes], khokha=[FXmotes],
           khokha_close=[FXmotes], kamra=[FXmotes], khirki=[FXmotes], aaj_4c=[FXmotes], sadak_side=[FXfog], gali_side=[FXfog], khokha_subah=[FXfog])
CVP, CNEAR = (655, 455), (660, 760)
cpath = lambda s_, sp=0.: BG.depth_point(CVP, CNEAR, s_, sp)
_g = lambda bg, g: GR.get(bg, "night") if g == "auto" else g
_d = lambda bg, d: DIMB.get(bg, .92) if d is None else d
_f = lambda bg, fx: list(FXB.get(bg, [])) + list(fx)

def OTS(t, bg, spk, lis, side=1, items=(), look=None, nerv=.3, z=(1.45, 1.52), g="auto", dim=None, fx=(), mood=None, acts2=()):
    xs, xl = (780, 430) if side > 0 else (560, 920)
    lk = look or ((-.8, 0) if side > 0 else (.8, 0))
    acts = [P_(spk, xs, 760, 480, items=items, look=lk, nerv=nerv, seed=SEED[spk], mood=mood)]
    if lis: acts.append(K_(PEETH[lis], xl, 1010, 800, flip=side < 0))
    acts = list(acts2) + acts
    shot(t, bg, push(z[0], z[1], (.5, .5)), acts, _f(bg, fx), _g(bg, g), _d(bg, dim))

def SOLO(t, bg, spk, items=(), look=None, nerv=.3, z=2.3, x=640, g="auto", dim=None, fx=(), mood=None, z0=1.0, acts2=(), dimf=None):
    cam = (lambda t_, p: C.zoom_face(p, 0, 1, (x / 1344, (760 - 480 * .82) / 756), z)) if z0 == 1.0 else push(z0, z, (x / 1344, (760 - 480 * .82) / 756))
    shot(t, bg, cam, list(acts2) + [P_(spk, x, 760, 480, items=items, look=look, nerv=nerv, seed=SEED[spk], mood=mood)], _f(bg, fx), _g(bg, g), dimf or _d(bg, dim))

def INS(t, bg, z0=1.0, z1=1.15, c=(.5, .5), acts=(), fx=(), g="auto", dim=None, cam=None, pre=None, sway=None):
    shot(t, bg, cam or push(z0, z1, c), list(acts), list(fx), _g(bg, g), dim if dim is not None else .95, pre=pre, sway=sway)

def WIDE(t, bg, acts=(), z0=1.0, z1=1.06, c=(.5, .55), fx=(), g="auto", dim=None, cam=None, sway=None, pre=None):
    shot(t, bg, cam or push(z0, z1, c), list(acts), _f(bg, fx), _g(bg, g), _d(bg, dim), pre=pre, sway=sway)

def FACECUT(t, img, bg, x=672, y=930, h=780, z=(1.0, 1.08), fl=False, alpha=1., g="auto", dim=.6, fx=(), rot=None):
    shot(t, bg, push(z[0], z[1], (.5, .5)), [lambda f, M, t_: cutout(f, M, img, x, y, h, flip=fl, alpha=alpha, shadow=0, rot=rot(t_) if rot else 0)], list(fx), _g(bg, g), dim)

def SIL(x, y, h, t0, t1=None, a=.6, dx=0., img="imran_sil"):
    """saya: dheere ubharta, chahe to deewar par sarakta (aahat)"""
    return lambda f, M, t: cutout(f, M, img, x + dx * ss(t0, t0 + 3, t), y, h, alpha=a * ss(t0, t0 + 1.2, t) * (1 - (ss(t1, t1 + .4, t) if t1 else 0)), shadow=0, light=(1, 1, 1))

def WALKP(base, path, s0, s1, t0, dur, sp=-.4, H=640, flip=False, per=None):
    """asal cycle RAASTE ki line par (raasta usool)"""
    pr = per or (.1 if base.endswith("run") else .15)
    return lambda f, M, t: (lambda q: cutout(f, M, cyc(base, 4, pr, t), q[0], q[1], H * q[2], flip=flip))(path(lerp(s0, s1, np.clip((t - t0) / dur, 0, 1)), sp))

def WALKL(base, x0, x1, y, h, t0, dur, flip=False, per=None):
    """lateral raasta (khula kamra/sadak/gali): baayen-daayen theek"""
    pr = per or (.1 if base.endswith("run") else .15)
    return lambda f, M, t: cutout(f, M, cyc(base, 4, pr, t), lerp(x0, x1, np.clip((t - t0) / dur, 0, 1)), y, h, flip=flip)

def RIDE(img, x0, x1, y, h, t0, dur, flip=False, wob=None):
    """bike sadak par (lateral), halka uchhal; wob = ladkhadana"""
    def a(f, M, t):
        p = np.clip((t - t0) / dur, 0, 1); bob = 2.5 * np.sin(t * 19) + 1.5 * np.sin(t * 31)
        r_ = (6 * np.sin(t * 9) * ss(wob, wob + .3, t) * (1 - ss(wob + 1.6, wob + 2.2, t))) if wob else 0
        return cutout(f, M, img, lerp(x0, x1, p), y + bob, h, flip=flip, rot=r_)
    return a

TR, BLK = [], []
def tr(kind, t, *o): TR.append((t,) + (kind,) + o)
KK = lambda k: CUE[k]
KNOCK0 = [w_("0.2", "khatkhata") + k * .3 for k in range(14)]
KNOCK9 = [w_("9.3", "chaudah") + k * .34 for k in range(14)]
JHIRI = lambda t0, a=.85, t1=None: SMOKE(672, 470, 900, 260, t0, a, 1., 2., t1=t1)
DOORSM = lambda t0, a=.6: SMOKE(800, 660, 900, 620, t0, min(1., a * 1.2), 1., 1.6, col=(135, 135, 142))

# ================================================================ 0 JHALAK (corridor, raat)
WIDE(a_("0.1"), "corridor", [], 1.0, 1.25, (.49, .58))
INS(w_("0.1", "flat"), "darwaza", 1.0, 1.12, (.5, .5))
INS(w_("0.1", "pighla"), "cu_taala", 1.0, 1.18, (.45, .5), g="sick")
INS(a_("0.2", -.1), "darwaza", 1.15, 1.22, (.5, .6), acts=[K_("kabir_peeth", 500, 1030, 820)], cam=shk(push(1.15, 1.22, (.5, .6)), KNOCK0, .35))
INS(w_("0.2", "har"), "jhiri", 1.0, 1.1, (.5, .6), acts=[JHIRI(w_("0.2", "har"), .5)], cam=shk(push(1.0, 1.1, (.5, .6)), KNOCK0, .25))
INS(a_("0.3", -.1), "jhiri", 1.1, 1.22, (.5, .62), acts=[JHIRI(a_("0.3", -2), .9)])
def _hand0(f, M, t):
    t0 = w_("0.4", "chapta"); p = ss(t0, t0 + 2.2, t)
    clip = np.zeros((H, W), np.float32); _, Yc = C.to_screen(M, 0, 455); clip[int(max(0, Yc)):] = 1
    return cutout(f, M, "imranB_s4", lerp(700, 640, p), lerp(470, 640, p), lerp(110, 230, p), flip=True, shadow=0, clip=clip)
INS(a_("0.4", -.1), "jhiri", 1.15, 1.3, (.5, .7), acts=[JHIRI(a_("0.3", -2), .8), _hand0], cam=shk(push(1.15, 1.3, (.5, .7)), [KK("s0")], 1.4), fx=[FXspeed(KK("s0"))])
TT = a_("0.5", -.15)
INS(TT, "darwaza", acts=[TITLE("AAKHRI ORDER", TT)], g=None, dim=1.)
BLK += [(e_("0.4", .2), TT)]

# ================================================================ 1 KHOKHA (raat): Bunty ke usool
tr("lights_out", a_("1.1", -.7), (W * .5, H * .3))
WIDE(a_("1.1"), "khokha", [K_("bunty_s1", 860, 650, 330), K_("sonu_khara", 380, 640, 330)], 1.0, 1.06, (.55, .55), sway=[{"poly": [[700, 140], [1000, 140], [1000, 330], [700, 330]], "amp": 2, "rate": .4}])
INS(w_("1.1", "jama"), "sc_chai", 1.0, 1.1, (.5, .55))
WIDE(a_("1.2"), "khokha", [K_("bunty_s1", 860, 650, 330), WALKL("kabir_walk", 120, 500, 735, 470, a_("1.2"), 4.2)], 1.0, 1.05, (.45, .55))
INS(w_("1.2", "guchhe"), "cu_chaabi", 1.0, 1.2, (.5, .55), g="night")
OTS(a_("1.3", -.1), "khokha_close", "ao_bunty", "ao_kabir", 1, items=[("nod", w_("1.3", "bunty"), None, {"n": 1, "amp": 4})], mood="smile")
OTS(a_("1.4", -.1), "khokha_close", "ao_kabir", "ao_bunty", -1, items=[("nod", w_("1.4", "jitna"), None, {"n": 1, "amp": 4})])
OTS(a_("1.5", -.1), "khokha_close", "ao_bunty", "ao_kabir", 1, items=[("head_tilt", w_("1.5", "order"), None, {"ang": 3})], mood="neutral")
INS(w_("1.5", "gulmohar"), "gulmohar", 1.0, 1.12, (.45, .45))
SOLO(w_("1.5", "har"), "khokha_close", "ao_bunty", look=(-.6, 0), z=2.3, x=780, mood="neutral")
OTS(a_("1.6", -.1), "khokha_close", "ao_kabir", "ao_bunty", -1, items=[("head_tilt", a_("1.6", .3), None, {"ang": 4})])
OTS(a_("1.7", -.1), "khokha_close", "ao_bunty", "ao_kabir", 1, look=(.6, -.1), mood="fear")
INS(w_("1.7", "aag"), "gulmohar", 1.15, 1.35, (.52, .25))
INS(w_("1.7", "taala"), "cu_taala", 1.0, 1.15, g="night")
INS(a_("1.8", -.1), "cu_chai", 1.0, 1.15, g="night")
SOLO(w_("1.8", "uff"), "khokha_close", "ao_kabir", items=[("freeze", w_("1.8", "uff"), None)], look=(0, .2), z=2.5, x=560, mood="neutral", nerv=0)
OTS(a_("1.9", -.1), "khokha_close", "ao_bunty", "ao_kabir", 1, items=[("nod", w_("1.9", "order"), None, {"n": 1, "amp": 3}), ("nod", w_("1.9", "saamaan"), None, {"n": 1, "amp": 3})], mood="neutral")
INS(w_("1.9", "ghanti"), "cu_thaila", 1.0, 1.12, g="night")
SOLO(w_("1.9", "andar"), "khokha_close", "ao_bunty", items=[("head_tilt", w_("1.9", "bilkul"), None, {"ang": -3})], look=(-.5, 0), z=2.4, x=780, mood="angry")
OTS(a_("1.10", -.1), "khokha_close", "ao_kabir", "ao_bunty", -1)
OTS(a_("1.11", -.1), "khokha_close", "ao_bunty", "ao_kabir", 1, mood="fear", look=(-.7, .1))
INS(w_("1.11", "bike"), "pul", 1.0, 1.14, (.62, .55), fx=[FXfog])
SOLO(a_("1.12", -.05), "khokha_close", "ao_bunty", look=(-.9, 0), z=2.7, z0=2.2, x=780, mood="smile")
OTS(w_("1.12", "mazaak"), "khokha_close", "ao_kabir", "ao_bunty", -1, items=[("flinch", w_("1.12", "mazaak", 0, -.6), w_("1.12", "mazaak", 0, .4))])
WIDE(a_("1.13", -.1), "khokha", [WALKL("bunty_walk", 760, 1300, 735, 470, a_("1.13"), 5.5), P_("ao_kabir", 420, 735, 470, look=(.8, 0), seed=1)], 1.0, 1.05)
WIDE(w_("1.13", "hamesha"), "gali_side", [WALKL("bunty_walk", 1250, 300, 700, 430, w_("1.13", "hamesha"), 5.5, flip=True)], 1.0, 1.05)

# ================================================================ 2 KABIR KA KAMRA: pehla order
tr("lights_out", a_("2.1", -.7), (W * .55, H * .2))
WIDE(a_("2.1"), "kamra", [K_("kabir_s1", 290, 660, 330)], 1.0, 1.08, (.35, .6), dim=tube(3, .3, .7))
INS(w_("2.1", "ting"), "cu_phone", 1.0, 1.1, (.4, .5), acts=[PHONE(["Gulmohar Apts", "Flat 4-C", "Naam: ----"], w_("2.1", "naya"), head="NAYA ORDER")], g="night")
INS(a_("2.2", -.1), "cu_phone", 1.1, 1.2, (.38, .55), acts=[PHONE(["2 x Thanda paani", "1 x Maggi"], a_("2.2", .4), head="ORDER")], g="night")
SOLO(a_("2.3", -.1), "kamra", "ao_kabir", look=(.4, .3), z=2.3, x=760, mood="neutral", dimf=tube(3, .3, .7))
INS(a_("2.4", -.1), "chulha", 1.0, 1.12, (.5, .45))
SOLO(w_("2.4", "kehta"), "kamra", "ao_kabir", items=[("head_tilt", w_("2.4", "kehta"), None, {"ang": -4})], look=(-.5, .2), z=2.6, x=760, mood="sad", dimf=tube(3, .3, .7))

# ================================================================ 3 GULMOHAR GATE: Ramzan
tr("ink", a_("3.1", -.6))
WIDE(a_("3.1"), "gulmohar", [WALKL("kabir_walk", 150, 520, 690, 200, a_("3.1"), 5.5)], 1.0, 1.08, (.45, .6))
WIDE(w_("3.1", "gate"), "gate", [K_("ramzan_s1", 900, 735, 400)], 1.0, 1.08, (.62, .6))
OTS(a_("3.2", -.1), "gate", "ao_ramzan", "ao_kabir", 1, look=(-.7, 0), mood="neutral")
OTS(a_("3.3", -.1), "gate", "ao_kabir", "ao_ramzan", -1)
INS(a_("3.4", -.1), "cu_radio", 1.0, 1.15, cam=shk(push(1.0, 1.15), [KK("k1")], .5), fx=[lambda f, t, M: FX.glitch(f, t, .6 * window(t, KK("k1"), KK("k1") + 2.5, .2, .4), 3)], g="night")
OTS(a_("3.5", -.1), "gate", "ao_ramzan", "ao_kabir", 1, mood="fear", look=(-.5, -.2))
INS(w_("3.5", "seedhiyon"), "stairwell", 1.0, 1.12, acts=[SMOKE(670, 760, 1300, 700, w_("3.5", "seedhiyon"), .7, 1., 2.)])
SOLO(w_("3.5", "chaudah"), "gate", "ao_ramzan", items=[("nod", w_("3.5", "gina"), None, {"n": 1, "amp": 4})], look=(-.4, 0), z=2.4, x=780, mood="fear")
OTS(a_("3.6", -.1), "gate", "ao_kabir", "ao_ramzan", -1)
SOLO(a_("3.7", -.1), "gate", "ao_ramzan", look=(-.3, .3), z=2.3, x=780, mood="sad", nerv=.5)
INS(w_("3.7", "fire"), "gulmohar", 1.1, 1.3, (.35, .35))
INS(w_("3.7", "darwaza"), "darwaza", 1.0, 1.1, (.5, .45), g="sick")

# ================================================================ 4 SEEDHIYAN + PEHLA THAILA
tr("lights_out", a_("4.1", -.7), (W * .4, H * .3))
INS(a_("4.1"), "stairwell", cam=hh(push(1.0, 1.25, (.5, .45)), .8), dim=.85, g="sick")
WIDE(w_("4.1", "balb"), "seedhi", [P_("ao_kabir", 980, 735, 430, look=(-.6, .3), nerv=.6, seed=1)], 1.0, 1.06, (.6, .55), dim=tube(7, .8, .45))
INS(w_("4.1", "nishan"), "cu_pair", 1.0, 1.15, (.5, .5), g="sick")
WIDE(a_("4.2", -.1), "seedhi", [P_("ao_kabir", 980, 735, 430, items=[("flinch", KK("k3") - .1, KK("k3") + .5)], look=(-.7, .2), nerv=.8, seed=1, mood="fear")], 1.04, 1.1, (.6, .55),
     cam=shk(push(1.04, 1.1, (.6, .55)), [KK("k3")], .8))
SOLO(w_("4.2", "bas"), "seedhi", "ao_kabir", look=(-.5, .2), z=2.4, x=980, mood="neutral", nerv=.6)
WIDE(a_("4.3", -.1), "corridor", [WALKP("kabir_walk", cpath, .95, .62, a_("4.3"), 6.0, -.3, 560)], 1.0, 1.1, (.49, .6))
INS(w_("4.3", "dhuen"), "darwaza", 1.0, 1.1)
INS(w_("4.3", "pighla"), "cu_taala", 1.0, 1.18, g="sick")
INS(a_("4.4", -.1), "sc_thaila", 1.0, 1.08, g="sick")
SOLO(w_("4.4", "mura"), "corridor", "ao_kabir", look=(.2, .2), z=2.2, x=660, mood="neutral", nerv=.5)
SOLO(a_("4.5", -.1), "corridor", "ao_kabir", items=[("freeze", KK("k4"), None)], look=(.9, 0), z=2.6, z0=2.2, x=660, mood="fear", nerv=1, fx=[FXunder(660, 420, .4)])
INS(w_("4.5", "lambi"), "jhiri", 1.0, 1.1, acts=[JHIRI(w_("4.5", "lambi"), .55)])
INS(a_("4.6", -.1), "cu_chaabi", 1.1, 1.3, (.5, .55), g="sick")
WIDE(w_("4.6", "chaabi"), "seedhi", [WALKL("kabir_walk", 1100, 640, 735, 430, w_("4.6", "chaabi"), 4.0, flip=True)], 1.0, 1.05, (.55, .55))
def _hang(f, M, t):
    t0 = KK("s1"); y = lerp(-40, 300, out_cubic(np.clip((t - t0 + .15) / .35, 0, 1)))
    return cutout(f, M, "imranB_s3", 700, y, 520, flip=False, shadow=0, rot=2 * np.sin(t * 1.3))
INS(a_("4.7", -.1), "stairwell", 1.12, 1.2, (.5, .4), acts=[_hang], cam=shk(push(1.12, 1.2, (.5, .4)), [KK("s1")], 1.3), fx=[FXspeed(KK("s1"))], g="sick", dim=.85)
SOLO(w_("4.7", "gardan"), "seedhi", "ao_kabir", items=[("tremble", w_("4.7", "gardan"), None, {"amp": .5})], look=(0, -1), z=2.4, x=640, mood="fear", nerv=1, fx=[FXunder(640, 420, .5)])
INS(a_("4.8", -.05), "stairwell", acts=[K_("imranB_f2", 900, 660, 460, flip=True, shadow=0)], cam=push(1.05, 1.12, (.55, .5)), g="sick", dim=.6)
INS(a_("4.9", -.1), "stairwell", 1.12, 1.16, (.5, .4), acts=[lambda f, M, t: _hang(f, M, t) if t < a_("4.9", .5) else f], dim=lambda t: 0 if a_("4.9", .25) < t < a_("4.9", .9) else .85, g="sick")
WIDE(w_("4.9", "ramzan"), "gate", [K_("ramzan_s1", 900, 735, 400)], 1.04, 1.1, (.62, .6), fx=[lambda f, t, M: FX.glitch(f, t, .5 * window(t, KK("k5"), KK("k5") + 2, .2, .4), 2)])
OTS(a_("4.10", -.1), "gate", "ao_ramzan", "ao_kabir", 1, mood="neutral")
OTS(a_("4.11", -.1), "gate", "ao_kabir", "ao_ramzan", -1, items=[("tremble", a_("4.11"), None, {"amp": .4})], nerv=1, mood="fear")
SOLO(a_("4.12", -.1), "gate", "ao_ramzan", look=(-.3, 0), z=2.6, x=780, mood="neutral", nerv=0, fx=[FXunder(780, 420, .35)])

# ================================================================ 5 KHOKHA SHAAM + SONU KA VIDEO
tr("ink", a_("5.1", -.6))
WIDE(a_("5.1"), "khokha", [K_("bunty_s1", 860, 650, 330), K_("sonu_khara", 1150, 735, 450), WALKL("kabir_walk", 120, 480, 735, 470, a_("5.1"), 3.5)], 1.0, 1.05, g=None, dim=.85)
OTS(a_("5.2", -.1), "khokha_close", "ao_bunty", "ao_kabir", 1, items=[("nod", a_("5.2", .3), None, {"n": 2, "amp": 3})], mood="smile")
OTS(a_("5.3", -.1), "khokha_close", "ao_kabir", "ao_bunty", -1)
OTS(a_("5.4", -.1), "khokha_close", "ao_bunty", "ao_kabir", 1, items=[("head_tilt", w_("5.4", "pagle"), None, {"ang": 3})], mood="smile")
SOLO(w_("5.4", "bas"), "khokha_close", "ao_bunty", look=(-.6, 0), z=2.4, x=780, mood="neutral")
WIDE(a_("5.5", -.1), "khokha", [K_("sonu_khara", 700, 735, 470), P_("ao_kabir", 380, 735, 470, look=(.8, 0), seed=1)], 1.05, 1.12, (.45, .55), g=None, dim=.85)
FACECUT(w_("5.5", "video"), "sonu_f2", "khokha_close", 760, 760, 560, dim=.85)
INS(a_("5.6", -.1), "sc_sonu_chheen", 1.0, 1.1)
SOLO(a_("5.7", -.1), "khokha_close", "ao_kabir", items=[("tremble", a_("5.7"), None, {"amp": .3})], look=(.8, 0), z=2.2, x=560, mood="fear", nerv=1)
WIDE(e_("5.7", -.4), "gali_side", [RIDE("sonu_bike", 200, 1400, 690, 330, e_("5.7", -.4), 2.6)], 1.0, 1.04)
INS(a_("5.8", -.1), "corridor", cam=hh(push(1.0, 1.25, (.49, .58)), 1.4), fx=[FXvhs], g="sick", dim=.7)
INS(w_("5.8", "ghanti"), "darwaza", cam=hh(push(1.05, 1.15, (.5, .5)), 1.2), fx=[FXvhs], g="sick", dim=.75)
INS(a_("5.9", -.05), "jhiri", cam=hh(push(1.1, 1.2, (.5, .6)), 1.0), acts=[JHIRI(a_("5.9", -1), .6)], fx=[FXvhs], g="sick", dim=.7)
INS(a_("5.10", -.1), "darwaza", cam=hh(push(1.1, 1.18, (.5, .55)), 1.5), fx=[FXvhs], g="sick", dim=.75)
INS(a_("5.11", -.1), "jhiri", acts=[SMOKE(672, 470, 1000, 500, KK("s2") - .3, .95, 1., .8)], cam=shk(hh(push(1.1, 1.35, (.5, .5)), 1.6), [KK("s2")], 1.4), fx=[FXvhs, FXspeed(KK("s2"))], g="sick", dim=.7)
BLK += [(w_("5.11", "screen"), a_("5.12", -.15))]
INS(a_("5.12", -.15), "kh_sonu", 1.0, 1.15, (.6, .45), g="cold")
INS(w_("5.12", "munh"), "kh_sonu", 1.3, 1.55, (.66, .32), g="cold")

# ================================================================ 6 KAMRA: band phone, chhat ka bhoot
tr("lights_out", a_("6.1", -.7), (W * .55, H * .2))
WIDE(a_("6.1"), "kamra", [K_("kabir_s1", 290, 660, 330)], 1.0, 1.06, (.4, .6), dim=tube(5, .3, .7))
SOLO(w_("6.1", "batti"), "kamra", "ao_kabir", look=(.5, .1), z=2.2, x=760, mood="fear", nerv=.8, dimf=tube(5, .3, .7))
CURT = [{"poly": [[525, 105], [665, 105], [665, 255], [525, 255]], "amp": 9, "rate": 2.2}]
INS(a_("6.2", -.1), "kamra", acts=[P_("ao_kabir", 300, 745, 470, items=[("flinch", KK("k7") - .1, KK("k7") + .5)], look=(.8, -.2), nerv=1, seed=1, mood="fear")],
    cam=shk(push(1.1, 1.18, (.45, .4)), [KK("k7")], .9), sway=CURT, g="night", dim=.8)
INS(a_("6.3", -.1), "cu_missed", 1.0, 1.15, (.6, .5), g="night", dim=lambda t: .35 if t < KK("k8") else .95)
INS(a_("6.4", -.1), "cu_phone", 1.05, 1.18, (.4, .5), acts=[PHONE(["Flat 4-C", "Paani + Maggi", "Note: Jaldi aana.", "Andar bohat", "garmi hai."], a_("6.4", .3), .9, head="NAYA ORDER")], g="night")
SOLO(a_("6.5", -.1), "kamra", "ao_kabir", items=[("tremble", a_("6.5"), None, {"amp": .5}), ("shake_head", a_("6.5", .2), a_("6.5", 1.8), {})], look=(0, .3), z=2.3, x=760, mood="fear", nerv=1, dimf=tube(5, .5, .6))
INS(e_("6.5", -.3), "cu_missed", 1.15, 1.25, (.6, .5), cam=shk(push(1.15, 1.25, (.6, .5)), [w_("6.6", "toot")], .8), g="night",
    fx=[lambda f, t, M: FX.glitch(f, t, 1.2 * window(t, w_("6.6", "toot"), w_("6.6", "toot", 0, 1.2), .05, .5), 6)])
INS(a_("6.6", -.1), "cu_missed", 1.25, 1.3, (.6, .5), g="night", dim=lambda t: .9 if t < w_("6.6", "toot", 0, .3) else .35,
    fx=[lambda f, t, M: FX.glitch(f, t, 1.2 * window(t, w_("6.6", "toot"), w_("6.6", "toot", 0, 1.2), .05, .5), 6)])
INS(w_("6.6", "rasoi"), "chulha", 1.0, 1.15, (.55, .45), cam=shk(push(1.0, 1.15, (.55, .45)), [KK("k9")], .6), dim=lambda t: .4 if t < KK("k9") else .9)
SOLO(w_("6.6", "patila"), "kamra", "ao_kabir", look=(.9, .1), z=2.2, x=640, mood="fear", nerv=.9)
INS(a_("6.7", -.1), "chulha", 1.15, 1.25, (.55, .45))
SOLO(w_("6.7", "chhat"), "kamra", "ao_kabir", look=(0, -.6), z=2.5, x=640, mood="fear", nerv=1, fx=[FXblood(w_("6.7", "boond"), 600, 520, (18, 16, 18))])
INS(a_("6.8", -.1), "sc_chhat", 1.1, 1.25, (.45, .45), cam=shk(push(1.1, 1.25, (.45, .45)), [KK("s3")], 1.4), fx=[FXspeed(KK("s3"))])
INS(w_("6.8", "kaagaz"), "kamra_chhat", acts=[K_("imranB_s2", 672, 460, 420, shadow=0), SMOKE(672, 560, 300, 300, w_("6.8", "kaagaz"), .5, 0., 2.)], cam=push(1.0, 1.15, (.5, .4)), dim=.8)
SOLO(w_("6.8", "munh"), "kamra", "ao_kabir", items=[("tremble", w_("6.8", "munh"), None, {"amp": .6})], look=(0, -1), z=2.5, x=640, mood="fear", nerv=1,
     acts2=[SMOKE(640, 300, 260, 300, w_("6.8", "munh"), .55, 0., 2.)])
FACECUT(a_("6.9", -.05), "imranB_f1", "kamra_chhat", 900, 900, 760, fl=True, dim=.6)
WIDE(a_("6.10", -.1), "kamra", [WALKL("kabir_run", 1000, 470, 745, 470, a_("6.10"), 2.2, flip=True)], 1.0, 1.05, (.5, .55))
INS(w_("6.10", "kundi"), "kamra", acts=[SIL(900, 560, 420, w_("6.10", "kundi"), None, .55, -280),
                                         P_("ao_kabir", 400, 745, 480, items=[("tremble", w_("6.10", "kundi"), None, {"amp": .5})], look=(-.9, 0), nerv=1, seed=1, mood="fear")],
    cam=hh(push(1.25, 1.35, (.35, .45)), .8), g="night", dim=.7)
WIDE(a_("6.11", -.1), "gali_side", [K_("kabir_s5", 520, 700, 300)], 1.05, 1.1, (.4, .6))
INS(w_("6.11", "kamra"), "kamra_chhat", 1.0, 1.08, dim=.8)
INS(w_("6.11", "chhat"), "cu_chhat_nishan", 1.0, 1.15, g="night")

# ================================================================ 7 SADAK: helmet par haath
tr("ink", a_("7.1", -.6))
WIDE(a_("7.1"), "sadak_side", [RIDE("kabir_bike", -100, 1450, 610, 330, a_("7.1"), 6.0)], cam=drift(1.06, (.45, .5), (.55, .5)))
FACECUT(w_("7.1", "helmet"), "kabir_helmet", "sadak_side", 700, 820, 760, dim=.7)
INS(a_("7.2", -.1), "sc_visor", 1.0, 1.08, cam=shk(hh(push(1.0, 1.08), .8), [KK("s4")], 1.5), fx=[FXspeed(KK("s4"))], g="cold")
WIDE(a_("7.3", -.1), "sadak_side", [RIDE("kabir_bike", 300, 900, 610, 330, a_("7.3", -.1), 2.5, wob=a_("7.3"))], 1.08, 1.12)
INS(w_("7.3", "sheesha", 1), "cu_visor", 1.0, 1.15, g="cold")

# ================================================================ 8 KHOKHA SUBAH: Bunty ka sach
tr("lights_out", a_("8.1", -.7), (W * .5, H * .3))
WIDE(a_("8.1"), "khokha_subah", [K_("bunty_s6", 760, 680, 340), WALKL("kabir_walk", 100, 420, 745, 470, a_("8.1"), 3.5)], 1.0, 1.06)
SOLO(w_("8.1", "aankhon"), "khokha_subah", "ao_bunty", look=(-.3, .3), z=2.4, x=780, mood="sad", nerv=.5)
OTS(a_("8.2", -.1), "khokha_subah", "ao_kabir", "ao_bunty", -1, mood="angry")
INS(a_("8.3", -.1), "khokha_subah", 1.55, 1.7, (.46, .5), acts=[
    lambda f, M, t: cutout(f, M, "imranB_f6", 613, 375, 170, shadow=0, alpha=.3 * window(t, KK("k13") - .2, KK("k13") + 1.4, .3, .5), light=(1.1, 1.1, 1.1)),
    SMOKE(613, 385, 120, 160, a_("8.3", -1), .35, 1., 1., col=(205, 205, 210))], g="cold", dim=.95)
OTS(a_("8.4", -.1), "khokha_subah", "ao_bunty", "ao_kabir", 1, look=(-.3, .3), mood="sad")
INS(w_("8.4", "pehla"), "sc_bunty_pehle", 1.0, 1.1)
INS(a_("8.5", -.1), "sc_bunty_pehle", 1.1, 1.2, (.45, .5))
INS(w_("8.5", "andar"), "dhuan_4c", 1.0, 1.1, acts=[SMOKE(672, 760, 1300, 600, w_("8.5", "andar"), .4, 1., 2.)])
SOLO(w_("8.5", "taala", 1), "khokha_subah", "ao_bunty", look=(0, .4), z=2.5, x=780, mood="sad", nerv=.6)
OTS(a_("8.6", -.1), "khokha_subah", "ao_kabir", "ao_bunty", -1, mood="angry", items=[("head_tilt", a_("8.6", .2), None, {"ang": -3})])
SOLO(a_("8.7", -.1), "khokha_subah", "ao_bunty", items=[("tremble", a_("8.7"), None, {"amp": .3})], look=(-.6, 0), z=2.3, x=780, mood="fear", nerv=1)
OTS(w_("8.7", "yahi"), "khokha_subah", "ao_bunty", "ao_kabir", 1, mood="angry", nerv=.8)
OTS(a_("8.8", -.1), "khokha_subah", "ao_kabir", "ao_bunty", -1, mood="neutral")
SOLO(a_("8.9", -.1), "khokha_subah", "ao_bunty", look=(-.2, .4), z=2.6, x=780, mood="neutral", nerv=0)
SOLO(a_("8.10", -.1), "khokha_subah", "ao_kabir", look=(.5, .1), z=2.2, z0=1.6, x=560, mood="neutral")

# ================================================================ 9 CORRIDOR: Bunty ki maut
tr("lights_out", a_("9.1", -.7), (W * .5, H * .25))
WIDE(a_("9.1"), "corridor", [WALKP("bunty_walk", cpath, .95, .66, a_("9.1"), 6.5, -.25, 560)], 1.0, 1.1, (.49, .6), dim=tube(9, .4, .6))
INS(w_("9.1", "ghutnon"), "sc_bunty_ghutne", 1.0, 1.1, g="sick")
INS(a_("9.2", -.1), "sc_bunty_ghutne", 1.1, 1.2, (.6, .55), g="sick")
SOLO(w_("9.2", "main", 1), "corridor", "ao_bunty", items=[("tremble", w_("9.2", "main", 1), None, {"amp": .4})], look=(0, -.2), z=2.4, x=660, mood="fear", nerv=1)
INS(a_("9.3", -.1), "darwaza", 1.05, 1.15, cam=shk(push(1.05, 1.15), KNOCK9, .3), g="sick", dim=.75)
INS(a_("9.4", -.05), "jhiri", 1.1, 1.2, acts=[JHIRI(a_("9.4", -1.5), .7)], g="sick", dim=.7)
INS(a_("9.5", -.1), "kh_bunty", 1.08, 1.2, (.55, .45), cam=shk(push(1.08, 1.2, (.55, .45)), [KK("s5")], 1.4), fx=[FXspeed(KK("s5")), FXblood(w_("9.5", "khoon"), 650, 330)], g="sick")
FACECUT(a_("9.6", -.05), "bunty_f6", "corridor", 672, 900, 780, dim=.7, fx=[])
INS(a_("9.7", -.1), "kh_bunty", 1.25, 1.4, (.6, .4), cam=shk(push(1.25, 1.4, (.6, .4)), [w_("9.7", "takraya")], 1.0), g="sick")
INS(w_("9.7", "kabir"), "sc_kheench", 1.0, 1.1, g="sick")
INS(w_("9.7", "joota"), "cu_joota", 1.0, 1.15, g="sick")
INS(a_("9.8", -.1), "corridor", acts=[K_("bunty_s5", 640, 560, 150), SMOKE(600, 545, 120, 120, a_("9.8"), .5, 1., 1.)], cam=push(1.3, 1.45, (.48, .7)), dim=.7)
INS(a_("9.9", -.1), "cu_taala", 1.0, 1.1, cam=shk(push(1.0, 1.1), [KK("k15")], .35), g="sick")
INS(w_("9.9", "jeb"), "cu_chaabi_garam", 1.0, 1.15, g="sick")
SOLO(w_("9.9", "socha"), "corridor", "ao_kabir", look=(.3, .3), z=2.4, x=660, mood="neutral", nerv=.7)

# ================================================================ 10 KHOKHA: jhooti jeet, Immi ki call, ghaseetna
tr("ink", a_("10.1", -.6))
WIDE(a_("10.1"), "khokha", [K_("kabir_s1", 860, 650, 330)], 1.0, 1.08, (.6, .55))
INS(w_("10.1", "chaudah"), "cu_ghari", 1.0, 1.15, g="night")
INS(a_("10.2", -.1), "cu_phone", 1.0, 1.1, (.4, .5), acts=[PHONE(["Koi order nahi"], a_("10.2", .5), head="2:30 AM")], g="night")
SOLO(w_("10.2", "pehli"), "khokha_close", "ao_kabir", look=(.2, .2), z=2.3, x=560, mood="neutral", nerv=.2)
SOLO(a_("10.3", -.1), "khokha_close", "ao_kabir", items=[("nod", a_("10.3", .2), None, {"n": 1, "amp": 4})], look=(.3, .1), z=2.4, x=560, mood="sad")
INS(a_("10.4", -.1), "khokha_close", 1.4, 1.55, (.68, .45), g="night")
WIDE(a_("10.5", -.1), "khokha_close", [P_("ao_kabir", 470, 760, 480, items=[("flinch", KK("k16") - .1, KK("k16") + .5)], look=(.9, 0), nerv=1, seed=1, mood="fear"),
                                        P_("ao_ramzan", 870, 760, 470, look=(-.8, 0), seed=2)], 1.05, 1.1, cam=shk(push(1.05, 1.1), [KK("k16")], .7))
OTS(a_("10.6", -.1), "khokha_close", "ao_ramzan", "ao_kabir", 1, mood="neutral")
OTS(a_("10.7", -.1), "khokha_close", "ao_kabir", "ao_ramzan", -1, mood="fear")
OTS(a_("10.8", -.1), "khokha_close", "ao_ramzan", "ao_kabir", 1, mood="neutral", items=[("nod", w_("10.8", "chala"), None, {"n": 1, "amp": 3})])
INS(w_("10.8", "police"), "cu_taala", 1.0, 1.15, g="sick")
INS(a_("10.9", -.1), "cu_phone", 1.0, 1.12, (.4, .5), acts=[PHONE(["calling..."], w_("10.9", "immi"), head="IMMI")], g="night")
SOLO(w_("10.9", "immi"), "khokha_close", "ao_kabir", items=[("freeze", w_("10.9", "immi"), None)], look=(0, .4), z=2.5, x=560, mood="fear", nerv=1)
OTS(a_("10.10", -.1), "khokha_close", "ao_ramzan", "ao_kabir", 1, mood="neutral")
INS(a_("10.11", -.1), "cu_phone", 1.05, 1.15, (.4, .5), acts=[PHONE(["missed call (13)"], a_("10.11", .8), head="IMMI")], cam=shk(push(1.05, 1.15, (.4, .5)), [a_("10.11", 1.0), a_("10.11", 2.5), a_("10.11", 4.)], .25), g="night")
SOLO(w_("10.11", "terah"), "khokha_close", "ao_kabir", items=[("tremble", w_("10.11", "terah"), None, {"amp": .4})], look=(0, .4), z=2.5, x=560, mood="fear", nerv=1)
INS(a_("10.12", -.1), "cu_phone", 1.1, 1.2, (.4, .5), acts=[PHONE(["call connected", "00:01"], a_("10.12", .5), head="IMMI")], g="night")
WIDE(w_("10.12", "battiyan"), "khokha", [P_("ao_kabir", 640, 735, 470, look=(.3, -.2), nerv=1, seed=1, mood="fear")], 1.05, 1.08, dim=lambda t: .9 if t < KK("k18") else .22)
FACECUT(a_("10.13", -.05), "imranB_f2", "khokha", 900, 860, 700, fl=True, dim=.2)
SOLO(e_("10.13", -.6), "khokha_close", "ao_kabir", look=(.8, 0), z=2.5, x=560, mood="fear", nerv=1, dim=.35, fx=[FXunder(560, 420, .6)])
INS(a_("10.14", -.1), "sc_ramzan", 1.05, 1.2, (.4, .45), cam=shk(push(1.05, 1.2, (.4, .45)), [KK("s6")], 1.5), fx=[FXspeed(KK("s6")), FXflash(KK("s6"), .5)], g="night")
INS(a_("10.15", -.1), "sc_ghaseet", 1.0, 1.15, (.4, .55), cam=shk(hh(push(1.0, 1.15, (.4, .55)), 1.2), [KK("s7")], 1.2), fx=[FXspeed(KK("s7"))])
INS(a_("10.16", -.1), "sc_seedhi", 1.0, 1.15, (.45, .45), cam=shk(hh(push(1.0, 1.15, (.45, .45)), 1.2), [KK("s8")], 1.2), fx=[FXspeed(KK("s8"))], g="sick")
INS(w_("10.16", "railing"), "stairwell", acts=[K_("imranB_s7", 900, 700, 460, flip=True, shadow=0)], cam=hh(push(1.1, 1.25, (.6, .5)), 1.4), g="sick", dim=.7)

# ================================================================ 11 DARWAZA: palta, flashback, khatma
tr("lights_out", a_("11.1", -.6), (W * .5, H * .4))
INS(a_("11.1"), "sc_chipka", 1.0, 1.12, (.4, .45), acts=[SMOKE(900, 700, 700, 600, a_("11.1"), .45, 1., 2.)], g="sick")
INS(w_("11.1", "pighla"), "cu_taala", 1.15, 1.35, g="sick")
INS(a_("11.2", -.3), "cu_taala", 1.35, 1.6, (.5, .55), g="sick", dim=.85)
SOLO(e_("11.2", .3), "darwaza", "ao_kabir", items=[("freeze", e_("11.2", .3), None)], look=(0, 0), z=2.8, z0=2.4, x=660, mood="fear", nerv=0, dim=.7)
INS(a_("11.3", -.2), "pehle_4c", 1.0, 1.1, (.4, .55))
INS(w_("11.3", "maggi"), "chulha", 1.0, 1.12, g="sepia")
INS(w_("11.3", "taala"), "sc_taala_lagana", 1.0, 1.12)
INS(a_("11.4", -.1), "sc_call_kaat", 1.0, 1.1, (.55, .5))
INS(w_("11.4", "kaat"), "cu_phone", 1.0, 1.12, (.4, .5), acts=[PHONE(["call rejected"], w_("11.4", "kaat", 0, .3), head="IMMI")], g="sepia")
INS(w_("11.4", "chaudah"), "sc_call_kaat", 1.15, 1.3, (.62, .45))
INS(a_("11.5", -.1), "sc_imran_order", 1.0, 1.12, (.5, .45))
INS(w_("11.5", "taake"), "dhuan_4c", 1.0, 1.12, acts=[SMOKE(672, 760, 1300, 650, w_("11.5", "taake", 0, -2), .55, 1., 2.)])
INS(a_("11.6", -.1), "sc_bunty_pehle", 1.05, 1.15, (.5, .5))
INS(w_("11.6", "imran"), "kh_imran_pehle", 1.0, 1.12, (.6, .5), fx=[FXblood(w_("11.6", "jhiri"), 1060, 300)])
INS(a_("11.7", -.15), "sc_chipka", 1.1, 1.2, (.45, .4), acts=[SMOKE(900, 700, 700, 600, a_("11.7"), .5, 1., 1.)], g="sick")
SOLO(w_("11.7", "chahe"), "darwaza", "ao_kabir", items=[("tremble", w_("11.7", "chahe"), None, {"amp": .5})], look=(.7, 0), z=2.5, x=520, mood="sad", nerv=1, dim=.7,
     acts2=[SMOKE(900, 700, 500, 600, w_("11.7", "chahe"), .5, 1., 1.)])
INS(a_("11.8", -.1), "darwaza", 1.0, 1.1, acts=[DOORSM(a_("11.8", -1), .85)], g="sick", dim=.7)
INS(w_("11.8", "gale"), "sc_chipka", 1.2, 1.32, (.42, .4), acts=[SMOKE(800, 700, 800, 700, w_("11.8", "gale"), .7, 1., 1.)], g="sick")
INS(a_("11.9", -.1), "sc_chipka", 1.1, 1.15, (.4, .45), g="sick", dim=.8)
INS(w_("11.9", "guchha"), "cu_chaabi_garam", 1.0, 1.18, g="sick")
INS(w_("11.9", "terah"), "cu_ghari", 1.0, 1.12, g="sick")
INS(a_("11.10", -.1), "cu_taala", 1.2, 1.3, cam=shk(push(1.2, 1.3), [w_("11.10", "ghoomi")], .4), g="sick")
INS(w_("11.10", "nange"), "kh_haath", 1.0, 1.1, (.6, .5), g="sick")
INS(a_("11.11", -.1), "kh_haath", 1.15, 1.3, (.7, .5), cam=shk(push(1.15, 1.3, (.7, .5)), [KK("s9"), w_("11.11", "khatak")], 1.2), fx=[FXspeed(KK("s9")), FXflash(w_("11.11", "khatak"), .35)], g="sick")
INS(a_("11.12", -.1), "darwaza", 1.0, 1.15, acts=[DOORSM(a_("11.12", .5), 1.)], fx=[FXflash(w_("11.12", "khula"), .45)], cam=shk(push(1.0, 1.15), [w_("11.12", "khula")], .8), g="sick")
INS(a_("11.13", -.1), "sc_gala", 1.05, 1.2, (.6, .4), cam=shk(push(1.05, 1.2, (.6, .4)), [KK("s10")], 1.6), fx=[FXspeed(KK("s10"))], g="sick")
INS(w_("11.13", "haddiyon"), "sc_gala", 1.35, 1.55, (.72, .35), g="sick")
FACECUT(w_("11.13", "hatheli"), "imran_phone", "darwaza", 700, 860, 760, dim=.45)
INS(e_("11.13", .3), "sc_gala", 1.2, 1.22, (.6, .4), g="sick", dim=.8)
SOLO(a_("11.14", -.1), "darwaza", "ao_kabir", look=(.8, -.1), z=2.4, x=560, mood="sad", nerv=.3, dim=.75)
INS(w_("11.14", "ab"), "sc_gala", 1.15, 1.25, (.55, .4), g="sick", dim=.85)
INS(a_("11.15", -.1), "khirki", 1.0, 1.12, (.5, .45))
INS(w_("11.15", "saans"), "sc_sukoon", 1.0, 1.1, (.4, .5), g=None)
INS(a_("11.16", -.1), "sc_sukoon", 1.15, 1.3, (.3, .4), g=None)
OTS(a_("11.17", -.1), "khirki", "ao_imran", "ao_kabir", 1, look=(-.7, 0), mood="smile", g=None, dim=1.)
INS(a_("11.18", -.1), "sc_raakh", 1.0, 1.1, (.45, .45), g=None, fx=[FXmotes])
INS(w_("11.18", "hawa"), "sc_raakh", 1.15, 1.25, (.65, .4), g=None, fx=[FXmotes])
INS(w_("11.18", "dhoop"), "aaj_4c", 1.0, 1.1, (.6, .45), g=None, fx=[FXmotes])

# ================================================================ 12 AAKHIR
tr("ink", a_("12.1", -.6))
WIDE(a_("12.1"), "khokha_subah", [WALKL("kabir_walk", 150, 600, 745, 470, a_("12.1"), 6.0)], 1.0, 1.05, g=None)
INS(w_("12.1", "hatheli"), "khokha_subah", acts=[K_("kabir_hatheli", 672, 760, 700, shadow=0)], cam=push(1.0, 1.08), g=None, dim=.6)
INS(a_("12.2", -.1), "naya_kamra", 1.0, 1.08, (.45, .55))
INS(w_("12.2", "magar"), "sc_aakhir", 1.0, 1.1, (.45, .45))
INS(w_("12.2", "missed"), "cu_missed", 1.0, 1.15, (.6, .5), g="night")
INS(a_("12.3", -.1), "sc_aakhir", 1.15, 1.0, (.45, .45), cam=pull(1.2, 1.0, (.45, .45)))
