# Bistar Terah: shot list (anim.py exec karta hai). Manzar px 1344x756. Har shot mein koi na koi zinda (palak/nazar/baat/harkat).
P_ = lambda *a, **k: (lambda f, M, t: pup(f, M, *a[:1], t, *a[1:], **k))
K_ = lambda n, *a, **k: (lambda f, M, t: cutout(f, M, n if not callable(n) else n(t), *a, **k))
def push(z0, z1, c=(.5, .45)): return lambda t, p: C.push_in(p, 0, 1, z0, z1, c)
def drift(z, c0, c1): return lambda t, p: C.drift(p, 0, 1, z, c0, c1)
def hh(cam, amt=1.):          # haath wala camera
    return lambda t, p: C.handheld(cam(t, p), t, amt)
def shk(cam, hits, amp=1.):
    return lambda t, p: C.shake(cam(t, p), t, hits, amp)
def tube(seed=0, bad=.5): return lambda t: .55 + .45 * LT.tube_flicker(t, seed, bad)
FXsnow = lambda f, t, M: snow(f, t, .75)
FXfog = lambda f, t, M: FX.fog_layer(f, t, .22, .72, 18)
FXmotes = lambda f, t, M: FX.motes(f, t, 36, 3, .35)
def FXbreath(x, y): return lambda f, t, M: FX.breath_vapor(f, t, *C.to_screen(M, x, y), 3.0, .35)
def FXtorch(x, y, ang): return lambda f, t, M: LT.torch(f, *C.to_screen(M, x, y), ang, 24, 1300, 1.)
def FXspeed(t0, dur=1.2): return lambda f, t, M: FX.speed_lines(f, t, .8 * (1 - ss(t0 + dur * .5, t0 + dur, t)), int(t0)) if t0 <= t < t0 + dur else f

def again(t, cam, after=None):
    """pichhla shot doosre zaviye se (lamba shot todne ke liye)"""
    q = dict(SH[-1] if after is None else after); q['t'] = t; q['cam'] = cam; SH.append(q)
# ====== 1. GATE (barf, raat)
G1 = a_("1.1")
shot(0, "gate", push(1.0, 1.07, (.45, .62)), [
    lambda f, M, t: cutout(f, M, cyc("nargis_walk", 4, .15, t), lerp(150, 520, np.clip(t / 8.5, 0, 1)), 690, 300)],
    [FXsnow, FXfog], "cold", .82)
shot(a_("1.2"), "gate", drift(1.35, (.36, .7), (.42, .7)), [
    P_("tej", 640, 700, 330, items=[], look=(-.9, 0), seed=2),
    lambda f, M, t: cutout(f, M, cyc("nargis_walk", 4, .15, t) if t < a_("1.2", 4.5) else "nargis", lerp(260, 470, np.clip((t - a_("1.2")) / 4.5, 0, 1)), 712, 335)],
    [FXsnow], "cold", .8)
shot(a_("1.2", 6.2), "gate", push(1.9, 2.05, (.47, .58)), [
    P_("tej", 640, 700, 330, items=[("look_at", a_("1.2", 6.2), None, {"x": -1})], look=(-1, 0), seed=2)], [FXsnow], "cold", .8)
# 1.3 Tejpal bolta: OTS (Nargis ki peeth aage)
shot(a_("1.3"), "gate", push(1.55, 1.62, (.5, .55)), [
    P_("tej", 700, 760, 470, items=[("gesture_talk", a_("1.3"), e_("1.3"), {"side": "r", "beats": [w_("1.3", "yaad"), w_("1.3", "mat")]})], look=(-.8, 0), seed=2),
    K_("nargis_peeth", 470, 980, 760)], [FXsnow, FXbreath(700, 445)], "cold", .8)
