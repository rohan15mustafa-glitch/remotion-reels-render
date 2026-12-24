# Darwaza (20 sec demo)
import horror_fx as hx
SCARE = [(CUE["s0"], 1.)]
BRK = []
OUT, IN, SICK = (.95, .72, .58), (.60, .76, .92), (.62, .95, .72)
FLASH = (.3, 9.75)
RC = np.random.default_rng(9).uniform(0, 1, (260, 4))


def rain(f, t, a=.5):
    m = np.zeros((H, W), np.uint8)
    for x, y, z, p in RC:
        z = .45 + .75 * z
        X, Y = (x * (W + 300) - t * 260 * z) % (W + 300) - 100, (y * H + t * 1900 * z) % (H + 160) - 80
        cv2.line(m, (int(X), int(Y)), (int(X - 9 * z), int(Y + 62 * z)), int(70 + 110 * z), 1 if z < .8 else 2, cv2.LINE_AA)
    return over(f, m.astype(np.float32) / 255 * a, (235, 205, 180))


def bolt(f, t):
    for q in FLASH:
        d = t - q
        if 0 <= d < .8:
            f = f * (1 + 1.1 * np.exp(-d * 6)) + np.float32((60, 42, 30)) * np.exp(-d * 6)
    return f


def lit(f, x, y, r, amb, col=(1, 1, 1)):
    """ek chiragh wali roshni: us se door sab andhera"""
    m = np.exp(-(((xx - x) / r) ** 2 + ((yy - y) / (r * .8)) ** 2))[..., None]
    return f * (amb + (1 - amb) * m * np.float32(col))


def under(f, a, col=(70, 170, 60)):
    """neeche se bimaar hari roshni"""
    m = ss(.15, 1.1, yy / H)[..., None]
    return f * (1 - .35 * a * (1 - m)) + f * m * np.float32(col) / 110 * a + m * np.float32(col) * .16 * a


p_out = lambda f, t, p, i: bolt(rain(lit(f, 900, 330, 1000, .5), t), t)
p_in = lambda x, y: (lambda f, t, p, i: mo.motes(mo.dimflick(lit(f, x, y, 950, .42), t, .16), t, 40, a=.35))
sw_h = lambda b, t, p: mo.sway(b, t, [(2150, 420, 520, 420, 12, 1.9), (1500, 380, 400, 300, 9, 2.2)])
sw_r = lambda b, t, p: mo.sway(b, t, [(1470, 680, 130, 260, 18, 2.3)])

# 1 bahar: Ammi darwaza khatkhata rahi hain
shot(0, "house", (1080, 960, 1250), (1010, 985, 1010), [C("ammisleep", 868, 1128, 262, light=OUT, off=.3)], g=(1.05, .92, .85), fx=dict(shake=[.08, .28, .48], amp=9, fogb=.25, fog=.25), pre=sw_h, post=p_out, split=False)
shot(1.0, "house", (1060, 960, 900), (1040, 950, 820), [B_("ammi", (985, 960), 1100, (1080, 1190), light=OUT, sad=.55, tilt=(-1.5, 2), nerv=.7)], g=(.75, .66, .6), blur=8, pre=sw_h, post=p_out, split=False)
# 2 andar: Hamza darwaze ki taraf
shot(3.4, "room", (1500, 860, 1750), (1760, 850, 1560), [C("hwalk", (1330, 1690), 1345, 800, light=IN)], g=(.8, .86, .95), pre=sw_r, post=p_in(1000, 300), split=False)
shot(4.3, "room", (1900, 760, 1300), (1960, 760, 1200), [B_("hamza", (880, 900), 1100, (1150, 1230), light=IN, tilt=(1, -2), look=((.1, 0), (.75, 0)), sad=.35)], g=(.6, .62, .7), blur=7, post=p_in(900, 330), split=False)
# 3 Dadi andhere se nikalti hai
shot(5.65, "room", (1000, 860, 1700), (1050, 860, 1560), [C("dwalk", (420, 860), 1330, 690, light=(.5, .58, .66)), B_("hscared", (1480, 1440), 1130, 1230, light=(.42, .5, .62), fl=False, breathe=1.)], g=(.62, .68, .78), blur=2, post=p_in(760, 330), split=False)
shot(6.9, "room", (900, 800, 1300), (860, 800, 1160), [B_("dwhisper", (930, 960), 1080, (1090, 1240), light=IN, tilt=(-1, 2.5))], g=(.5, .54, .62), blur=8, post=p_in(880, 320), split=False)
# 4 asal Ammi
shot(9.62, "house", (1060, 960, 860), (1040, 950, 760), [B_("ammi", (940, 965), 1130, (1190, 1330), light=OUT, sad=1., tilt=(2.5, -1.5), nerv=.9)], g=(.7, .62, .58), blur=9, pre=sw_h, post=p_out, split=False)


