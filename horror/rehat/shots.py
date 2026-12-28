# REHAT: har line ke shots. Baat = kandhe ke peeche se (OTS), bhoot side se, chehra jazbe se.
exec(open('shots_common.py', encoding='utf-8').read())
SPLIT = []
SCARE = [(CUE[f"s{j}"], 1.) for j in range(7)]
BLK = [(e_("0.4", .2), CUE["title"])]
NT, DY, LAMP, SEP = (.55, .58, .72), (1., .97, .92), (1., .84, .64), (1., .9, .7)
NL, DL, LL = (.72, .74, .9), (1., 1., 1.), (1., .86, .7)
LGT = dict(kotha_raat=(LAMP, LL), kotha_din=(DY, DL), aangan_shaam=((.95, .82, .72), (1, .9, .8)), aangan_raat=(NT, NL), aangan_raat2=(NT, NL),
           khet_raasta=(DY, DL), rehat_din=(DY, DL), rehat_raat=(NT, NL), rehat_raat2=(NT, NL), rehat_aakhir=(NT, NL), rehat_band=(NT, NL),
           kuan_andar=(NT, NL), khirki_pov=(NT, NL), khirki_pov2=(NT, NL), daraar=(LAMP, LL), kotha_girta=(NT, NL), malba_subah=(DY, DL),
           sandook=(DY, DL), ret_lakeer=(DY, DL), fb_kuan=(SEP, SEP), fb_bhara=(SEP, SEP))
FLOOR = dict(kotha_raat=1420, kotha_din=1420, aangan_shaam=1400, aangan_raat=1400, aangan_raat2=1380, khet_raasta=1420, rehat_din=1420, rehat_raat=1400,
             rehat_raat2=1420, rehat_band=1420, malba_subah=1440, sandook=1420, ret_lakeer=1420)
PEETH = dict(laajo="laajo_peeth", janki="janki_peeth", lakh="lakh_peeth")
NIGHT = {"kotha_raat", "aangan_raat", "aangan_raat2", "rehat_raat", "rehat_raat2", "rehat_aakhir", "rehat_band", "kuan_andar", "khirki_pov", "khirki_pov2", "kotha_girta", "daraar"}



def flick(per=4., d=.18):
    def q(f, t, p, i):
        u = t % per
        return f * (.4 if u < d and (u * 40) % 2 < 1 else 1.)
    return q


def lamp_post(bg):
    if bg in ("kotha_raat", "daraar"):
        return ch_(lambda f, t, p, i: f * (1 + .05 * np.sin(t * 9) + .03 * np.sin(t * 23)), torch(.5, .5, .55, .35))
    if bg in NIGHT:
        return ch_(flick(5.3), torch(.5, .5, .6, .3))
    return None


def fxs(bg):
    if bg in NIGHT: return dict(fog=.28, fcol=(70, 75, 95))
    if bg in ("khet_raasta", "rehat_din", "malba_subah"): return dict(fog=.1)
    return {}


def g_(bg): return LGT.get(bg, (DY, DL))[0]
def l_(bg): return LGT.get(bg, (DY, DL))[1]


# ---------------- shot ki qismein
def WIDE(t, bg, chs=(), z=(1.0, 1.1), x=(1344, 1344), y=(756, 756), post=None, **o):
    """chs: (k, x, h, dict) paon farsh (FLOOR) par"""
    fl = FLOOR.get(bg, 1400)
    cs = [C(k, q.pop("x", cx), fl if "y" not in q else q.pop("y"), h * 1.2, light=q.pop("light", l_(bg)), **q) for k, cx, h, q in [(a, b, c, dict(d)) for a, b, c, d in chs]]
    S_(t, bg, P_(z[0], x[0], y[0]), P_(z[1], x[1], y[1]), cs, g=o.pop("g", g_(bg)), post=post or lamp_post(bg), **{**fxs(bg), **o})