shot(w_("1.3", "ward"), "gate", push(2.6, 2.8, (.52, .44)), [P_("tej", 700, 760, 470, items=[], look=(-.6, .1), seed=2)], [FXsnow, FXbreath(700, 445)], "cold", .78)
# 1.4 Nargis (ulta OTS)
shot(a_("1.4"), "gate", push(1.6, 1.66, (.5, .55)), [
    P_("nargis", 610, 770, 470, items=[("head_tilt", a_("1.4"), e_("1.4"), {"ang": 4})], look=(.8, 0), seed=1),
    K_("tej_peeth", 900, 990, 760, flip=True)], [FXsnow], "cold", .82)
# 1.5 Tejpal ka chehra, dheere qareeb (dread)
shot(a_("1.5"), "gate", lambda t, p: C.zoom_face(p, 0, 1, (.52, .47), 3.0), [
    P_("tej", 700, 760, 470, items=[("freeze", a_("1.5", 1.4), None)], look=(-.5, .2), nerv=.1, seed=2)], [FXsnow], "cold", lambda t: .8 - .25 * ss(a_("1.5"), e_("1.5"), t))
BLK = [(e_("1.5", .3), e_("1.5", .9))]

# ====== 2. CORRIDOR (tube atak rahi)
shot(a_("2.1"), "corridor", drift(1.12, (.44, .55), (.56, .55)), [
    lambda f, M, t: cutout(f, M, cyc("nargis_walk", 4, .15, t), 670 + (t - a_("2.1")) * 30, 735, 480)],
    [FXfog, FXmotes], "sick", tube(1, .5))
shot(a_("2.1", 4.2), "corridor", push(1.0, 1.04, (.42, .5)), [
    lambda f, M, t: cutout(f, M, cyc("nargis_walk", 4, .15, t), lerp(380, 700, np.clip((t - a_("2.1", 4.2)) / 4.6, 0, 1)), 640, 300)],
    [FXfog, FXmotes], "sick", tube(1, .6))
# 2.2 jhaankna: deewar ke peeche se Noori, phir Nargis mudti, kuch nahi
shot(a_("2.2"), "corridor", push(1.25, 1.4, (.72, .45)), [
    lambda f, M, t: cutout(f, M, "noori_jhaank2", 905 - 55 * MO.peek.pose(t, a_("2.2", 1.0), None, 1., 2.)["root"][0], 548, 240,
                           alpha=.95, shadow=0, clip=None)],
    [FXfog], "sick", tube(2, .7))
shot(w_("2.2", "mud"), "corridor", push(1.5, 1.58, (.5, .42)), [
    P_("nargis", 672, 790, 560, items=[("look_back", w_("2.2", "mud"), None, {"side": "r"}), ("tremble", w_("2.2", "mud", 0, .5), e_("2.2"), {"amp": .5})], nerv=.9, seed=1)],
    [FXfog, FXmotes], "sick", tube(3, .4))
shot(w_("2.2", "koi"), "corridor", push(1.25, 1.27, (.72, .45)), [], [FXfog], "sick", tube(2, .5))
# 2.4 torch, thand, bhaap: chehra qareeb, haath wala camera
shot(a_("2.4"), "corridor", hh(push(1.45, 1.6, (.5, .4)), .8), [
    P_("nargis", 672, 800, 600, items=[], look=(0, -.1), nerv=.7, seed=1)],
    [FXbreath(690, 330), FXmotes], "cold", tube(4, .35))
