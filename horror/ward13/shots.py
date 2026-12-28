# WARD 13: har line ke shots. Layer pattern: koi warp nahi, bolne wala dikhe, Noori pehle saya phir side se.
exec(open('shots_common.py', encoding='utf-8').read())
SPLIT = []
SCARE = [(CUE[f"s{j}"], 1.) for j in range(6)]
BLK = [(e_("0.3", .15), CUE["title"])]
NT, DY, LAMP = (.55, .6, .72), (1., .98, .95), (.85, .9, .8)
NL, DL, LL = (.72, .78, .9), (1., 1., 1.), (.85, .95, .85)
LGT = dict(ward_raat=(NT, NL), ward_bistar=(NT, NL), ward_din=(DY, DL), ward_subah=(DY, DL), nurse_din=(DY, DL), nurse_raat=((.75, .72, .7), (.95, .9, .8)),
           gate=(DY, DL), gate_police=(DY, DL), lift=(NT, NL), lift_andar=(NT, NL), corridor=(NT, NL), canteen=(DY, DL), record=((.9, .85, .75), (1, .92, .8)),
           basement=((.55, .55, .5), (.8, .8, .7)), busstop=(DY, DL))
FLOOR = dict(ward_raat=1420, ward_bistar=1440, ward_din=1420, ward_subah=1420, nurse_din=1440, nurse_raat=1440, lift=1440, corridor=1440, canteen=1440,
             record=1440, basement=1440, busstop=1400, gate=1400, gate_police=1400)
PEETH = dict(nargis="nargis_peeth", tara="tara_peeth", nas="nas_peeth", tej="tej_peeth", tulsi="tulsi_peeth")
NIGHT = {"ward_raat", "ward_bistar", "lift", "lift_andar", "corridor", "basement"}


def flick(per=4., d=.18):
    def q(f, t, p, i):
        u = t % per
        return f * (.4 if u < d and (u * 40) % 2 < 1 else 1.)
    return q


def lamp_post(bg):
    if bg in ("nurse_raat", "record"):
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


def CHAL(t, bg, who, x0, x1, h, fl=False, run=False, per=None, cyc=None, also=(), z=(1.05, 1.1)):
    """asli chaal: walk/run cycle (har pose 0.15s / 0.1s), pair farsh par, saath aage khiske"""
    c = cyc or ((f"{who}_run", 4, per or .1) if run else (f"{who}_walk", 4, per or .15))
    chs = [(f"{who}_chalna", 0, h, dict(cyc=c, x=(x0, x1), fl=fl))]
    for w2, a2, b2, h2, p2 in also:
        chs.append((f"{w2}_chalna", 0, h2, dict(cyc=(f"{w2}_walk", 4, p2), x=(a2, b2), fl=fl, off=.07)))
    WIDE(t, bg, chs, z=z, x=(1344 + (x0 - 1344) * .15, 1344 + (x1 - 1344) * .15))