def OTS(t, bg, spk, lis, side=1, emo=None, z=1.0, **o):
    """bolne wala waist-up (lip-sync, palak), nazar saamne wale ki taraf; saamne wale ki peeth kinare par. side=1: bolne wala daayen"""
    emo = dict(emo or {})
    xs, xl = (1640, 300) if side > 0 else (1050, 2390)
    lk = (-1.1, .05) if side > 0 else (1.1, .05)
    cs = []
    if lis in PEETH:
        cs.append(C(PEETH[lis], xl, 3750, 3550, light=tuple(v * .55 for v in l_(bg)), fl=side < 0))
    cs.append(C(spk, xs, 1720, 1480, light=l_(bg), look=(lk, lk), turn=-.8 * side, nerv=emo.pop("nerv", .2), **emo))
    gg = o.pop("g", tuple(v * .9 for v in g_(bg)))
    S_(t, bg, P_(z, 1344, 756), P_(z * 1.09, 1344, 740), cs[::-1] if lis in PEETH else cs, g=gg, blur=3, post=lamp_post(bg), **o)
    SPLIT.append((t, bg, spk, side, dict(emo or {}), gg))


def SOLO(t, bg, spk, side=1, emo=None, **o):
    o.pop("_nosplit", None)
    """akela bolta/sunta, chehra 3/4, camera ko nahi"""
    emo = dict(emo or {})
    xs = 1500 if side > 0 else 1180
    lk = (-1.0, .05) if side > 0 else (1.0, .05)
    S_(t, bg, P_(1.0, 1344, 756), P_(1.05, 1344, 740), [C(spk, xs, 1760, 1560, light=l_(bg), look=(lk, lk), turn=-.8 * side, nerv=emo.pop("nerv", .3), **emo)],
       g=o.pop("g", tuple(v * .85 for v in g_(bg))), blur=4, post=lamp_post(bg), **o)


def FACE(t, k, bg, x=1344, h=1300, fl=False, **o):
    """jazbe wala chehra (chehre ki sheet), peeche dhundla manzar"""
    S_(t, bg, P_(1.0, 1344, 756), P_(1.06, 1344, 740), [C(k, x, 1560, h, light=l_(bg), fl=fl)], g=o.pop("g", tuple(v * .75 for v in g_(bg))), blur=5,
       post=lamp_post(bg), **o)


def INS(t, bg, z=(1.0, 1.18), x=(1344, 1344), y=(756, 756), g=None, post=None, **o):
    BG(t, bg, P_(z[0], x[0], y[0]), P_(z[1], x[1], y[1]), g=g or (1, 1, 1), post=post, **o)


def CUT(t, k, bg, x=1344, y=1500, h=1250, fl=False, **o):
    """pink cutout (bacha, haath, bhoot) manzar ke upar"""
    S_(t, bg, P_(1.0, 1344, 756), P_(1.08, 1344, 740), [C(k, x, y, h, light=l_(bg), fl=fl)], g=o.pop("g", tuple(v * .7 for v in g_(bg))), blur=4, post=lamp_post(bg),
       **{**fxs(bg), **o})