shot(w_("2.4", "saath"), "corridor", push(1.3, 1.42, (.56, .5)), [lambda f, M, t: cutout(f, M, cyc("nargis_walk", 4, .15, t), 520 + (t - w_("2.4", "saath")) * 34, 600, 230)], [FXmotes, FXfog], "cold", tube(4, .5))
shot(w_("2.4", "saans"), "corridor", hh(push(1.7, 1.85, (.5, .38)), .8), [P_("nargis", 672, 800, 600, items=[], look=(-.2, 0), nerv=.8, seed=1)], [FXbreath(690, 330), FXmotes], "cold", tube(4, .35))
# 2.3 darwaza aadha khula, gungunana: corridor ke aakhir ki taraf dheema push
shot(a_("2.3"), "corridor", push(1.1, 1.75, (.43, .47)), [lambda f, M, t: cutout(f, M, cyc("nargis_walk", 4, .15, t), 470 + (t - a_("2.3")) * 18, 575, 170, alpha=1 - ss(a_("2.3", 4.5), a_("2.3", 5.5), t))], [FXfog, FXmotes], "sick", lambda t: tube(5, .6)(t) * (1 - .3 * ss(a_("2.3"), e_("2.3"), t)))

shot(w_("2.3", "andar"), "corridor", push(1.75, 2.2, (.43, .47)), [lambda f, M, t: cutout(f, M, "noori_sil", 585, 540, 150, alpha=.35 * ss(w_("2.3", "andar"), w_("2.3", "andar", 0, 2), t), shadow=0)], [FXfog, FXmotes], "sick", lambda t: tube(5, .7)(t) * .7)
# ====== 3. WARD 13 (Tara)
shot(a_("3.1"), "ward_raat", push(1.0, 1.05, (.5, .55)), [
    P_("tara", 560, 735, 470, items=[], look=(.7, 0), seed=3),
    lambda f, M, t: cutout(f, M, cyc("nargis_walk", 4, .15, t) if t < a_("3.1", 2.2) else "nargis", lerp(1150, 900, np.clip((t - a_("3.1")) / 2.2, 0, 1)), 740, 460, flip=True)],
    [FXfog, FXmotes], "night", .85)
# 3.2 Nargis OTS (Tara ki peeth)
shot(a_("3.2"), "ward_raat", push(1.45, 1.5, (.5, .5)), [
    P_("nargis", 760, 760, 480, items=[("gesture_talk", a_("3.2"), e_("3.2"), {"side": "l", "beats": [w_("3.2", "khaali")]})], look=(-.8, 0), seed=1),
    K_("tara_peeth", 470, 1000, 780)], [FXmotes], "night", .85)
# 3.3 / 3.4 Tara bolti (OTS -> SOLO -> insert)
shot(a_("3.3"), "ward_raat", push(1.45, 1.52, (.5, .5)), [
    P_("tara", 590, 770, 480, items=[], look=(.8, 0), nerv=.1, seed=3), K_("nargis_peeth", 880, 1000, 760)], [FXmotes], "night", .85)
shot(w_("3.3", "bistar"), "ward_bistar", push(1.0, 1.12, (.32, .62)), [], [FXmotes], "night", .7)
shot(a_("3.4"), "ward_raat", lambda t, p: C.zoom_face(p, 0, 1, (.44, .5), 2.4), [P_("tara", 590, 770, 480, items=[("head_tilt", a_("3.4", 2), None, {"ang": -3})], look=(.6, .05), nerv=.1, seed=3)], [], "night", .85)
shot(w_("3.4", "baj"), "i_ghari", push(1.0, 1.15), [], [], "night", .9)
shot(w_("3.4", "teen"), "ward_raat", lambda t, p: C.zoom_face(p, 0, 1, (.44, .5), 2.8), [P_("tara", 590, 770, 480, items=[], look=(.3, .1), nerv=0, seed=3)], [], "night", .82)
# 3.5 Nargis ghabrahat wali muskurahat
shot(a_("3.5"), "ward_raat", push(1.55, 1.6, (.52, .48)), [
    P_("nargis", 760, 760, 480, items=[("head_tilt", a_("3.5"), None, {"ang": 3})], look=(-.7, 0), nerv=.6, seed=1), K_("tara_peeth", 470, 1000, 780)], [FXmotes], "night", .85)
