# RONA: har line ke shots. Baat = kandhe ke peeche se (OTS), bhoot side se, chehra jazbe se.
exec(open('shots_common.py', encoding='utf-8').read())
SPLIT = []
SCARE = [(CUE[f"s{j}"], 1.) for j in range(7)]
BLK = [(e_("0.3", .2), CUE["title"])]
NT, DY, LAMP, SEP = (.55, .58, .72), (1., .97, .92), (1., .84, .64), (1., .9, .7)
NL, DL, LL = (.72, .74, .9), (1., 1., 1.), (1., .86, .7)
LGT = dict(kamra_raat=(LAMP, LL), kamra_din=(DY, DL), aangan=(DY, DL), aangan_subah=(DY, DL), khet_din=(DY, DL), bhatti_shaam=((.95, .8, .7), (1, .88, .78)),
           bhatti_raat=((.9, .78, .66), LL), darwaza_raat=(NT, NL), mendh=(NT, NL), ganna_andar=(NT, NL), tahli=(NT, NL), khaat_din=(DY, DL), sehan=(DY, DL),
           gali_raat=(NT, NL), hosp=(DY, DL), kamra_aakhir=(LAMP, LL), tahli_jali=(DY, DL), shaadi84=(SEP, SEP), bhatti84=(SEP, SEP))
FLOOR = dict(kamra_raat=1400, kamra_din=1400, aangan=1420, aangan_subah=1420, khet_din=1380, bhatti_shaam=1400, bhatti_raat=1420, darwaza_raat=1430,
             mendh=1400, ganna_andar=1400, tahli=1380, khaat_din=1420, sehan=1420, gali_raat=1430, kamra_aakhir=1400, tahli_jali=1400)
PEETH = dict(bashir="bashir_peeth", ghazala="ghazala_peeth", bakht="bakht_peeth", gamoo="gamoo_peeth")
NIGHT = {"kamra_raat", "darwaza_raat", "mendh", "ganna_andar", "tahli", "gali_raat", "kamra_aakhir", "bhatti_raat"}


def flick(per=4., d=.18):
    def q(f, t, p, i):
        u = t % per
        return f * (.4 if u < d and (u * 40) % 2 < 1 else 1.)
    return q


def lamp_post(bg):
    if bg in ("kamra_raat", "kamra_aakhir", "bhatti_raat"):
        return ch_(lambda f, t, p, i: f * (1 + .05 * np.sin(t * 9) + .03 * np.sin(t * 23)), torch(.5, .5, .55, .35))
    if bg in NIGHT:
        return ch_(flick(5.3), torch(.5, .5, .6, .3))
    return None


def fxs(bg):
    if bg in NIGHT: return dict(fog=.28, fcol=(70, 75, 95))
    if bg in ("khet_din", "tahli_jali", "aangan_subah"): return dict(fog=.12)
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