# ================================================================ 0 JHALAK (kotha, raat)
INS(a_("0.1", -.4), "khirki_pov", z=(1.0, 1.15), g=NT, post=lamp_post("khirki_pov"))
INS(w_("0.1", "aur", 0), "rehat_raat2", z=(1.05, 1.2), g=NT, post=lamp_post("rehat_raat2"))
INS(a_("0.2", -.1), "sc_sote", z=(1.0, 1.12), g=(.75, .72, .78))
SOLO(a_("0.3", -.1), "kotha_raat", "laajo", 1, dict(fear=.9, nerv=.8))
INS(a_("0.4", -.05), "k_khirki", z=(1.0, 1.15), g=(.85, .85, .95))
S_(CUE["title"], None, ch=(), post=txt(["REHAT"], (60, 60, 210), 170), split=False, hard=True)
# ================================================================ 1 khet, rehat din
tr("lights_out", a_("1.1"))
WIDE(a_("1.1", -.3), "khet_raasta", [("laajo_chalna", 900, 640, dict(cyc=("laajo_walk", 4, .16), x=(700, 1250)))], z=(1.05, 1.12))
INS(a_("1.2", -.1), "i_angootha", z=(1.0, 1.15), g=SEP)
SOLO(w_("1.2", "laajo", 0), "khet_raasta", "laajo", 1, dict(sad=.7))
INS(a_("1.3", -.1), "rehat_din", z=(1.0, 1.12), post=dust)
WIDE(w_("1.3", "din"), "rehat_din", [("bail_chalna", 1500, 560, dict(x=(1700, 1300)))], z=(1.05, 1.12))
INS(a_("1.4", -.2), "sc_ghara", z=(1.0, 1.08))
OTS(w_("1.4", "paani"), "rehat_din", "laajo", "janki", 1, dict())
OTS(a_("1.5", -.1), "rehat_din", "janki", "laajo", -1, dict(fear=.6, sad=.3))
INS(w_("1.5", "tab"), "kuan_andar", z=(1.0, 1.25), g=NT)
INS(a_("1.6", -.1), "kuan_andar", z=(1.0, 1.2), g=(.7, .7, .8))
INS(w_("1.6", "aur", 0), "k_aks", z=(1.0, 1.15))
SOLO(a_("1.7", -.05), "rehat_din", "laajo", 1, dict(fear=1., nerv=.9))
CUT(w_("1.7", "magar"), "laajo_dari", "rehat_din", h=1350, shake=(w_("1.7", "magar"),), amp=10)
# ================================================================ 2 aangan shaam
tr("ink", a_("2.1"))
INS(a_("2.1", -.3), "sc_hookah", z=(1.0, 1.1))
OTS(w_("2.1", "shehar"), "aangan_shaam", "lakh", "laajo", 1, dict(ang=.6, smile=.3))
OTS(a_("2.2", -.1), "aangan_shaam", "janki", "laajo", 1, dict(fear=.4))
INS(w_("2.2", "saat"), "aangan_shaam", z=(1.0, 1.1))
OTS(a_("2.3", -.1), "aangan_shaam", "laajo", "lakh", -1, dict(fear=.2))
OTS(a_("2.4", -.1), "aangan_shaam", "lakh", "laajo", 1, dict(smile=.5))
# ================================================================ 3 kotha raat, nishan
tr("lights_out", a_("3.1"))
INS(a_("3.1", -.3), "i_thamba", z=(1.0, 1.15), g=LAMP)
OTS(w_("3.1", "jaise"), "kotha_raat", "laajo", "janki", 1, dict(fear=.3))
OTS(a_("3.2", -.1), "kotha_raat", "janki", "laajo", -1, dict(nerv=.6))
INS(w_("3.2", "ghar"), "i_thamba", z=(1.1, 1.25), g=LAMP)
INS(a_("3.3", -.1), "sc_sote", z=(1.0, 1.12), g=(.7, .7, .78))
SOLO(w_("3.3", "laajo"), "kotha_raat", "laajo", 1, dict(fear=.7, nerv=.7))
FACE(a_("3.4", -.1), "laajo_f_darr", "kotha_raat")
INS(w_("3.4", "rehat"), "sc_sote", z=(1.15, 1.25), x=(1344, 900), g=(.65, .65, .75))
INS(a_("3.5", -.1), "kotha_din", z=(1.0, 1.1))
INS(w_("3.5", "saat"), "i_nishan", z=(1.0, 1.2))
OTS(a_("3.6", -.1), "kotha_din", "janki", "laajo", -1, dict(nerv=.9))
# ================================================================ 4 Jodha ki maut
tr("ink", a_("4.1"))
INS(a_("4.1", -.3), "sc_jodha", z=(1.0, 1.12))
INS(a_("4.2", -.1), "i_matka", z=(1.0, 1.2), shake=(CUE["s2"],), amp=16)
INS(w_("4.2", "doosre"), "i_matka", z=(1.2, 1.35), post=redf(CUE["k4.2"], .6))
INS(a_("4.3", -.1), "k_jodha", z=(1.0, 1.15), post=redf(CUE["k4.3"], .6))
INS(a_("4.4", -.1), "k_pahiya", z=(1.0, 1.12))
CUT(w_("4.5", "us", 0), "jamna_cu3", "rehat_din", x=(1200, 1400), h=1300, g=(.85, .85, .9))
INS(w_("4.5", "chehre"), "rehat_din", z=(1.2, 1.3), g=(.8, .8, .85))
CUT(w_("4.5", "jild"), "jamna_cheekh", "rehat_din", h=1300, g=(.85, .85, .9))
WIDE(a_("4.6", -.1), "rehat_din", [("lakh_daurna", 700, 760, dict(cyc=("lakh_walk", 4, .14), x=(400, 900)))], z=(1.05, 1.1))
SOLO(w_("4.6", "ullu", 1), "rehat_din", "lakh", 1, dict(fear=.6, ang=.5, nerv=.9))
WIDE(a_("4.7", -.1), "rehat_din", [("ullu_d", 1400, 420, dict(y=900))], z=(1.15, 1.25), y=(700, 700))
INS(w_("4.7", "jodha"), "kuan_andar", z=(1.0, 1.25), g=(.8, .8, .9))
OTS(a_("4.8", -.1), "rehat_din", "laajo", "janki", 1, dict(fear=.7))
OTS(a_("4.9", -.1), "rehat_din", "janki", "laajo", -1, dict(ang=.6, fear=.5))
INS(a_("4.10", -.2), "sc_kalai", z=(1.0, 1.1))
OTS(w_("4.10", "jodha"), "aangan_shaam", "lakh", "janki", 1, dict(ang=.8))
SOLO(a_("4.11", -.1), "aangan_shaam", "lakh", 1, dict(fear=.5, nerv=.9))
INS(w_("4.11", "aur", 0), "kotha_din", z=(1.1, 1.2))
# ================================================================ 5 doosri raat, khirki
tr("lights_out", a_("5.1"))
INS(a_("5.1", -.3), "kotha_raat", z=(1.0, 1.1))
SOLO(w_("5.1", "charr"), "kotha_raat", "laajo", 1, dict(fear=.7, nerv=.6))
INS(a_("5.2", -.1), "i_thamba", z=(1.0, 1.2), g=LAMP, rumble=3)
OTS(a_("5.3", -.1), "kotha_raat", "laajo", "janki", 1, dict(fear=.9, nerv=.9))
OTS(a_("5.4", -.1), "kotha_raat", "janki", "laajo", -1, dict(fear=1., nerv=1.))
FACE(a_("5.5", -.1), "laajo_f_darr", "kotha_raat")
INS(a_("5.6", -.1), "khirki_pov2", z=(1.0, 1.15), g=NT, post=flick(1.2, .1))
CUT(a_("5.7", -.1), "jamna_side", "khirki_pov2", x=(900, 1500), y=1450, h=1150, g=(.55, .55, .7))
OTS(a_("5.8", -.1), "kotha_raat", "laajo", "janki", 1, dict(fear=1., nerv=1.))
FACE(w_("5.8", "aap", 1), "janki_f_rona", "kotha_raat")
# ================================================================ 6 lakeer, tasveer
tr("ink", a_("6.1"))
INS(a_("6.1", -.3), "ret_lakeer", z=(1.0, 1.15))
OTS(a_("6.2", -.1), "ret_lakeer", "laajo", "janki", 1, dict(fear=.4))
OTS(a_("6.3", -.1), "ret_lakeer", "janki", "laajo", -1, dict(fear=.7, ang=.3))
WIDE(a_("6.4", -.2), "sandook", [("laajo_chalna", 700, 700, dict(cyc=("laajo_walk", 4, .16), x=(500, 1000)))], z=(1.05, 1.1))
INS(w_("6.4", "ek", 1), "i_tasveer", z=(1.0, 1.2))
INS(a_("6.5", -.1), "i_chooriyan", z=(1.0, 1.2))
INS(a_("6.6", -.1), "sc_sandook", z=(1.0, 1.1))
OTS(w_("6.6", "jamna"), "sandook", "janki", "laajo", -1, dict(sad=.9))
OTS(a_("6.7", -.1), "sandook", "laajo", "janki", 1, dict(fear=.4))
OTS(a_("6.8", -.1), "sandook", "janki", "laajo", -1, dict(sad=.8))
# ================================================================ 7 dhaaga, teesri raat
tr("lights_out", a_("7.1"))
INS(a_("7.1", -.3), "sc_dhaaga", z=(1.0, 1.12))
INS(w_("7.1", "aur", 0), "i_dhaaga", z=(1.0, 1.2))
OTS(a_("7.2", -.1), "aangan_shaam", "lakh", "laajo", 1, dict(ang=.9))
INS(a_("7.3", -.1), "kotha_raat", z=(1.0, 1.1))
FACE(w_("7.3", "takiya"), "laajo_f_fikr", "kotha_raat")
SOLO(a_("7.4", -.1), "kotha_raat", "laajo", 1, dict(fear=.5))
INS(a_("7.5", -.05), "daraar", z=(1.0, 1.2), shake=(CUE["s3"],), amp=16)
INS(w_("7.5", "aur", 0), "i_paani", z=(1.0, 1.25))
INS(a_("7.6", -.1), "sc_khaali", z=(1.0, 1.12))
# ================================================================ 8 Janki kuan mein
tr("ink", a_("8.1"))
WIDE(a_("8.1", -.3), "rehat_raat", [("laajo_daurna", 500, 700, dict(cyc=("laajo_run", 4, .1), x=(300, 1200)))], z=(1.05, 1.1))
INS(w_("8.1", "janki"), "sc_neend", z=(1.0, 1.12))
SOLO(a_("8.2", -.1), "rehat_raat", "laajo", 1, dict(fear=1., nerv=1.))
CUT(a_("8.3", -.1), "jamna_baazu", "rehat_raat", x=(1700, 1250), h=1100, g=(.7, .7, .85))
INS(w_("8.3", "us", 0), "sc_neend", z=(1.15, 1.3))
INS(a_("8.4", -.1), "k_chooriyan", z=(1.0, 1.15), shake=(CUE["k8.4"],), amp=16, post=redf(CUE["k8.4"], .6))
WIDE(a_("8.5", -.1), "rehat_raat", [("lakh_hamla", 1300, 760, {})], z=(1.05, 1.1))
OTS(a_("8.6", -.1), "rehat_raat", "lakh", "janki", 1, dict(ang=1., fear=.4))
# ================================================================ 9 sawal, dhamki
tr("lights_out", a_("9.1"))
INS(a_("9.1", -.3), "sc_patti", z=(1.0, 1.1))
OTS(a_("9.2", -.1), "aangan_shaam", "laajo", "janki", 1, dict(fear=.3))
OTS(a_("9.3", -.1), "aangan_shaam", "janki", "laajo", -1, dict(blank=1, fear=.4))
WIDE(a_("9.4", -.2), "kotha_din", [("laajo_chalna", 700, 700, dict(cyc=("laajo_walk", 4, .16), x=(500, 1100)))], z=(1.05, 1.1))
WIDE(w_("9.4", "thambe"), "kotha_din", [("laajo_ghutna", 1250, 520, {})], z=(1.05, 1.12))
SOLO(a_("9.5", -.1), "kotha_din", "lakh", 1, dict(ang=1.))
INS(a_("9.6", -.2), "sc_thodi", z=(1.0, 1.1))
OTS(w_("9.6", "teri"), "kotha_din", "lakh", "laajo", 1, dict(ang=.9))
INS(a_("9.7", -.1), "kotha_din", z=(1.1, 1.2), g=(.8, .8, .85))
CUT(w_("9.7", "woh"), "ullu_b", "kotha_din", h=900, g=(.7, .7, .75))
# ================================================================ 10 kuan band, jhooti jeet, palta
tr("ink", a_("10.1"))
SOLO(a_("10.1", -.3), "kotha_raat", "laajo", 1, dict(ang=.7))
INS(a_("10.2", -.1), "i_hasiya", z=(1.0, 1.15))
INS(w_("10.2", "phir"), "rehat_band", z=(1.0, 1.12), g=NT)
SOLO(a_("10.3", -.1), "rehat_band", "laajo", 1, dict(ang=.5))
INS(a_("10.4", -.1), "rehat_band", z=(1.0, 1.1), g=(.7, .72, .85))
INS(a_("10.5", -.1), "sc_sote", z=(1.0, 1.1), g=(.6, .6, .7))
INS(a_("10.6", -.05), "i_thamba", z=(1.0, 1.25), g=LAMP, rumble=4, shake=(CUE["s4"],), amp=16)
INS(a_("10.7", -.1), "daraar", z=(1.0, 1.15), rumble=3)
INS(a_("10.8", -.1), "i_rassi", z=(1.0, 1.2))
INS(a_("10.9", -.1), "i_nishan", z=(1.1, 1.15))
INS(w_("10.9", "takiye"), "sc_sote", z=(1.2, 1.25))
INS(w_("10.9", "aur", 0), "aangan_raat", z=(1.1, 1.15))
SOLO(a_("10.10", -.1), "kotha_raat", "laajo", 1, dict(fear=.6, blank=1))
SOLO(a_("10.11", -.1), "kotha_raat", "laajo", 1, dict(fear=1.))
# ================================================================ 11 flashback, muqabla
tr("lights_out", a_("11.1"))
INS(a_("11.1", -.3), "fb_kuan", z=(1.0, 1.1), g=SEP)
INS(w_("11.1", "ek"), "k_fb", z=(1.0, 1.15), g=SEP)
INS(a_("11.2", -.1), "fb_bhara", z=(1.0, 1.15), g=SEP)
INS(a_("11.3", -.1), "i_thamba", z=(1.0, 1.15), g=LAMP, rumble=2)
INS(a_("11.4", -.1), "daraar", z=(1.1, 1.25))
INS(a_("11.5", -.1), "kuan_andar", z=(1.0, 1.2), g=(.6, .6, .7))
SOLO(a_("11.6", -.1), "kotha_raat", "laajo", 1, dict(fear=1., nerv=1.))
INS(a_("11.7", -.05), "k_jamna_laajo", z=(1.0, 1.12))
CUT(w_("11.7", "thikriyon"), "jamna_cu1", "kotha_raat", h=1350, g=(.75, .75, .85))
CUT(a_("11.8", -.1), "jamna_cheekh", "kotha_raat", h=1350, g=(.75, .75, .85))
WIDE(a_("11.9", -.1), "kotha_raat", [("lakh_chalna", 600, 780, dict(cyc=("lakh_walk", 4, .17), x=(400, 900)))], z=(1.05, 1.1))
INS(w_("11.9", "us", 0), "sc_mashaal", z=(1.0, 1.1))
SOLO(a_("11.10", -.1), "kotha_raat", "lakh", 1, dict(fear=1., nerv=1.))
INS(a_("11.11", -.1), "k_lakh_gala", z=(1.0, 1.15), shake=(CUE["k11.11"],), amp=16, post=redf(CUE["k11.11"], .6))
INS(a_("11.12", -.1), "k_lakh_daraar", z=(1.0, 1.15))
# ================================================================ 12 aakhri muqabla, khatma
WIDE(a_("12.1", -.1), "kotha_raat", [("jamna_reng", 1900, 1100, dict(x=(2000, 1350), fl=True)), ("laajo_dara", 800, 760, {})], z=(1.0, 1.08))
SOLO(a_("12.2", -.1), "kotha_raat", "laajo", 1, dict(ang=.6, fear=.4))
WIDE(a_("12.3", -.1), "aangan_raat", [("laajo_daurna", 500, 700, dict(cyc=("laajo_run", 4, .1), x=(300, 1300)))], z=(1.05, 1.1))
INS(w_("12.3", "aangan"), "sc_bail", z=(1.0, 1.1))
INS(w_("12.3", "aur", 0), "i_bailrassi", z=(1.0, 1.2))
CUT(a_("12.4", -.1), "jamna_cheekh", "kotha_raat", x=(1700, 1250), h=1350, fl=True, g=(.75, .75, .85))
INS(a_("12.5", -.1), "k_takhna", z=(1.0, 1.12))
INS(w_("12.5", "magar"), "i_takhna", z=(1.0, 1.2))
SOLO(a_("12.6", -.1), "kotha_raat", "laajo", 1, dict(ang=1., fear=.5))
INS(a_("12.7", -.1), "k_thamba", z=(1.0, 1.12), shake=(a_("12.7") + 2,), amp=18)
INS(a_("12.8", -.1), "kotha_girta", z=(1.0, 1.15), rumble=5)
INS(w_("12.8", "jamna"), "k_chhat", z=(1.0, 1.12), rumble=4)
INS(a_("12.9", -.1), "malba_subah", z=(1.0, 1.1), g=(.6, .6, .7))
INS(w_("12.9", "aur", 0), "i_haath_malba", z=(1.0, 1.2))
INS(a_("12.10", -.1), "k_tukre", z=(1.0, 1.2), post=lambda f, t, p, i: f * (1 - .85 * ss(.75, 1, p)))
INS(a_("12.11", -.1), "malba_subah", z=(1.0, 1.1), post=dust)
# ================================================================ 13 anjaam
tr("ink", a_("13.1"))
INS(a_("13.1", -.3), "sc_malba", z=(1.0, 1.1))
OTS(a_("13.2", -.1), "malba_subah", "janki", "laajo", 1, dict(sad=.7))
OTS(a_("13.3", -.1), "malba_subah", "laajo", "janki", -1, dict(sad=.4))
INS(a_("13.4", -.1), "i_takhna", z=(1.0, 1.15))
WIDE(w_("13.4", "us", 1), "khet_raasta", [("laajo_chalna", 900, 640, dict(cyc=("laajo_walk", 4, .16), x=(700, 1300)))], z=(1.05, 1.12))
INS(a_("13.5", -.1), "rehat_aakhir", z=(1.0, 1.12), g=NT)
CUT(w_("13.5", "aur", 0), "ullu_d", "rehat_aakhir", h=800, g=(.6, .6, .75))
S_(a_("13.6", -.1), None, ch=(), post=txt(["Aap kya kehte hain?", "Comment mein batayein"], (230, 230, 230), 110), split=False)