# 3.6 Tara ki nazar tiki: Nargis ke peeche khaali bistar (pan reveal)
shot(a_("3.6"), "ward_raat", lambda t, p: C.zoom_face(p, 0, 1, (.44, .5), 2.6), [P_("tara", 590, 770, 480, items=[("freeze", a_("3.6"), None)], look=(.95, -.05), nerv=0, seed=3)], [], "night", .8)
shot(w_("3.6", "khaali"), "ward_bistar", lambda t, p: C.pan_reveal(p, 0, 1, 1.25, (.7, .55), (.35, .58)), [], [FXmotes], "night", .62)

# ====== 4. 2:13 (andhera, Noori)
shot(a_("4.1"), "i_ghari", push(1.1, 1.5, (.52, .5)), [], [], "night", .9)
again(w_("4.1", "dikhaye"), push(1.7, 1.85, (.52, .5)))
shot(w_("4.1", "tube"), "ward_raat", push(1.0, 1.04), [P_("nargis", 820, 735, 430, items=[], look=(-.3, -.3), seed=1)], [FXfog], "night", lambda t: .85 if t < w_("4.1", "bujh") else .3)
TR = [(w_("4.1", "bujh", 0, -.2), "lights_out", (W * .17, H * .2))]
shot(a_("4.2"), "ward_bistar", push(1.15, 1.3, (.34, .64)), [], [FXmotes], "night", .42, pre=lambda b, t: sheet_breath(b, t, a_("4.2", 2.5)))
shot(w_("4.2", "jaise"), "ward_bistar", push(1.55, 1.7, (.36, .66)), [], [FXmotes], "night", .4, pre=lambda b, t: sheet_breath(b, t, a_("4.2", 2.5)))
shot(a_("4.3"), "ward_bistar", push(1.05, 1.1, (.5, .5)), [
    lambda f, M, t: cutout(f, M, "noori_sil", 1040, 690, 640, alpha=.85 * ss(a_("4.3"), a_("4.3", 1.4), t), shadow=0, light=(1, 1, 1))], [], "night", .4)
shot(a_("4.4"), "ward_raat", hh(push(1.7, 1.8, (.5, .4)), .6), [
    P_("nargis", 672, 790, 600, items=[("tremble", a_("4.4"), e_("4.4", 1), {"amp": .6})], look=None, nerv=1., seed=1)],
    [lambda f, t, M: LT.under_light(f, *C.to_screen(M, 672, 420), 330, .8)], "night", .4)
# 4.5 torch, khaali bistar, geele nishan paas aate
shot(a_("4.5"), "ward_bistar", hh(lambda t, p: C.drift(p, 0, 1, 1.15, (.38, .6), (.5, .66)), .5), [
    lambda f, M, t: footprints(f, M, t, w_("4.5", "farsh"), [(430 + 60 * (k % 2), 640 + 14 * k, 18 + 2.2 * k) for k in range(8)], .5)],
    [lambda f, t, M: LT.pool(f, *C.to_screen(M, 470 + 25 * np.sin(t * .9), 690), 260, (70, 150, 255), .7, .72)], "night", .7)
again(w_("4.5", "farsh"), hh(lambda t, p: C.drift(p, 0, 1, 1.5, (.36, .8), (.4, .86)), .5))
shot(w_("4.5", "jo"), "ward_raat", push(1.3, 1.45, (.55, .8)), [
    lambda f, M, t: footprints(f, M, t, w_("4.5", "jo") - 2, [(560 + 50 * (k % 2), 620 + 18 * k, 20 + 3 * k) for k in range(7)], .3)],
    [lambda f, t, M: LT.pool(f, *C.to_screen(M, 610 + 20 * np.sin(t), 700), 300, (70, 150, 255), .7, .72)], "night", .62)
