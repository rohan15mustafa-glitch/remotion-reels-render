# Ghungroo DEMO (78.7s): jhalak + daftar. Zero-ghalti usool: koi camera ko nahi bolta (nazar saamne wale par),
# baat aamne saamne (kandhe ke peeche se / ulta shot), bhoot sirf side / peeche se, chehra har line ke jazbe se.
exec(open('shots_common.py', encoding='utf-8').read())
SCARE = [(CUE["s0"], 1.)]
BLK = [(CUE["s0"] + 1.35, CUE["title"])]
NT = (.55, .55, .68)          # raat, neela
NL = (.8, .82, .97)           # raat ki roshni kirdar par
OF = (1., .9, .74)            # daftar ka peela lamp
OFG = (.82, .76, .66)
VPX, VPY = 1330, 720


def flick(per=4., d=.18):
    def q(f, t, p, i):
        u = t % per
        return f * (.35 if u < d and (u * 40) % 2 < 1 else 1.)
    return q


def ring(x=.5, y=.5, r=.45, dark=.25):
    return torch(x, y, r, dark)


def dep(x0, y0, k=1.0):
    """corridor mein kirdar ki unchai uski farsh wali jagah se (vanishing point ki seedh)"""
    return (y0 - VPY) * k


# ================================================================= 0 jhalak (raat, corridor)
# 0.1 "Raat ke do baj kar saat minute the." : corridor, door Simran peeth dikha kar dheere naachti
S_(0, "corridor", P_(1.0, 1330, 860), P_(1.22, 1330, 800),
   [C("simran_peeth", 1330, 905, dep(1330, 905, 1.02), light=NL, sway=3.5, breathe=1.)], g=NT, post=ch_(flick(3.3), ring(.5, .5, .42, .32)), fog=.3, fcol=(80, 80, 95), split=False)
# "Hostel ke lambe corridor..." : Mehak ke kandhe ke peeche se (OTS), Mehak khari (chalti nahi), saans
S_(w_("0.1", "hostel", 0, -.1), "corridor", P_(1.15, 1250, 820), P_(1.32, 1290, 800),
   [C("simran_peeth", 1330, 905, dep(1330, 905, 1.02), light=NL, sway=3.5),
    C("mehak_peeth", 820, 1700, 1500, light=(.55, .56, .66), breathe=1.5)], g=NT, post=ch_(flick(2.7), ring(.45, .5, .45, .3)), fog=.3, fcol=(80, 80, 95), split=False)
# "Chhan. Chhan. Chhan." : farsh par khoon ke paon, har chhan par halka jhatka
BG(w_("0.1", "chhan", 0, -.15), "bloodsteps", P_(1.05), P_(1.3), g=(.8, .8, .92), shake=tuple(w_("0.1", "chhan", k) for k in range(3)), amp=7)
# 0.2 Mehak: "Simran... ruk jao." Mehak ka chehra, nazar corridor ke andar (screen right), camera ko nahi
S_(a_("0.2", -.1), "corridor", P_(1.0, 1500, 760), P_(1.06, 1480, 760),
   [C("mehak", 700, 1600, 1300, light=NL, fear=.9, look=((1.2, -.05), (1.1, -.05)), turn=.9, nerv=.25, tilt=(4, 6))], g=(.42, .42, .54), blur=6, post=ring(.35, .45, .5, .35), split=False)
# "Bhagwan ke liye ruk jao!" : qareeb, aawaz phati, sar aage jhatka
S_(w_("0.2", "bhagwan", 0, -.1), "corridor", P_(1.0, 1500, 760), P_(1.03, 1500, 760),
   [C("mehak", 720, 1700, 1500, light=NL, fear=1., ang=.3, look=((1.2, -.1), (1.2, -.1)), turn=1., nerv=.2, nod=.6)], g=(.38, .38, .5), blur=8, post=ring(.38, .42, .5, .3), split=False)
# 0.3 "Simran ruk gayi." : wapas kandhe ke peeche se, Simran ka naach ek dam ruk jata hai
S_(a_("0.3", -.1), "corridor", P_(1.32, 1300, 800), P_(1.36, 1300, 800),
   [C("simran_peeth", 1330, 905, dep(1330, 905, 1.02), light=NL),
    C("mehak_peeth", 820, 1700, 1500, light=(.55, .56, .66), breathe=2.)], g=NT, post=flick(9.), fog=.3, fcol=(80, 80, 95), split=False)