SMOKE = {"sc_mashaal", "kotha_girta", "k_chhat", "sc_hookah"}
DUST = {"kotha_din", "sandook", "malba_subah", "sc_malba"}
WATER = {"kuan_andar", "k_aks", "i_paani"}
for (t0, bg, spk, side, emo, gg) in list(SPLIT):
    nx = min([q["t"] for q in SH if q["t"] > t0 + .1] + [D["dur"]])
    k = 1
    while t0 + 2.6 * k < nx - 1.2:
        tt = t0 + 2.6 * k
        if k % 2:
            lk = (-1.0, .05) if side > 0 else (1.0, .05)
            S_(tt, bg, P_(1.0, 1344, 756), P_(1.08, 1344, 730), [C(spk, 1500 if side > 0 else 1180, 1760, 1560, light=l_(bg), look=(lk, lk), turn=-.8 * side, **emo)], g=gg, blur=4, post=lamp_post(bg), hard=True)
        else:
            OTS(tt, bg, spk, None, side, emo, z=1.06, g=gg, hard=True)
        k += 1
SKY = {"khet_raasta", "rehat_din", "aangan_shaam", "malba_subah", "ret_lakeer"}
BR = np.random.default_rng(7).uniform(0, 1, (6, 4))


def birds(f, t):
    """parinde: chhote V, par phadphadate, aasmaan mein ek taraf ud'te (asli chaal, koi warp nahi)"""
    u = f.clip(0, 255).astype(np.uint8).copy()
    for x0, y0, sp, ph in BR:
        X = ((x0 * 1.4 + t * (.035 + .03 * sp)) % 1.4 - .2) * W
        Y = (.06 + .2 * y0) * H + 6 * np.sin(t * 1.3 + ph * 6)
        s = 7 + 5 * sp; fl = np.sin(t * (9 + 4 * sp) + ph * 6)
        p = np.int32([[X - s, Y - s * .55 * fl], [X, Y + s * .15], [X + s, Y - s * .55 * fl]])
        cv2.polylines(u, [p], False, (28, 26, 30), 2, cv2.LINE_AA)
    return u.astype(np.float32)