# 4.6 kaan ke paas: Nargis ke kandhe ke peeche se chehra ubhrta (peeche se entry)
shot(a_("4.6"), "ward_raat", push(1.75, 1.95, (.5, .38)), [
    lambda f, M, t: cutout(f, M, "noori_f_still", 900 - 70 * ss(a_("4.6"), e_("4.6"), t), 560, 300, flip=True, alpha=.92 * ss(a_("4.6", .5), e_("4.6"), t), shadow=0),
    P_("nargis", 672, 790, 600, items=[("freeze", a_("4.6"), None)], look=(.15, 0), nerv=0, seed=1)],
    [lambda f, t, M: LT.under_light(f, *C.to_screen(M, 672, 420), 330, .6)], "night", .42)
shot(a_("4.7"), "ward_raat", lambda t, p: C.zoom_face(p, 0, 1, (.5, .39), 3.6), [
    lambda f, M, t: cutout(f, M, "noori_f_still", 830, 560, 300, flip=True, alpha=.92, shadow=0),
    P_("nargis", 672, 790, 600, items=[], look=(.9, 0), nerv=0, seed=1)], [], "night", .42)
# 4.8 jism khud mudta (look_back dheere), phir khamoshi, phir JHATKA
shot(a_("4.8"), "ward_raat", push(1.6, 1.75, (.5, .42)), [
    P_("nargis", 672, 790, 600, items=[("look_back", w_("4.8", "jism"), None, {"side": "r"}), ("tremble", w_("4.8", "jism"), None, {"amp": .4})], nerv=1, seed=1)],
    [], "night", lambda t: .42 - .22 * ss(e_("4.8"), CUE["s0"], t))
shot(CUE["s0"], "ward_raat", shk(lambda t, p: C.push_in(p, 0, 1, 1.0, 1.12, (.5, .45)), [CUE["s0"]], 1.4), [
    lambda f, M, t: cutout(f, M, "noori_munh", 672, 790, 640 * (1 + 1.2 * out_cubic((t - CUE["s0"]) / .25)), shadow=0, light=(.9, .9, 1))],
    [FXspeed(CUE["s0"], 1.3)], "night", .7)

def door_p(t):
    return min(.98, ss(w_("5.4", "band"), w_("5.4", "band") + 3, t)) * (1 - .25 * ss(w_("5.4", "haath", 0, -.2), w_("5.4", "haath", 0, .2), t) * (1 - ss(a_("5.5", .8), a_("5.5", 1.4), t))) if t < a_("5.5", 1.4) else .98
def lift_hand(f, M, t):
    """sirf daraar mein haath: jism daayen darwaze ke peeche (clip)"""
    if not (w_("5.4", "haath", 0, -.4) < t < a_("5.5", 1.2)): return f
    p = door_p(t); g0, g1 = W * .5 * p, W - W * .5 * p
    clip = np.zeros((H, W), np.float32); clip[:560, int(g0):int(g1)] = 1.; clip = cv2.GaussianBlur(clip, (0, 0), 6)
    k = ss(w_("5.4", "haath", 0, -.4), w_("5.4", "haath", 0, .1), t) * (1 - ss(a_("5.5", .8), a_("5.5", 1.1), t))
    Xs = g1 + 560 - 500 * k
    xb = (Xs - M[0, 2]) / M[0, 0]
    return cutout(f, M, "noori_ungli", xb, 600, 420, flip=True, shadow=0, light=(.8, .85, .8), clip=clip)
# ====== 5. BHAAGNA
shot(a_("5.1"), "corridor", lambda t, p: C.dutch(p, 0, .3, 1.15, 6, (.5, .45)), [
    lambda f, M, t: cutout(f, M, "noori_lamba", 640, 680, 430, rot=MO.ghost_twitch.pose(t, a_("5.1"), None, 4, .25).get("torso", 0) * .6, shadow=.4, tint=(1, 1, 1.05))],
    [FXfog], "sick", tube(6, .8))