def dadi_eyes(f, t, p, i):
    s = lerp(720, 800, ss(0, 1, p)) / 1365
    f = p_in(1200, 330)(f, t, p, i)
    for ex in (302, 411):
        x, y = 470 + (ex - 358) * s, 930 - 1155 * s
        a = ss(.45, .9, p)
        f = glow(f, x, y, 15, (30, 20, 235), .9 * a)
        f = glow(f, x, y, 4, (190, 180, 255), 1.2 * a)
    return f


# 5 Hamza sunta hai, Dadi peeche saakit
shot(11.5, "room", (900, 830, 1500), (880, 820, 1340), [B_("dadi", 470, 930, (720, 800), light=(.30, .34, .40), free=True, blank=1, look=((0, 0), (0, 0))), B_("hscared", (1290, 1240), 1110, (1180, 1300), light=IN, nerv=1., breathe=1.6)], g=(.42, .46, .54), blur=6, post=dadi_eyes, split=False)
shot(13.5, "room", (1960, 760, 1200), (1900, 760, 1060), [B_("hscared", (980, 940), 1110, (1420, 1640), light=(.52, .66, .84), breathe=2., look=((.5, 0), (-.9, .1)))], g=(.45, .48, .56), blur=9, fx=dict(shake=[13.55, 13.78, 14.0], amp=11), post=p_in(860, 330), split=False)
LO = 14.95
# 6 Dadi -> bhoot


def p_morph(f, t, p, i):
    return under(mo.motes(lit(f, 960, 330, 850, .25), t, 40, a=.3), .55 * ss(.1, .8, p))


shot(LO, "room", (900, 800, 1300), (880, 790, 1080), [B_("dmorph", 960, 1400, (1400, 1560), light=(.6, .74, .8), mp=(0, 1.0))], g=(.36, .44, .46), blur=8, fx=dict(rumble=1.6), post=p_morph, split=False)
shot(16.35, "room", (880, 780, 1000), (880, 780, 860), [B_("kgrin", (980, 955), (822, 960), (880, 1130), light=(.68, .8, .78), red=(.7, 1.1), tilt=(-1, 1), free=True)], g=(.25, .32, .32), blur=11, fx=dict(rumble=1.2), post=lambda f, t, p, i: under(lit(f, 960, 380, 900, .2), .6), split=False)
shot(19.1, None, (0, 0, 1), split=False)
shot(CUE["s0"], "room", (880, 780, 900), (880, 780, 700), [B_("kleap", 960, (1010, 1500), (900, 1900), light=(.95, 1.05, 1.), red=1.2, free=True)], g=(.2, .28, .26), blur=12, fx=dict(rumble=9), post=lambda f, t, p, i: under(f, .7), split=False, ease=False)


def p_end(f, t, p, i):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    d.text((W / 2, H * .5), "Aap kis ki baat maante?", font=ImageFont.truetype(FONT, 84), fill=(225, 30, 30), anchor="mm")
    return np.array(im)[..., ::-1].astype(np.float32) * ss(0, .25, p) * (.88 + .12 * np.sin(t * 19))


shot(20.3, None, (0, 0, 1), post=p_end, split=False)


def compose(S, j, t, i):
    RIM[0] = ((150, 105, 70), 1) if S["bg"] == "house" else ((40, 95, 150), 1) if t < LO else ((60, 150, 60), -1)
    if LO - .7 < t < LO + .7:
        k = next(q for q, s in enumerate(SH) if s["t"] == LO)
        A = draw(SH[k - 1], min(t, LO), i)
        B = draw(SH[k], max(t, LO), i)
        return hx.lights_out(A, B, (t - LO + .7) / 1.4)
    f = draw(S, t, i)
    d = SCARE[0][0] - t
    if 0 < d < 1.6:
        f = hx.dread(f, d)
    return hx.scare(mo.scare(f, t, SCARE), t - SCARE[0][0], .7)