R_ = lambda: torch(.5, .5, .5, .25)
# ================================================================ 0 JHALAK
INS(a_("0.1", -.4), "i_ghari", z=(1.0, 1.15), g=(.7, .75, .85))
INS(w_("0.1", "aur", 0), "ward_bistar", z=(1.05, 1.2), g=NT, post=lamp_post("ward_bistar"))
INS(a_("0.2", -.1), "ward_bistar", z=(1.2, 1.32), x=(1500, 1550), g=(.5, .55, .7), post=R_())
FACE(a_("0.3", -.1), "nargis_f_darr", "ward_raat")
INS(w_("0.3", "bistar"), "k_jhalak", z=(1.0, 1.12))
INS(w_("0.3", "chhat"), "k_jhalak", z=(1.12, 1.3), y=(756, 600), shake=(CUE["s0"],), amp=20)
S_(CUE["title"], None, ch=(), post=txt(["WARD 13"], (60, 60, 210), 170), split=False, hard=True)
# ================================================================ 1 gate, nurse room
tr("lights_out", a_("1.1"))
INS(a_("1.1", -.3), "gate", z=(1.0, 1.12), x=(1200, 1450))
INS(w_("1.1", "is"), "ward_din", z=(1.0, 1.1))
WIDE(a_("1.2", -.2), "nurse_din", [("nargis_khara", 1300, 900, {})], z=(1.15, 1.2))
INS(w_("1.2", "kalaai"), "i_kada", z=(1.0, 1.2))
FACE(w_("1.2", "amma"), "nargis_f_smile", "nurse_din")
INS(a_("1.3", -.2), "i_phone", z=(1.0, 1.2))
FACE(w_("1.3", "nargis"), "nargis_f_hansi", "nurse_din")
# ================================================================ 2 ward din: Tara ke usool
tr("ink", a_("2.1"))
INS(a_("2.1", -.4), "sc_tara_mez", z=(1.0, 1.08))
OTS(w_("2.1", "pehli"), "ward_din", "tara", "nargis", 1, dict(ang=.6))
OTS(a_("2.2", -.1), "ward_din", "nargis", "tara", -1, dict())
OTS(a_("2.3", -.1), "ward_din", "tara", "nargis", 1, dict(ang=.7))
WIDE(w_("2.3", "bistar"), "ward_din", [("tara_ishara", 900, 820, {}), ("nargis_sunna", 1700, 820, dict(fl=True))], z=(1.0, 1.05))
OTS(w_("2.3", "aur", 0), "ward_din", "tara", "nargis", 1, dict(ang=.8))
OTS(a_("2.4", -.1), "ward_din", "nargis", "tara", -1, dict(smile=.4, fear=.3))
INS(a_("2.5", -.1), "sc_gadda", z=(1.0, 1.1))
INS(a_("2.6", -.05), "k_kalaai_patti", z=(1.0, 1.12), shake=(CUE["s1"],), amp=18)
WIDE(w_("2.6", "tara"), "ward_din", [("tara_hamla", 1100, 820, {}), ("nas_dara", 1700, 760, dict(fl=True))], z=(1.0, 1.05))
INS(w_("2.6", "kata"), "i_patti_sira", z=(1.0, 1.2))
OTS(a_("2.7", -.1), "ward_din", "nas", "tara", 1, dict(sad=.9, fear=.5))
OTS(a_("2.8", -.1), "ward_din", "tara", "nas", -1, dict(ang=.8))
# ================================================================ 3 Tulsi aati hai
tr("lights_out", a_("3.1"))
INS(a_("3.1", -.3), "sc_tulsi_din", z=(1.0, 1.08))
CHAL(w_("3.1", "teis"), "ward_din", "nargis", 500, 1300, 860)
INS(w_("3.1", "ward"), "sc_tulsi_din", z=(1.1, 1.18))
OTS(a_("3.2", -.1), "ward_din", "tara", "nargis", 1, dict(ang=.6))
INS(w_("3.2", "terah"), "i_qainchi", z=(1.0, 1.15))
# ================================================================ 4 pehli raat
tr("ink", a_("4.1"))
INS(a_("4.1", -.3), "i_ghari", z=(1.0, 1.15), g=(.7, .75, .85))
INS(w_("4.1", "drip"), "i_drip", z=(1.0, 1.2))
WIDE(a_("4.2", -.2), "ward_raat", [("nargis_kursi", 1500, 700, {})], z=(1.1, 1.15))
INS(a_("4.3", -.1), "ward_bistar", z=(1.15, 1.25), x=(1500, 1500), g=(.5, .55, .7), post=R_())
INS(a_("4.4", -.2), "sc_tulsi_soti", z=(1.0, 1.1))
CUT(w_("4.4", "parde"), "noori_sil", "ward_bistar", x=1500, h=1200)
WIDE(a_("4.5", -.2), "ward_bistar", [("nargis_ishara", 1100, 860, {})], z=(1.05, 1.1))
INS(w_("4.5", "sirf"), "i_qainchi", z=(1.0, 1.2), g=(.7, .7, .85))
WIDE(a_("4.6", -.1), "ward_raat", [("nargis_mudna", 1350, 900, {})], z=(1.15, 1.2))
INS(a_("4.7", -.05), "k_noori_tulsi", z=(1.0, 1.1), shake=(CUE["s2"],), amp=20)
CUT(w_("4.7", "chehre"), "noori_munh", "ward_raat", h=1350)
FACE(a_("4.8", -.1), "nargis_f_scream", "ward_raat", h=1350)
WIDE(a_("4.9", -.1), "ward_raat", [("noori_tairna", (2300, 1700), 1150, dict(fl=True, y=(1330, 1310))), ("nargis_dara", 900, 860, {})], z=(1.0, 1.05))
WIDE(w_("4.9", "baalisht"), "ward_raat", [("noori_god", 1550, 1150, dict(fl=True, y=1330)), ("nargis_dara", 900, 860, {})], z=(1.05, 1.1))
INS(w_("4.9", "phir"), "noori_god", z=(1.0, 1.15), g=(.75, .75, .85))
INS(a_("4.10", -.1), "ward_raat", z=(1.0, 1.1), g=NT, post=flick(.5, .15))
INS(w_("4.10", "sirf"), "i_nishan", z=(1.0, 1.2))
CHAL(a_("4.11", -.1), "ward_raat", "tara", 2300, 1500, 860, fl=True, run=True)
OTS(w_("4.11", "batti"), "ward_raat", "tara", "nargis", 1, dict(ang=.9))
OTS(a_("4.12", -.1), "ward_raat", "nargis", "tara", -1, dict(fear=.8, sad=.4, nerv=.8))
OTS(a_("4.13", -.1), "ward_raat", "tara", "nargis", 1, dict(sad=.7))
INS(w_("4.13", "tab"), "ward_bistar", z=(1.0, 1.1), g=NT)
OTS(a_("4.14", -.1), "ward_raat", "nargis", "tara", -1, dict(ang=.8))
OTS(a_("4.15", -.1), "ward_raat", "tara", "nargis", 1, dict(ang=.7))
# ================================================================ 5 lift, Tejpal
tr("lights_out", a_("5.1"))
CHAL(a_("5.1", -.3), "lift", "tej", 300, 1100, 820, cyc=("tej_thak", 4, .2))
SOLO(w_("5.1", "band"), "lift", "tej", 1, dict(fear=.6, nerv=.6))
INS(a_("5.2", -.05), "k_tejpal", z=(1.0, 1.12), shake=(CUE["s3"], CUE["k5.2"]), amp=18, post=redf(CUE["k5.2"], .6))
INS(w_("5.2", "aur", 0), "lift_andar", z=(1.1, 1.3), g=NT)
INS(a_("5.3", -.1), "k_daant", z=(1.0, 1.12))
OTS(a_("5.4", -.1), "corridor", "nargis", "tara", 1, dict(ang=.8))
OTS(a_("5.5", -.1), "corridor", "tara", "nas", -1, dict(fear=.8))
# ================================================================ 6 canteen
tr("ink", a_("6.1"))
INS(a_("6.1", -.3), "sc_canteen", z=(1.0, 1.08))
OTS(w_("6.1", "tejpal"), "canteen", "nargis", "nas", 1, dict(fear=.4))
OTS(a_("6.2", -.1), "canteen", "nas", "nargis", -1, dict(sad=.8))
OTS(a_("6.3", -.1), "canteen", "nargis", "nas", 1, dict(fear=.5))
OTS(a_("6.4", -.1), "canteen", "nas", "nargis", -1, dict(sad=1.))
# ================================================================ 7 record room
tr("lights_out", a_("7.1"))
INS(a_("7.1", -.3), "sc_record", z=(1.0, 1.1))
INS(w_("7.1", "bistar"), "i_register", z=(1.0, 1.2))
INS(a_("7.2", -.1), "i_register", z=(1.2, 1.4), x=(1344, 1500))
SOLO(a_("7.3", -.1), "record", "nargis", 1, dict(ang=.5))
INS(w_("7.4", "aur"), "i_kada", z=(1.0, 1.2), g=(.8, .78, .7))
# ================================================================ 8 doosri raat
tr("ink", a_("8.1"))
INS(a_("8.1", -.3), "sc_tulsi_dard", z=(1.0, 1.1))
INS(w_("8.1", "ghari"), "i_ghari", z=(1.1, 1.2), g=(.7, .75, .85))
INS(a_("8.2", -.1), "sc_kheench", z=(1.0, 1.1))
INS(w_("8.2", "pattiyan"), "sc_kheench", z=(1.15, 1.3), x=(1344, 1000), shake=(w_("8.2", "pattiyan"),), amp=8)
INS(a_("8.3", -.1), "sc_kheench", z=(1.2, 1.3), x=(1500, 1550))
INS(a_("8.4", -.1), "k_neeche", z=(1.0, 1.12))
CUT(w_("8.4", "andar", 0), "noori_munh", "ward_raat", h=1400)
CUT(a_("8.5", -.1), "noori_f_ungli", "ward_raat", h=1200, fl=True)
FACE(a_("8.6", -.1), "nargis_f_scream", "ward_raat", h=1350)
INS(a_("8.7", -.1), "ward_raat", z=(1.0, 1.1), g=NT)
INS(a_("8.8", -.1), "i_drip", z=(1.0, 1.25), post=redf(a_("8.8") + 2, .5))
# ================================================================ 9 namak, Tara ke haath
tr("lights_out", a_("9.1"))
OTS(a_("9.1", -.2), "nurse_raat", "tara", "nargis", 1, dict(fear=.8, nerv=.8))
OTS(a_("9.2", -.1), "nurse_raat", "nargis", "tara", -1, dict(ang=.8))
INS(w_("9.2", "noori"), "i_register", z=(1.1, 1.2))
OTS(a_("9.3", -.1), "nurse_raat", "tara", "nargis", 1, dict(ang=.5, sad=.3))
INS(a_("9.4", -.2), "i_namak", z=(1.0, 1.15))
INS(w_("9.4", "aur"), "ward_raat", z=(1.0, 1.08), g=(.95, 1, 1))
INS(a_("9.5", -.1), "ward_raat", z=(1.1, 1.25), y=(756, 500), g=(.85, .9, .95), post=flick(1.1, .2))
INS(a_("9.6", -.05), "k_tara_ungli", z=(1.0, 1.12), shake=(CUE["s4"], CUE["k9.6"]), amp=18, post=redf(CUE["k9.6"], .6))
INS(w_("9.6", "khoon"), "i_namak", z=(1.1, 1.25))
INS(a_("9.7", -.1), "sc_tara_ghutne", z=(1.0, 1.08))
INS(a_("9.8", -.1), "sc_tara_ghutne", z=(1.12, 1.25), x=(1344, 1500))
WIDE(a_("9.9", -.1), "ward_raat", [("nargis_khara", 1200, 880, {}), ("noori_tairna", (2200, 1700), 1150, dict(fl=True, y=(1320, 1300)))], z=(1.0, 1.05))
WIDE(w_("9.9", "phir"), "ward_raat", [("nargis_khara", 1200, 880, {}), ("noori_peeth", (1750, 2300), 1150, dict(y=1320))], z=(1.05, 1.1))
OTS(a_("9.10", -.1), "ward_raat", "nas", "nargis", 1, dict(fear=.7))
INS(w_("9.10", "kade"), "i_kada", z=(1.0, 1.2))
# ================================================================ 10 sach
tr("ink", a_("10.1"))
INS(a_("10.1", -.3), "sc_stretcher", z=(1.0, 1.1))
OTS(a_("10.2", -.1), "corridor", "nas", "nargis", 1, dict(fear=.6))
OTS(a_("10.3", -.1), "ward_raat", "nargis", "nas", -1, dict(ang=.7))
OTS(a_("10.4", -.1), "ward_raat", "nas", "nargis", 1, dict(sad=1.))
INS(w_("10.4", "tejpal"), "i_dibba", z=(1.0, 1.15), g=(.7, .7, .7))
OTS(a_("10.5", -.1), "ward_raat", "nargis", "nas", -1, dict(fear=.6))
OTS(a_("10.6", -.1), "ward_raat", "nas", "nargis", 1, dict(sad=.8))
INS(w_("10.6", "main"), "ward_bistar", z=(1.0, 1.1), g=NT)
OTS(a_("10.7", -.1), "ward_raat", "nargis", "nas", -1, dict(smile=.3))
CHAL(w_("10.7", "khala"), "corridor", "nargis", 700, 1600, 860, also=[("nas", 300, 1150, 800, .17)])
# ================================================================ 11 basement
tr("lights_out", a_("11.1"))
INS(a_("11.1", -.3), "basement", z=(1.0, 1.15), post=torch(.5, .55, .45, .25))
INS(w_("11.1", "har"), "sc_basement", z=(1.0, 1.1))
OTS(a_("11.2", -.1), "basement", "nas", "nargis", 1, dict(fear=.5))
INS(a_("11.3", -.1), "k_naseeban", z=(1.0, 1.12), shake=(a_("11.3") + 1.5,), amp=14)
FACE(a_("11.4", -.1), "nargis_f_scream", "basement", h=1350)
WIDE(a_("11.5", -.1), "basement", [("nargis_khara", 1100, 880, {}), ("noori_tairna", (2200, 1550), 1150, dict(fl=True, y=(1330, 1310)))], z=(1.0, 1.06))
WIDE(w_("11.5", "pattiyan", 1), "basement", [("nargis_khara", 1100, 880, {}), ("noori_jhuk", 1450, 1150, dict(fl=True))], z=(1.06, 1.1))
INS(w_("11.5", "phir"), "basement", z=(1.1, 1.2))
OTS(a_("11.6", -.1), "basement", "nas", "nargis", 1, dict(fear=.6))
# ================================================================ 12 dibba, palta
tr("ink", a_("12.1"))
CHAL(a_("12.1", -.3), "ward_raat", "nargis", 500, 1300, 860, also=[("nas", 150, 900, 800, .17)])
INS(w_("12.1", "nargis"), "sc_dibba", z=(1.0, 1.1))
WIDE(a_("12.2", -.1), "ward_bistar", [("nargis_ghutna", 1200, 700, {})], z=(1.1, 1.15))
INS(a_("12.3", -.1), "i_ghari", z=(1.0, 1.15))
INS(w_("12.3", "pankha"), "i_drip", z=(1.0, 1.15))
OTS(a_("12.4", -.1), "ward_raat", "nas", "nargis", 1, dict(smile=.7))
CHAL(a_("12.5", -.2), "ward_subah", "nargis", 800, 1500, 860)
INS(w_("12.5", "barf"), "ward_subah", z=(1.05, 1.15))
FACE(w_("12.5", "usne"), "nargis_f_smile", "ward_subah")
WIDE(a_("12.6", -.1), "ward_raat", [("nargis_mudna", 1350, 900, {})], z=(1.15, 1.2))
INS(a_("12.7", -.1), "i_dibba", z=(1.0, 1.2))
INS(a_("12.8", -.05), "noori_badtar", z=(1.0, 1.15), shake=(CUE["s5"],), amp=22)
INS(a_("12.9", -.1), "k_chhat", z=(1.0, 1.12))
CUT(w_("12.9", "pet"), "noori_badtar", "ward_raat", h=1300)
INS(a_("12.10", -.1), "sc_tulsi_dard", z=(1.0, 1.12))
INS(w_("12.10", "noori"), "k_chhat", z=(1.12, 1.3))
WIDE(a_("12.11", -.1), "ward_raat", [("nas_daurna", 1000, 760, dict(cyc=("nas_run", 4, .1), x=(1200, 400)))], z=(1.0, 1.05))
CHAL(a_("12.12", -.2), "ward_raat", "tara", 2300, 1500, 860, fl=True)
OTS(a_("12.13", -.1), "ward_raat", "tara", "nargis", 1, dict(sad=.8))
OTS(a_("12.14", -.1), "ward_raat", "nargis", "tara", -1, dict(ang=.7))
INS(a_("12.15", -.1), "k_tara_chehra", z=(1.0, 1.12), shake=(CUE["k12.15"],), amp=16, post=redf(CUE["k12.15"], .6))
FACE(a_("12.16", -.1), "nargis_f_scream", "ward_raat", h=1350)
INS(a_("12.17", -.1), "k_tara_chehra", z=(1.12, 1.25))
OTS(a_("12.18", -.1), "ward_raat", "tara", "nargis", 1, dict(sad=1.))
FACE(e_("12.18", .3), "nargis_f_sanjeeda", "ward_raat")
INS(a_("12.19", -.1), "i_phone", z=(1.1, 1.2))
INS(w_("12.19", "register"), "i_register", z=(1.2, 1.3))
INS(w_("12.19", "magar"), "i_kada", z=(1.1, 1.25))
INS(w_("12.19", "aur", 0), "noori_god", z=(1.0, 1.12), g=(.75, .75, .85))
OTS(a_("12.20", -.1), "ward_raat", "tara", "nargis", 1, dict(sad=1.))
FACE(w_("12.20", "aur", 0), "nargis_f_rona", "ward_raat")
INS(a_("12.21", -.1), "k_tara_chehra", z=(1.2, 1.3), g=(.6, .55, .55))
# ================================================================ 13 aakhri muqabla
tr("lights_out", a_("13.1"))
INS(a_("13.1", -.3), "k_chhat", z=(1.0, 1.1))
SOLO(a_("13.2", -.1), "ward_raat", "nargis", 1, dict(fear=.6))
OTS(a_("13.3", -.1), "ward_raat", "nargis", "tulsi", 1, dict(ang=.8))
WIDE(a_("13.4", -.1), "ward_raat", [("nargis_ishara", 1000, 880, {}), ("noori_tairna", (2300, 1800), 1150, dict(fl=True, y=(1320, 1300)))], z=(1.0, 1.05))
INS(w_("13.4", "nargis", 1), "i_kada", z=(1.0, 1.2))
SOLO(a_("13.5", -.1), "ward_raat", "nargis", 1, dict(sad=.8))
INS(a_("13.6", -.1), "sc_god_patti", z=(1.0, 1.1))
SOLO(a_("13.7", -.1), "ward_bistar", "nargis", -1, dict(sad=1.))
INS(a_("13.8", -.1), "k_nargis_lipti", z=(1.0, 1.15))
INS(a_("13.9", -.1), "sc_god_patti", z=(1.12, 1.25))
CUT(w_("13.9", "choubees"), "noori_a_face", "ward_raat", h=1300)
INS(a_("13.10", -.1), "sc_god_noori", z=(1.0, 1.1))
INS(a_("13.11", -.1), "i_kada", z=(1.0, 1.2))
INS(w_("13.11", "bais"), "sc_god_noori", z=(1.12, 1.2))
CUT(a_("13.12", -.1), "noori_dhool", "ward_raat", h=1250)
INS(a_("13.13", -.1), "i_saaf_patti", z=(1.0, 1.15))
INS(a_("13.14", -.1), "sc_tulsi_bacha", z=(1.0, 1.1))
# ================================================================ 14 anjaam
tr("ink", a_("14.1"))
INS(a_("14.1", -.3), "ward_subah", z=(1.0, 1.12), post=dust)
INS(a_("14.2", -.1), "gate_police", z=(1.0, 1.1))
CHAL(w_("14.2", "naseeban"), "gate", "nas", 900, 1700, 620, per=.17)
INS(a_("14.3", -.1), "busstop", z=(1.0, 1.1))
INS(w_("14.3", "wahan"), "i_kalaai", z=(1.0, 1.2))
INS(a_("14.4", -.1), "sc_busstop", z=(1.0, 1.12))
INS(a_("14.5", -.1), "record", z=(1.0, 1.1))
INS(w_("14.5", "murda"), "i_register_patti", z=(1.0, 1.2))
S_(a_("14.6", -.1), None, ch=(), post=txt(["Aap kya karte?", "Comment mein batayein"], (230, 230, 230), 110), split=False)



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