shot(w_("5.1", "munh"), "corridor", hh(push(1.0, 1.08, (.5, .4)), .6), [
    lambda f, M, t: cutout(f, M, "noori_f_phati", 672, 900, 760, shadow=0, rot=4 * MO.ghost_head_wrong.pose(t, w_("5.1", "munh"), None, 1, 3)["head"] / 10)], [], "sick", .55)
shot(a_("5.2"), "corridor", shk(push(1.7, 1.8, (.5, .4)), [a_("5.2")], .8), [
    P_("nargis", 672, 790, 600, items=[("scream", a_("5.2"), e_("5.2", .2)), ("recoil", a_("5.2"), None, {"dist": 18})], nerv=1, seed=1)], [], "sick", .6)
for k in range(4):                     # daur: kirdar beech mein, manzar peeche khiske (parallax), bhoot peeche se
    t0 = a_("5.3") + k * 1.85
    if k % 2 == 0:
        shot(t0, "corridor", hh(lambda t, p, k=k: C.drift(p, 0, 1, 1.35, (.62, .6), (.38, .6)), 1.4), [
            lambda f, M, t: cutout(f, M, cyc("nargis_run", 4, .1, t), lerp(780, 560, np.clip((t - a_("5.3")) / 1.85 % 1, 0, 1)), 735, 470, flip=True)],
            [FXfog], "sick", tube(7, .6))
    else:
        shot(t0, "corridor", hh(push(1.1, 1.18, (.5, .55)), 1.2), [
            lambda f, M, t, k=k: cutout(f, M, "noori_reng", lerp(250, 620, np.clip((t - a_("5.3") - k * 1.85) / 1.85, 0, 1)), 730, 260, rot=MO.ghost_twitch.pose(t, a_("5.3"), None, k, .2).get("torso", 0))],
            [FXfog], "sick", tube(8, .9))
shot(a_("5.4"), "lift", push(1.0, 1.12, (.5, .55)), [
    lambda f, M, t: cutout(f, M, cyc("nargis_run", 4, .1, t), 720, lerp(760, 640, np.clip((t - a_("5.4")) / 2.4, 0, 1)), lerp(470, 260, np.clip((t - a_("5.4")) / 2.4, 0, 1)), alpha=1 - ss(a_("5.4", 2.2), a_("5.4", 2.5), t))],
    [FXmotes], "sick", .8)
shot(w_("5.4", "darwaza", 1), "lift_andar", push(1.0, 1.06, (.5, .5)), [
    P_("nargis", 672, 745, 640, items=[("cry", w_("5.4", "darwaza", 1), None), ("tremble", w_("5.4", "darwaza", 1), None, {"amp": .5})], look=(0, 0), nerv=1, seed=1),
    lambda f, M, t: doors(f, min(.98, ss(w_("5.4", "band"), w_("5.4", "band") + 3, t)) * (1 - .25 * ss(w_("5.4", "haath", 0, -.2), w_("5.4", "haath", 0, .2), t) * (1 - ss(a_("5.5", .8), a_("5.5", 1.4), t))) if t < a_("5.5", 1.4) else .98),
    lambda f, M, t: lift_hand(f, M, t)],
    [], "sick", lambda t: .8 * (.7 + .3 * LT.tube_flicker(t, 9, .3)))
again(w_("5.4", "aakhri"), push(1.15, 1.22, (.5, .45)))
shot(a_("5.5", 1.4), "lift_andar", shk(push(1.2, 1.28, (.5, .42)), [a_("5.5", 1.6), a_("5.5", 3)], .3), [
    P_("nargis", 672, 745, 640, items=[("tremble", a_("5.5"), None, {"amp": .4})], look=(0, -.4), nerv=.9, seed=1)], [], "sick", lambda t: .75 * (.7 + .3 * LT.tube_flicker(t, 10, .5)))