# ================================================================ 0 JHALAK
WIDE(a_("0.1", -.4), "kamra_raat", [("ghazala_jhukna", 1800, 860, dict(fl=True, y=1370))], z=(1.2, 1.32), x=(1580, 1560), y=(820, 820))
INS(w_("0.1", "bacha"), "i_palna", z=(1.0, 1.25), g=(.75, .7, .7), post=torch(.5, .5, .5, .3))
CUT(w_("0.1", "woh", 0), "bacha_ghoor", "kamra_raat", h=1100)
FACE(w_("0.1", "aur", 0), "ghazala_f_darr", "kamra_raat")
FACE(a_("0.2", -.1), "ghazala_f_scream", "kamra_raat", h=1350)
INS(a_("0.2") + 1.3, "i_palna", z=(1.15, 1.2), g=(.55, .5, .55), post=torch(.5, .5, .4, .25))
CUT(a_("0.3", -.05), "rona_haath", "kamra_raat", y=1300, h=900, hard=True)
CUT(w_("0.3", "bache"), "khol_palna", "kamra_raat", h=1200)
S_(CUE["title"], None, ch=(), post=txt(["RONA"], (60, 60, 210), 170), split=False, hard=True)
# ================================================================ 1 khet + aangan
tr("lights_out", a_("1.1"))
INS(a_("1.1", -.3), "khet_din", z=(1.0, 1.15), x=(1200, 1500), post=dust)
WIDE(w_("1.1", "isi"), "khet_din", [("bashir_chalna", 1700, 520, dict(cyc=("bashir_walk", 4, .15), x=(1500, 1900)))], z=(1.1, 1.15))
INS(w_("1.1", "aur", 0), "aangan", z=(1.0, 1.12))
OTS(a_("1.2", -.1), "aangan", "bakht", "ghazala", 1, dict(ang=.7))
INS(w_("1.2", "baanjh"), "sc_taane", z=(1.0, 1.1))
OTS(a_("1.3", -.1), "aangan", "ghazala", "bakht", -1, dict(sad=.8))
INS(a_("1.4", -.1), "i_dhaage7", z=(1.0, 1.2))
FACE(w_("1.4", "ghazala", 1), "ghazala_f_fikr", "aangan")
# ================================================================ 2 bhatti
tr("ink", a_("2.1"))
INS(e_("1.4", .3), "bhatti_shaam", z=(1.0, 1.1))
OTS(a_("2.1", -.1), "bhatti_shaam", "bashir", "bakht", 1, dict(smile=.7))
OTS(a_("2.2", -.1), "bhatti_shaam", "bakht", "bashir", -1, dict(ang=.6, fear=.4, nerv=.7))
SOLO(w_("2.2", "chalees"), "bhatti_shaam", "bakht", -1, dict(fear=.9, ang=.3, nerv=.7))
# ================================================================ 3 darwaza, khet, tahli, aangan
tr("lights_out", a_("3.1"))
INS(a_("3.1", -.3), "darwaza_raat", z=(1.0, 1.12), g=NT, post=lamp_post("darwaza_raat"))
INS(w_("3.1", "haath"), "i_katora", z=(1.0, 1.2), g=(.8, .8, .9))
OTS(a_("3.2", -.1), "darwaza_raat", "ghazala", "bashir", 1, dict(nerv=.8))
WIDE(a_("3.3", -.2), "mendh", [("bashir_chalna", 1000, 700, dict(cyc=("bashir_walk", 4, .15), x=(800, 1300)))], z=(1.05, 1.15))
FACE(w_("3.3", "patla"), "bashir_f_fikr", "mendh")
INS(w_("3.3", "taali"), "ganna_andar", z=(1.0, 1.3), g=NT, post=lamp_post("ganna_andar"))
OTS(a_("3.4", -.1), "mendh", "gamoo", "bashir", 1, dict(fear=.9, nerv=.8))
OTS(a_("3.5", -.1), "mendh", "bashir", "gamoo", -1, dict(sad=.4))
WIDE(a_("3.6", -.2), "tahli", [("bashir_chalna", 900, 700, dict(cyc=("bashir_walk", 4, .15), x=(700, 1100)))], z=(1.0, 1.1))
INS(w_("3.6", "tahli", 1), "i_tahli_bacha", z=(1.0, 1.2), g=(.85, .85, .95))
WIDE(w_("3.6", "aur", 0), "tahli", [("bashir_jhukna", 1250, 680, {}), ("bacha_sota", 1520, 160, dict(y=1385))], z=(1.25, 1.35), x=(1350, 1380), y=(1050, 1050))
CUT(a_("3.7", -.1), "bacha_ghoor", "tahli", h=1100)
INS(w_("3.7", "ganne"), "ganna_andar", z=(1.0, 1.25), g=NT, post=lamp_post("ganna_andar"))
INS(a_("3.8", -.05), "i_aankhein", z=(1.1, 1.3), g=(.6, .65, .8), post=torch(.5, .5, .4, .2))
WIDE(a_("3.9", -.1), "aangan", [("bashir_chalna", 900, 720, dict(cyc=("bashir_walk", 4, .15), x=(700, 1150)))], z=(1.05, 1.1), g=NT, post=torch(.5, .5, .6, .3))
OTS(a_("3.10", -.1), "aangan", "ghazala", "bashir", 1, dict(smile=.6, sad=.3), g=NT)
OTS(a_("3.11", -.1), "aangan", "bakht", "bashir", -1, dict(ang=.8, fear=.5), g=NT)
SOLO(w_("3.11", "wapas"), "aangan", "bakht", -1, dict(ang=.9), g=NT)
OTS(a_("3.12", -.1), "aangan", "ghazala", "bakht", 1, dict(ang=.6), g=NT)
# ================================================================ 4 kamra raat
tr("ink", a_("4.1"))
INS(a_("4.1", -.3), "sc_doodh", z=(1.0, 1.15))
CUT(w_("4.1", "bacha"), "bacha_ghoor", "kamra_raat", h=1050)
INS(w_("4.1", "aur", 0), "i_dhaaga1", z=(1.0, 1.25))
INS(a_("4.2", -.2), "sc_sote", z=(1.0, 1.1), g=(.6, .6, .7))
FACE(w_("4.2", "kamre"), "bashir_f_darr", "kamra_raat")
INS(w_("4.2", "palna"), "kamra_aakhir", z=(1.0, 1.15))
CUT(w_("4.2", "palne"), "khol_palna", "kamra_raat", h=1150)
INS(a_("4.3", -.1), "sc_kona", z=(1.0, 1.15), g=(.75, .75, .9), shake=(CUE["s2"],), amp=20)
CUT(w_("4.3", "phir"), "rona_matka", "kamra_raat", x=1100, h=1100)
INS(w_("4.3", "chehre"), "rona_cu1", z=(1.0, 1.15), g=(.8, .8, .9))
INS(w_("4.3", "aankhon"), "rona_cu2", z=(1.0, 1.2), g=(.8, .8, .9))
FACE(a_("4.4", -.1), "bashir_f_scream", "kamra_raat", h=1400, shake=(a_("4.4"),), amp=12)
INS(a_("4.5", -.1), "kamra_raat", z=(1.0, 1.1))
CUT(w_("4.5", "palne"), "bacha_sota", "kamra_raat", h=900)
OTS(a_("4.6", -.1), "kamra_raat", "ghazala", "bashir", 1, dict())
INS(a_("4.7", -.1), "kamra_din", z=(1.0, 1.1))
INS(w_("4.7", "subah"), "i_ghutne", z=(1.0, 1.25))
# ================================================================ 5 gamoo, aangan
tr("lights_out", a_("5.1"))
INS(a_("5.1", -.3), "sc_gamoo_khaat", z=(1.0, 1.1))
OTS(w_("5.1", "teen"), "khaat_din", "gamoo", "bashir", 1, dict(fear=.7, nerv=.6))
FACE(w_("5.1", "phir"), "gamoo_f_darr", "khaat_din")
OTS(a_("5.2", -.1), "khaat_din", "bashir", "gamoo", -1, dict(fear=.4))
OTS(a_("5.3", -.1), "khaat_din", "gamoo", "bashir", 1, dict(sad=.6))
WIDE(a_("5.4", -.2), "aangan", [("bakht_chalna", 900, 680, dict(cyc=("bakht_walk", 4, .17), x=(700, 1300)))], z=(1.05, 1.1))
WIDE(w_("5.4", "ghazala"), "aangan", [("ghazala_daurna", 600, 700, dict(cyc=("ghazala_run", 4, .1), x=(300, 1000)))], z=(1.05, 1.1))
OTS(a_("5.5", -.1), "aangan", "ghazala", "bakht", 1, dict(ang=.8))
OTS(a_("5.6", -.1), "aangan", "bakht", "ghazala", -1, dict(ang=.6, fear=.7))
INS(a_("5.7", -.1), "rona_haath", z=(1.0, 1.15), g=(.9, .9, .9))
CUT(w_("5.7", "saaton"), "bacha_taali", "aangan", h=1100)
OTS(a_("5.8", -.1), "aangan", "ghazala", "bakht", 1, dict(sad=.7))
# ================================================================ 6 kamra raat 2
tr("ink", a_("6.1"))
INS(a_("6.1", -.3), "i_dhaage5", z=(1.0, 1.2), g=(.7, .7, .85))
INS(w_("6.1", "aadhi"), "gali_raat", z=(1.0, 1.15), g=NT, post=lamp_post("gali_raat"))
INS(a_("6.2", -.1), "saya", z=(1.0, 1.15), g=(.7, .7, .8))
FACE(a_("6.3", -.1), "bashir_f_fikr", "kamra_raat")
INS(w_("6.3", "amma"), "sc_bakht_soti", z=(1.0, 1.15))
FACE(a_("6.4", -.2), "bashir_f_darr", "kamra_raat")
INS(w_("6.4", "aur", 0), "darwaza_raat", z=(1.2, 1.3), g=NT, post=flick(.4, .12))
# ================================================================ 7 sehan, lori, daranti
tr("lights_out", a_("7.1"))
INS(a_("7.1", -.3), "sehan", z=(1.0, 1.15))
CUT(w_("7.1", "bacha"), "bacha_sikur", "sehan", h=1100, shake=(w_("7.1", "bacha"),), amp=10)
OTS(a_("7.2", -.1), "sehan", "ghazala", "bashir", 1, dict(fear=.4))
INS(a_("7.3", -.2), "sc_lori", z=(1.0, 1.1))
CUT(w_("7.3", "chup"), "bacha_rota", "kamra_raat", h=1050)
WIDE(a_("7.4", -.1), "kamra_raat", [("ghazala_lori", 1344, 1100, dict(sway=2.5))], z=(1.3, 1.4), y=(820, 820))
INS(a_("7.5", -.1), "sc_lori", z=(1.1, 1.2))
OTS(a_("7.6", -.1), "kamra_raat", "bashir", "ghazala", 1, dict(fear=.3))
OTS(a_("7.7", -.1), "kamra_raat", "ghazala", "bashir", -1, dict(smile=.6))
INS(a_("7.8", -.1), "sc_lori2", z=(1.0, 1.15))
INS(w_("7.8", "jis"), "sc_lori2", z=(1.2, 1.4), x=(1344, 900))
INS(a_("7.9", -.2), "sc_daranti", z=(1.0, 1.15))
INS(w_("7.9", "ghis"), "i_daranti", z=(1.0, 1.2), g=(.8, .75, .7))
OTS(a_("7.10", -.1), "kamra_raat", "ghazala", "bakht", 1, dict(ang=.8))
OTS(a_("7.11", -.1), "kamra_raat", "bakht", "ghazala", -1, dict(sad=.8, fear=.3))
# ================================================================ 8 gamoo ki maut
tr("ink", a_("8.1"))
WIDE(a_("8.1", -.3), "darwaza_raat", [("gamoo_khara", 1500, 760, {})], z=(1.1, 1.15))
OTS(a_("8.2", -.1), "darwaza_raat", "gamoo", "bashir", 1, dict(ang=.7))
OTS(a_("8.3", -.1), "darwaza_raat", "ghazala", "gamoo", -1, dict(fear=.8, ang=.5, nerv=.9))
INS(a_("8.4", -.2), "aangan", z=(1.0, 1.1), g=NT, post=torch(.5, .6, .5, .3))
CUT(w_("8.4", "rengta"), "bacha_reng", "aangan", h=900, g=NT)
WIDE(w_("8.4", "khet"), "mendh", [("gamoo_chalna", 1200, 700, dict(cyc=("gamoo_walk", 4, .18), x=(900, 1500)))], z=(1.05, 1.12))
SOLO(a_("8.5", -.1), "ganna_andar", "gamoo", 1, dict(fear=.9, nerv=.9))
INS(a_("8.6", -.1), "ganna_andar", z=(1.0, 1.3), g=NT, post=lamp_post("ganna_andar"))
SOLO(a_("8.7", -.1), "ganna_andar", "gamoo", 1, dict(sad=1., fear=.6, nerv=.8))
WIDE(w_("8.7", "maaf"), "ganna_andar", [("gamoo_ghutna", 1300, 620, {})], z=(1.15, 1.25))
CUT(a_("8.8", -.05), "bacha_reng", "ganna_andar", h=900)
CUT(w_("8.8", "phir"), "rona_phaar", "ganna_andar", h=1300, shake=(w_("8.8", "phir"),), amp=14)
WIDE(w_("8.8", "aath"), "ganna_andar", [("rona_khara", 1500, 1150, dict(fl=True)), ("gamoo_dara", 900, 620, {})], z=(1.0, 1.1))
INS(w_("8.8", "rona"), "rona_haath", z=(1.0, 1.2), g=(.8, .6, .5), post=redf(w_("8.8", "rona"), .4))
INS(a_("8.9", -.1), "k_gamoo", z=(1.0, 1.15), shake=(CUE["k8.9"],), amp=16, post=redf(CUE["k8.9"], .7))
INS(a_("8.10", -.1), "ganna_andar", z=(1.1, 1.4), g=(.5, .5, .65), post=torch(.5, .5, .4, .25))
tr("lights_out", a_("8.11"))
INS(a_("8.11", -.3), "i_lalten", z=(1.0, 1.2))
# ================================================================ 9 raaz
tr("ink", a_("9.1"))
CUT(a_("9.1", -.3), "bacha_silai", "kamra_din", h=1100)
OTS(a_("9.2", -.1), "aangan", "bashir", "bakht", 1, dict(ang=.7))
OTS(a_("9.3", -.1), "aangan", "bakht", "bashir", -1, dict(sad=.7))
CUT(w_("9.3", "shaadiyon"), "barkat_naqal", "shaadi84", h=1200)
INS(a_("9.4", -.2), "shaadi84", z=(1.0, 1.15), g=SEP)
CUT(w_("9.4", "bache"), "barkat_naqal", "shaadi84", h=1250, g=SEP)
INS(w_("9.4", "sab"), "i_pagri", z=(1.0, 1.15), g=SEP)
INS(a_("9.5", -.2), "bhatti84", z=(1.0, 1.15), g=SEP)
CUT(w_("9.5", "aur", 0), "barkat_darr", "bhatti84", h=1300, g=SEP, shake=(w_("9.5", "aur", 0),), amp=12)
INS(a_("9.6", -.1), "k_barkat", z=(1.0, 1.15), g=SEP, post=redf(CUE["k9.6"], .5))
INS(w_("9.6", "sab"), "bhatti84", z=(1.15, 1.3), g=SEP)
OTS(a_("9.7", -.1), "aangan", "bakht", "bashir", -1, dict(sad=1.))
SOLO(w_("9.7", "isi"), "aangan", "bakht", -1, dict(sad=1.))
OTS(a_("9.8", -.1), "aangan", "bashir", "bakht", 1, dict(ang=.8, sad=.4))
OTS(a_("9.9", -.1), "aangan", "bakht", "bashir", -1, dict(sad=.9))
SOLO(w_("9.9", "sharm"), "aangan", "bakht", -1, dict(sad=.9))
# ================================================================ 10 dhaage, aag
tr("lights_out", a_("10.1"))
INS(a_("10.1", -.3), "kamra_raat", z=(1.0, 1.1))
INS(w_("10.1", "saat"), "i_dhaage5", z=(1.0, 1.25))
OTS(a_("10.2", -.1), "kamra_raat", "bashir", "ghazala", 1, dict(fear=.4))
OTS(a_("10.3", -.1), "kamra_raat", "ghazala", "bashir", -1, dict(ang=.6))
FACE(a_("10.4", -.2), "bashir_f_pakka", "kamra_raat")
WIDE(w_("10.4", "aadhi"), "mendh", [("bashir_daurna", 600, 700, dict(cyc=("bashir_run", 4, .1), x=(300, 1600)))], z=(1.05, 1.1))
FACE(w_("10.4", "rondi"), "bashir_f_darr", "ganna_andar")
WIDE(a_("10.5", -.2), "tahli", [("bashir_jhukna", 1100, 680, {})], z=(1.1, 1.2), post=ch_(lamp_post("tahli"), redf(w_("10.5", "aag"), .9)))
INS(w_("10.5", "aag"), "tahli", z=(1.15, 1.3), g=(1.2, .8, .6), post=ch_(redf(w_("10.5", "aag"), 1.), lambda f, t, p, i: f * (1 + .15 * np.sin(t * 17))))
FACE(a_("10.6", -.1), "bashir_f_scream", "tahli", g=(1.1, .7, .5))
INS(a_("10.7", -.1), "tahli", z=(1.0, 1.15), g=(1.1, .75, .55))
INS(w_("10.7", "subah"), "tahli_jali", z=(1.0, 1.15), post=dust)
# ================================================================ 11 sukoon, Bakhtawar ki maut
tr("ink", a_("11.1"))
INS(a_("11.1", -.3), "aangan_subah", z=(1.0, 1.1), post=dust)
WIDE(w_("11.1", "bashir", 0), "aangan_subah", [("bashir_kursi", 1400, 620, {})], z=(1.1, 1.15))
OTS(a_("11.2", -.1), "aangan_subah", "bakht", "bashir", 1, dict(smile=.8))
INS(a_("11.3", -.1), "kamra_din", z=(1.0, 1.1))
INS(w_("11.3", "us"), "i_dhaage6", z=(1.0, 1.25))
INS(a_("11.4", -.1), "i_palna", z=(1.0, 1.25), shake=(CUE["s5"],), amp=18)
INS(a_("11.5", -.1), "kamra_aakhir", z=(1.0, 1.2), g=(.6, .55, .6))
INS(a_("11.6", -.1), "sc_bakht_soti", z=(1.0, 1.15), g=(.55, .55, .7))
SOLO(a_("11.7", -.1), "kamra_raat", "bakht", 1, dict(fear=.6))
INS(a_("11.8", -.1), "k_bakht", z=(1.0, 1.15), shake=(CUE["k11.8"],), amp=16, post=redf(CUE["k11.8"], .7))
WIDE(a_("11.9", -.1), "kamra_raat", [("bashir_hamla", 1000, 760, {}), ("rona_jhuk", 1700, 1100, dict(fl=True))], z=(1.0, 1.05))
INS(a_("11.10", -.1), "i_daranti", z=(1.1, 1.3), shake=(a_("11.10"),), amp=14)
WIDE(w_("11.10", "rona", 1), "kamra_raat", [("bashir_zakhmi", 1000, 560, {}), ("rona_hamla", 1650, 1100, dict(fl=True))], z=(1.0, 1.08))
INS(a_("11.11", -.1), "k_dupatta", z=(1.0, 1.15))
FACE(a_("11.12", -.1), "bakht_f_blink", "kamra_raat")
INS(a_("11.13", -.1), "sc_lori", z=(1.0, 1.15), g=(.7, .6, .65))
# ================================================================ 12 palta
OTS(a_("12.1", -.2), "kamra_raat", "bashir", "ghazala", 1, dict(ang=.7, sad=.6))
OTS(a_("12.2", -.1), "kamra_raat", "ghazala", "bashir", -1, dict(sad=1.))
SOLO(w_("12.2", "main", 2), "kamra_raat", "ghazala", -1, dict(sad=1.))
FACE(a_("12.3", -.1), "ghazala_f_sanjeeda", "kamra_raat")
INS(end_ := e_("12.3", .5), "i_katora", z=(1.1, 1.2))
INS(end_ + .65, "sc_lori", z=(1.2, 1.25))
INS(end_ + 1.3, "i_dhaage5", z=(1.2, 1.25))
OTS(a_("12.4", -.1), "kamra_raat", "ghazala", "bashir", -1, dict(ang=.5, sad=.6))
INS(w_("12.4", "woh", 1), "sc_lori2", z=(1.0, 1.15))
OTS(a_("12.5", -.1), "kamra_raat", "ghazala", "bashir", -1, dict(ang=.4))
INS(w_("12.5", "karhai"), "i_dhaage6", z=(1.1, 1.3))
# ================================================================ 13 bhatti, aakhri muqabla
tr("lights_out", a_("13.1"))
INS(a_("13.1", -.3), "bhatti_raat", z=(1.0, 1.1))
INS(w_("13.1", "karhai"), "i_karhai", z=(1.0, 1.15))
INS(w_("13.1", "saatvan"), "i_dhaage6", z=(1.2, 1.35))
WIDE(a_("13.2", -.1), "bhatti_raat", [("ghazala_lori", 1100, 1000, dict(sway=2., x=(800, 1150)))], z=(1.05, 1.1))
INS(a_("13.3", -.1), "sc_bhatti", z=(1.0, 1.1))
CUT(w_("13.3", "karhai"), "bacha_sikur", "bhatti_raat", h=1100)
CUT(w_("13.3", "rona"), "rona_peeche", "bhatti_raat", h=1150)
CUT(a_("13.4", -.1), "bacha_ghoor", "bhatti_raat", h=1050)
CUT(a_("13.5", -.1), "bacha_taali", "bhatti_raat", h=1050)
OTS(a_("13.6", -.1), "bhatti_raat", "ghazala", "bashir", 1, dict(ang=.9))
CUT(a_("13.7", -.05), "rona_phaar", "bhatti_raat", h=1300, shake=(a_("13.7"),), amp=14)
INS(w_("13.7", "aath"), "sc_muqabla", z=(1.0, 1.12))
INS(w_("13.7", "magar"), "sc_muqabla", z=(1.15, 1.3), x=(1344, 1100))
FACE(a_("13.8", -.1), "ghazala_f_scream", "bhatti_raat", h=1400)
WIDE(a_("13.9", -.1), "bhatti_raat", [("bashir_hamla", 900, 760, {})], z=(1.1, 1.15))
INS(w_("13.9", "ghazala", 1), "k_baazu", z=(1.0, 1.15), shake=(CUE["k13.9"],), amp=18, post=redf(CUE["k13.9"], .6))
INS(a_("13.10", -.1), "i_karhai", z=(1.0, 1.15))
CUT(w_("13.10", "haath"), "rona_pighal", "bhatti_raat", h=1250)
INS(w_("13.10", "khaal"), "i_karhai", z=(1.15, 1.3))
INS(w_("13.10", "aakhir"), "i_aankhein", z=(1.0, 1.3), post=lambda f, t, p, i: f * (1 - .9 * ss(.6, 1, p)))
# ================================================================ 14 anjaam
tr("ink", a_("14.1"))
INS(a_("14.1", -.3), "khet_din", z=(1.0, 1.15), post=dust)
INS(a_("14.2", -.1), "sc_hosp", z=(1.0, 1.1))
INS(w_("14.2", "magar"), "ghazala_hosp", z=(1.0, 1.12))
INS(a_("14.3", -.1), "sc_aakhir", z=(1.0, 1.15))
INS(w_("14.3", "aur", 0), "khet_din", z=(1.1, 1.0), g=(.5, .52, .65))
S_(a_("14.4", -.1), None, ch=(), post=txt(["Aap kya karte?", "Comment mein batayein"], (230, 230, 230), 110), split=False)


SMOKE = {"bhatti_raat", "bhatti84", "i_karhai", "sc_bhatti"}
DUST = {"kamra_din", "aangan_subah", "sc_hosp"}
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
SKY = {"khet_din", "aangan_subah", "tahli_jali", "bhatti_shaam", "khaat_din", "aangan", "sehan"}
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
    return f