def _speed(f, t, t0):
    """jhatka: peeche se radial speed lines (manga), 1.2 sec"""
    d = t - t0
    if not 0 <= d < 1.2: return f
    u = f.clip(0, 255).astype(np.uint8).copy(); r = np.random.default_rng(int(t * 24))
    for _ in range(90):
        a = r.uniform(0, 2 * np.pi); r0 = r.uniform(260, 420)
        cv2.line(u, (int(W / 2 + np.cos(a) * r0), int(H / 2 + np.sin(a) * r0 * .6)), (int(W / 2 + np.cos(a) * 1400), int(H / 2 + np.sin(a) * 900)), (235, 235, 240), r.integers(1, 4), cv2.LINE_AA)
    k = .55 * (1 - d / 1.2)
    return f * (1 - k) + u.astype(np.float32) * k


def post_all(f, t):
    for q, v in SCARE:
        f = _speed(f, t, q + .05)
    j = max(0, bisect.bisect_right(TS, t) - 1)
    bg = SH[j]["bg"]
    if bg in SKY:
        f = birds(f, t)
    if bg in SMOKE:      # bhatti/karhai/chulha: asli uthta dhuan
        m = smoke(t, 25)[..., None] * .16 * (1 - ss(.15, .7, yy / H))[..., None]      # sirf upar halka dhuan
        f = f * (1 - m) + np.float32((200, 205, 215)) * m
    if bg in DUST:       # kamre mein dhoop ke zarre
        f = mo.motes(f, t, 30, a=.22)
    if bg in WATER:      # paani ki halki chamak (sirf roshni, tasveer nahi khinchti)
        f = f * (1 + .06 * np.sin(xx * .02 + yy * .05 - t * 3.2)[..., None] * np.sin(yy * .013 + t * 1.7)[..., None])
    return f