# 5.6 sheesha: batti jhapakti, Nargis ke peeche koi
shot(a_("5.6"), "lift_andar", push(1.45, 1.6, (.5, .4)), [
    lambda f, M, t: cutout(f, M, "noori_khara", 860, 730, 620, alpha=(.42 + .3 * (LT.tube_flicker(t, 11, 1.) < .8)) * ss(w_("5.6", "koi"), w_("5.6", "koi", 0, .4), t), shadow=0, light=(.7, .8, .75)),
    P_("nargis", 672, 760, 640, items=[("freeze", a_("5.6"), None)], look=(.6, 0), nerv=.2, seed=1,
       extra=lambda t: {"eyes": 1 - ss(w_("5.6", "aankhen"), w_("5.6", "aankhen", 0, .3), t)})],
    [], "sick", lambda t: .78 * LT.tube_flicker(t, 11, 1.))

shot(w_("5.6", "deewar"), "lift_andar", push(2.0, 2.15, (.5, .32)), [
    lambda f, M, t: cutout(f, M, "noori_khara", 860, 730, 620, alpha=(.42 + .3 * (LT.tube_flicker(t, 11, 1.) < .8)) * ss(w_("5.6", "koi"), w_("5.6", "koi", 0, .4), t), shadow=0, light=(.7, .8, .75)),
    P_("nargis", 672, 760, 640, items=[("freeze", a_("5.6"), None)], look=(.6, 0), nerv=.2, seed=1, extra=lambda t: {"eyes": 1 - ss(w_("5.6", "aankhen"), w_("5.6", "aankhen", 0, .3), t)})],
    [], "sick", lambda t: .78 * LT.tube_flicker(t, 11, 1.))
again(w_("5.6", "aankhen", 0, -.4), lambda t, p: C.zoom_face(p, 0, 1, (.5, .38), 3.0))
# ====== 6. RECORD ROOM / BASEMENT
TR += [(a_("6.1", -.7), "ink")]
shot(a_("6.1"), "sc_record", push(1.0, 1.1, (.4, .5)), [], [FXmotes], "night", .9)
shot(w_("6.1", "register"), "i_register", push(1.05, 1.15, (.5, .5)), [lambda f, M, t: register_text(f, M, t, w_("6.1", "likha"), w_("6.2", "tara"))], [], "night", .95)
again(w_("6.1", "noori"), push(1.25, 1.35, (.5, .45)))
shot(a_("6.2"), "sc_record", push(1.35, 1.5, (.55, .45)), [], [FXmotes], "night", .85)
shot(w_("6.2", "tara", 0, -.6), "i_register", push(1.3, 1.45, (.58, .6)), [lambda f, M, t: register_text(f, M, t, w_("6.1", "likha"), w_("6.2", "tara"))], [], "night", .95)
shot(a_("6.3"), "basement", push(1.45, 1.52, (.5, .45)), [
    P_("nargis", 672, 760, 620, items=[("look_back", a_("6.3", .3), None, {"side": "r"}), ("tremble", a_("6.3", .3), None, {"amp": .4})], look=(.9, 0), nerv=1, seed=1)], [FXfog], "sick", .7)
shot(a_("6.4"), "basement", push(1.0, 1.08, (.45, .6)), [
    P_("tara", 600, 735, 430, items=[("ghost_float", a_("6.4"), None, {"amp": 6})], look=(.6, 0), nerv=0, seed=3, alpha=.95, lift=120),
    lambda f, M, t: cutout(f, M, "nargis", 1000, 745, 440, flip=True)], [FXfog], "sick", .7)
shot(w_("6.4", "pair"), "basement", push(1.45, 1.52, (.45, .8)), [
    P_("tara", 600, 735, 430, items=[("ghost_float", a_("6.4"), None, {"amp": 6})], look=(.6, 0), seed=3, lift=120)], [FXfog], "sick", .6)