# "Magar ghungroo nahi ruke." : Mehak ka chehra, aankhen phailti, nazar idhar udhar
S_(w_("0.3", "magar", 0, -.1), "corridor", P_(1.0, 1500, 760), P_(1.08, 1500, 760),
   [C("mehak", 700, 1640, 1380, light=NL, fear=(.6, 1.), look=((1.1, 0), (-.9, .1)), turn=(.9, -.4), nerv=.9, blank=0)], g=(.38, .38, .5), blur=7, post=ring(.33, .45, .5, .3), split=False)
# "Kyunke woh aawaz Simran ke paon se aa hi nahi rahi thi." : door Simran bilkul saakit, camera aahista aage
S_(w_("0.3", "kyunke", 0, -.1), "corridor", P_(1.4, 1330, 820), P_(1.7, 1330, 790),
   [C("simran_peeth", 1330, 905, dep(1330, 905, 1.02), light=(.7, .72, .85))], g=(.48, .48, .6), post=ch_(flick(2.1), ring(.5, .48, .32, .25)), fog=.35, fcol=(80, 80, 95), split=False)
# "Woh Mehak ke bilkul peeche se aa rahi thi." : side se Mehak mud kar dekhti; peeche deewar par lamba jhuka saya barhta
S_(w_("0.3", "woh", 1, -.15), "corridor", P_(1.18, 1180, 820), P_(1.26, 1230, 800),
   [C("sil_gulbadan_chalna", (1760, 1640), 1380, (1100, 1380), al=(.55, .9), fl=True, rot=(0, -5)),
    C("mehak_mudna", 900, 1460, 1060, light=NL, breathe=2.)], g=(.62, .62, .74), post=ch_(flick(1.6, .25), ring(.5, .48, .6, .3)), fog=.3, fcol=(70, 70, 85), split=False)
# JHATKA: Gulbadan side se jhapat'ti (camera ko nahi, Mehak ki taraf)
S_(CUE["s0"], "corridor", P_(1.25, 1180, 820), P_(1.32, 1150, 820),
   [C("mehak_mudna", 900, 1460, 1060, light=NL),
    C("gulbadan_cheekh", (1900, 1450), 1480, (1150, 1320), light=(.75, .75, .85), fl=True)], g=(.42, .42, .55), post=flick(.25, .12), shake=(CUE["s0"],), amp=24, split=False, hard=True, ease=False)
S_(CUE["title"], None, ch=(), post=txt(["GHUNGROO", "PART 1: LAAL DHAAGA"], (60, 60, 210), 150), split=False, hard=True)

# ================================================================= 3 daftar (din, peela lamp)
# Staging: mez deewar se lagi hai; Kamla almari ke paas khari (chhari), Mehak darwaze ki taraf se aati hai.
# Kamla ke shot = Mehak ke kandhe ke peeche se (Mehak ki peeth baayen kinare). Mehak ke shot = Kamla ki peeth daayen kinare.
MB = lambda **o: C("mehak_peeth", 430, 3750, 3550, light=(.52, .48, .42), **o)     # Mehak ki peeth (saamne, baayen)
KB = lambda **o: C("kamla_peeth", 2330, 3750, 3550, light=(.4, .36, .3), **o)     # Kamla ki peeth (saamne, daayen)
KM = lambda **o: C("kamla", 1600, 1700, 1460, light=OF, **{"look": ((-1.1, .05), (-1.1, .05)), "turn": -.85, "nerv": .08, **o})
MM = lambda **o: C("mehak", 1080, 1720, 1420, light=OF, **{"look": ((1.1, .05), (1.1, .05)), "turn": .85, "nerv": .25, **o})
tr("ink", a_("3.1", -.5))
# 3.1 "Warden Kamla Bai chausath saal ki thin." : wide, Kamla almari ke paas khari, Mehak ki peeth saamne
S_(a_("3.1", -.5), "office", P_(1.0, 1344, 756), P_(1.1, 1450, 780),
   [C("kamla_khara", 1720, 1330, 860, light=OF, breathe=1.), C("mehak_peeth", 700, 1640, 1180, light=(.55, .5, .44), breathe=1.)], g=OFG, split=False)
# "Tees saal se is hostel ki warden." : Mehak ke kandhe ke peeche se Kamla (khamosh, ghoorti)
S_(w_("3.1", "tees", 0, -.1), "office", P_(1.0, 1344, 756), P_(1.04, 1360, 756),
   [KM(), MB()], g=(.62, .57, .5), blur=6, split=False)