SNOW = {"gate", "gate_police", "busstop"}
SKY = {"gate", "busstop", "ward_subah"}
DUST = {"basement", "record", "nurse_din", "nurse_raat", "sc_record", "sc_basement"}
TUBE = {"ward_raat", "corridor", "lift", "ward_bistar"}
BR = np.random.default_rng(7).uniform(0, 1, (6, 4))


def birds(f, t):
    u = f.clip(0, 255).astype(np.uint8).copy()
    for x0, y0, sp, ph in BR:
        X = ((x0 * 1.4 + t * (.035 + .03 * sp)) % 1.4 - .2) * W
        Y = (.06 + .2 * y0) * H + 6 * np.sin(t * 1.3 + ph * 6)
        s = 7 + 5 * sp; fl = np.sin(t * (9 + 4 * sp) + ph * 6)
        p = np.int32([[X - s, Y - s * .55 * fl], [X, Y + s * .15], [X + s, Y - s * .55 * fl]])
        cv2.polylines(u, [p], False, (28, 26, 30), 2, cv2.LINE_AA)
    return u.astype(np.float32)


def drops(f, t, x=.5, y0=.45, y1=.85, per=.42):
    """drip ki boond: upar se neeche girti"""
    u = f.clip(0, 255).astype(np.uint8).copy()
    for k in range(3):
        q = ((t + k * per / 3) % per) / per
        cv2.ellipse(u, (int(x * W), int((y0 + (y1 - y0) * q * q) * H)), (5, 8), 0, 0, 360, (60, 40, 170) if t > 0 else (200, 200, 220), -1, cv2.LINE_AA)
    return u.astype(np.float32)


def post_all(f, t):
    for q, v in SCARE:
        f = _speed(f, t, q + .05)
    j = max(0, bisect.bisect_right(TS, t) - 1)
    bg = SH[j]["bg"]
    if bg in SNOW:
        f = snow(f, t, .55, .8, 60)
    if bg in SKY:
        f = birds(f, t)
    if bg in DUST:
        f = mo.motes(f, t, 30, a=.22)
    if bg in TUBE and (t * 1.7) % 9 < .12:      # tube light ki jhapak
        f = f * .55
    if bg == "basement":
        f = drops(f, t + 1.3, .72, .1, .9, .9)
    return f