shot(a_("6.5"), "basement", lambda t, p: C.zoom_face(p, 0, 1, (.45, .33), 2.6), [
    P_("tara", 600, 735, 430, items=[("ghost_float", a_("6.4"), None, {"amp": 6})], look=(.4, 0), nerv=0, seed=3, lift=120)],
    [lambda f, t, M: LT.under_light(f, *C.to_screen(M, 600, 330), 260, .5)], "blood", .6)
shot(a_("6.6"), "basement", shk(push(1.6, 1.7, (.5, .42)), [a_("6.6")], .5), [
    P_("nargis", 672, 760, 620, items=[("hands_up", a_("6.6"), None), ("recoil", a_("6.6"), None, {"dist": 25})], look=(.8, 0), nerv=1, seed=1)], [FXfog], "sick", .65)
shot(a_("6.8"), "basement", push(1.8, 1.95, (.5, .38)), [
    P_("nargis", 672, 760, 620, items=[("cry", a_("6.8"), None)], nerv=.5, seed=1)], [], "sick", .6)
# 6.7 chhat se pattiyan, Noori ulti utarti
shot(a_("6.7"), "k_chhat", push(1.0, 1.15, (.5, .4)), [], [FXmotes], "night", .75)
shot(w_("6.7", "noori"), "basement", lambda t, p: C.push_in(p, 0, 1, 1.25, 1.6, (.5, .35)), [
    lambda f, M, t: cutout(f, M, "noori_ulta", 905 + 6 * np.sin(t * 1.3), lerp(-120, 560, in_out((t - w_("6.7", "noori")) / 5.5)), 760, rot=2 * np.sin(t * 1.1), shadow=0),
    P_("nargis", 560, 760, 600, items=[("freeze", w_("6.7", "noori"), None), ("tremble", w_("6.7", "noori", 0, 2), None, {"amp": .5})], look=(.7, -.8), nerv=0, seed=1)],
    [FXspeed(CUE["s3"], 1.2)], "sick", lambda t: .6 * (.8 + .2 * LT.candle(t)))
BLK += [(e_("6.7", .5), a_("7.1", -.1))]

# ====== 7. SUBAH: GATE
TR += [(a_("7.1", -.6), "ink")]
shot(a_("7.1"), "gate", push(1.0, 1.05, (.5, .55)), [P_("tej", 330, 720, 330, items=[("reach", a_("7.1", .5), a_("7.1", 3), {"side": "r", "amt": .6})], look=(1, -.3), seed=2)], [FXsnow], "cold", 1.)
shot(w_("7.1", "khidki"), "gate", push(3.6, 3.9, (.52, .42)), [
    lambda f, M, t: cutout(f, M, "nargis_khara", 635, 352, 52, shadow=0, alpha=.8, light=(.5, .55, .6)),
    lambda f, M, t: cutout(f, M, "tara_khara", 728, 352, 50, shadow=0, alpha=.8, light=(.5, .55, .6)),
    lambda f, M, t: cutout(f, M, "noori_ulta2", 681, 348, 58, light=(.6, .6, .6), rot=12 * np.sin(t * 1.6), shadow=0, alpha=ss(w_("7.1", "aurat", 0, -.5), w_("7.1", "aurat"), t))],
    [FXsnow], "cold", .95)
shot(a_("7.2"), "gate", lambda t, p: C.zoom_face(p, 0, 1, (.52, .47), 2.4), [
    P_("tej", 700, 760, 470, items=[("cry", a_("7.2", .4), None)], look=(.3, .5), nerv=.2, seed=2)], [FXsnow], "cold", .9)
shot(a_("7.3"), "gate", lambda t, p: C.pull_back(p, 0, 1, 1.35, 1.0, (.5, .55)), [lambda f, M, t: cutout(f, M, cyc("nargis_walk", 4, .15, t), 120 + (t - a_("7.3")) * 45, 700, 260, light=(.3, .3, .38), alpha=.9)], [FXsnow, FXfog], "cold", lambda t: .9 - .5 * ss(e_("7.3"), D["dur"], t))