# "Mai ki garmi thi," : Kamla qareeb, garmi mein bhi thanda chehra
S_(w_("3.1", "mai", 0, -.1), "office", P_(1.0, 1344, 756), P_(1.04, 1344, 756),
   [C("kamla", 1600, 1850, 1700, light=OF, look=((-1.1, .05), (-1.1, .05)), turn=-.85, nerv=.08), MB()], g=(.6, .55, .48), blur=7, split=False)
# "magar un ke paon mein moti oonni jurabein" : jurab wale paon
BG(w_("3.1", "magar", 0, -.1), "kscar", P_(1.05), P_(1.28), g=(.9, .84, .74))
# 3.2 Kamla: "Kamra number nau." : OTS, Kamla bolti (lip-sync), Mehak ko dekh kar
S_(a_("3.2", -.1), "office", P_(1.0, 1344, 756), P_(1.03, 1350, 756), [KM(), MB()], g=(.62, .57, .5), blur=6, split=False)
# "Aur yeh lo." : hatheli par laal dhaaga
BG(w_("3.2", "yeh", 0, -.15), "palm", P_(1.0), P_(1.22), g=(.95, .9, .82))
# 3.3 "Is dhaage ko apne paon mein baandh lo." : OTS, sanjeeda (bhaven neeche)
S_(a_("3.3", -.1), "office", P_(1.0, 1344, 756), P_(1.04, 1344, 756), [KM(ang=.35), MB()], g=(.6, .55, .48), blur=6, split=False)
# "Raat ko ghungroo ki aawaz aaye to ginti karna." : ulta shot, Mehak sunti, fikr
S_(w_("3.3", "raat", 0, -.1), "office", P_(1.0, 1344, 756), P_(1.04, 1344, 756), [MM(sad=.55, fear=.3), KB()], g=(.6, .55, .48), blur=6, split=False)
# "Saat se pehle ruk jaye, to so jaana." : Kamla qareeb, thehra hua, halka sar hilana
S_(w_("3.3", "saat", 0, -.1), "office", P_(1.0, 1344, 756), P_(1.04, 1344, 756),
   [C("kamla", 1600, 1850, 1700, light=OF, look=((-1.1, 0), (-1.1, 0)), turn=-.85, nerv=.05, ang=.45, nod=.3), MB()], g=(.56, .52, .45), blur=7, split=False)
# "Saat ho jayein, to bistar se paon neeche mat latkana." : takhne par girah
BG(w_("3.3", "saat", 1, -.1), "tie", P_(1.05), P_(1.3), g=(.85, .8, .72))
# "Aur jo naachne lage," : Kamla bohat qareeb, aawaz dheemi, aankh nahi jhapakti
S_(w_("3.3", "aur", 0, -.1), "office", P_(1.0, 1344, 740), P_(1.05, 1344, 730),
   [C("kamla", 1500, 2100, 2150, light=(.95, .82, .66), look=((-1.1, 0), (-1.1, 0)), turn=-.7, nerv=0., ang=.65, blank=1), MB()], g=(.48, .44, .38), blur=9, post=ring(.55, .42, .5, .4), split=False)
# "us ka naach kabhi mat rokna." : Mehak ka darr (ulta shot)
S_(w_("3.3", "us", 0, -.1), "office", P_(1.0, 1344, 756), P_(1.04, 1344, 756), [MM(fear=1., look=((1.1, .1), (1.1, .1))), KB()], g=(.52, .48, .42), blur=7, split=False)
# 3.4 Mehak: "Aur aap? Aap ne dhaaga kyun nahi baandha?" : ulta shot, Mehak bolti, sawal wali bhaven
S_(a_("3.4", -.1), "office", P_(1.0, 1344, 756), P_(1.04, 1344, 756), [MM(fear=.3, tilt=(-2, 3)), KB()], g=(.6, .55, .48), blur=6, split=False)
# 3.5 Kamla: "Chausath saal ke boorhe paon kaun dekhega, beta?" : thandi muskurahat dheere aati
S_(a_("3.5", -.1), "office", P_(1.0, 1344, 756), P_(1.04, 1344, 756), [KM(smile=(0., .9)), MB()], g=(.6, .55, .48), blur=6, split=False)
# "Jao." : wide, Mehak mud kar jaane lagti, Kamla khari dekhti rehti
S_(76.0, "office", P_(1.08, 1450, 780), P_(1.0, 1344, 756),
   [C("kamla_khara", 1720, 1330, 860, light=OF), C("mehak_peeth", 700, 1640, 1180, light=(.55, .5, .44))], g=OFG, split=False)


def post_all(f, t):
    return f
