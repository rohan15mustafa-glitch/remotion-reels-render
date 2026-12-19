# 30 sec test ki aawaz. mix30.py (mix.py ke auzaar) is file ko exec karta hai.
from act import TL, VO
DUR = TL["end"]; N = int(DUR * SR); t = np.arange(N) / SR
Lc, Rc, VOX = np.zeros(N), np.zeros(N), np.zeros(N)


def add(x, at, g=1., pan=0., vo=False):
    i = int(at * SR)
    if i < 0:
        x = x[-i:]; i = 0
    x = x[:max(0, N - i)]
    Lc[i:i + len(x)] += x * g * np.sqrt((1 - pan) / 2) * 1.414
    Rc[i:i + len(x)] += x * g * np.sqrt((1 + pan) / 2) * 1.414
    if vo:
        VOX[i:i + len(x)] += np.abs(x)


S_ = lambda s: np.arange(int(s * SR)) / SR
seg = lambda a, b, f=.4: np.clip(np.minimum((t - a) / f, (b - t) / f), 0, 1)


def whisper(x):
    from scipy.signal import stft, istft
    f, tt, Z = stft(x, SR, nperseg=1024, noverlap=768)
    m = np.apply_along_axis(lambda c: np.convolve(c, np.ones(9) / 9, "same"), 0, np.abs(Z))
    _, y = istft(m * np.exp(2j * np.pi * r.random(m.shape)), SR, nperseg=1024, noverlap=768)
    y = bp(y, 450, 8500)[:len(x)]
    return np.pad(y, (0, len(x) - len(y))) / (np.sqrt((y ** 2).mean()) + 1e-9)


def voice(k, lo=70, pres=.32, br=0., room=.06, size=.5, lv=.15):
    """EQ + compressor + saans + kamre ki goonj"""
    x = load(f"vo/{k}.mp3")
    x = bp(x, lo)
    x = x + pres * bp(x, 2300, 6500) + .22 * bp(x, 90, 210)
    e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, "same")) + 1e-4
    x = x * (e / .1) ** -.38
    if br:
        x = x * (1 - br * .6) + whisper(x) * np.sqrt((x ** 2).mean()) * br
    x /= np.sqrt((x[np.abs(x) > .02] ** 2).mean()) / lv
    return rev(x, size, room)


add(voice("n1", room=.08, size=.8), VO["n1"], 1, 0, True)
add(voice("n2", room=.08, size=.8), VO["n2"], 1, 0, True)
add(voice("d1", 90, .4, .85, .14, .6, .16), VO["d1"], 1, -.06, True)
add(voice("h1", 80, .4, .45, .14, .6), VO["h1"], 1, .08, True)
add(voice("n3", 70, .4, .3, .18, 1.3, .14), VO["n3"], 1, 0, True)


def thunder(s=4.5, near=1.):
    q = S_(s)
    y = bp(nz(s)[:len(q)], 28, 130) * np.exp(-q * 1.1) * (1 + .7 * np.sin(q * 9 + np.sin(q * 3) * 3))
    c = bp(nz(s)[:len(q)], 500, 7000) * (np.exp(-q * 9) + .4 * np.exp(-np.abs(q - .22) * 22) + .3 * np.exp(-np.abs(q - .48) * 16))
    return rev(nrm(y) + near * .55 * nrm(c), 2.2, .35, 3000)


def crack(s=.16):
    q = S_(s); y = np.zeros(len(q))
    for _ in range(9):
        i = int(r.uniform(0, .09) * SR); m = min(len(q) - i, 700)
        y[i:i + m] += bp(r.normal(size=m), 900, 7500) * np.exp(-np.arange(m) / 90) * r.uniform(.3, 1)
    return rev(nrm(y), .8, .3)


def scrape(s):
    q = S_(s)
    return nrm(bp(nz(s)[:len(q)], 1600, 6800) * (.4 + .6 * (np.sin(2 * np.pi * 23 * q + 3 * np.sin(q * 5)) > .2)) * np.sin(np.pi * q / s) ** .7)


# barish: bahar khuli, andar band khirki ke peeche
w1, w2 = bp(r.normal(size=N), 900, 9000), bp(r.normal(size=N), 120, 700)
out, ins = seg(-1, TL["s2"], .25), np.maximum.reduce([seg(TL["s2"], TL["s7"] - .25, .3), seg(TL["s8"], DUR + 1, .5)])
for c, sh in ((Lc, 0), (Rc, 5200)):
    c += nrm(np.roll(w1, sh)) * (.15 * out + .012 * ins) + nrm(np.roll(w2, sh)) * (.10 * out + .05 * ins)
for _ in range(70):                                  # chhat se tapakti boondein
    u = r.uniform(0, TL["s7"] - .5); q = S_(.05)
    add(np.sin(2 * np.pi * (r.uniform(900, 2100) * q + 9000 * q * q)) * np.exp(-q * 90), u, .02, r.uniform(-.9, .9))
# bijli
add(thunder(3.5, .15), 2.35, .22, .5); add(thunder(5, 1.2), 4.2, .62, -.2); add(thunder(4, .6), 5.6, .42, .3); add(thunder(4, .3), 8.45, .28, .4); add(thunder(3.5, .1), 14.5, .14, .5); add(thunder(3.5, .2), 19.2, .2, -.5); add(thunder(3, .05), 28.5, .12)
HB, HIT, BIG = fx("impact/single-heart-beat.mp3"), fx("impact/hard-horror-hit.mp3"), fx("impact/big-cinematic-impact.mp3")
BASS, SW, RISE = fx("impact/short-bass-hit.mp3"), fx("suspense/suspense-swell.mp3"), fx("riser/drama-riser.mp3")
add(BASS, 4.12, .6); add(SW[:int(3 * SR)], 4.1, .15)
q, per = TL["s3"] + .2, .92                          # dhadkan tez hoti jati hai
while q < TL["s6"] + 2.2:
    if not TL["s4"] - .1 < q < TL["s4"] + .1:
        add(HB, q, .32 if q < TL["s4"] else .2 if q < TL["s5"] else .3)
    q += per; per = max(.5, per * .975)
add(scrape(1.0), TL["s3"] + .95, .07, .35); add(scrape(.9), TL["s3"] + 2.25, .08, .2)
for j in (1.05, 1.27, 1.49, 1.71):
    add(crack(.1), TL["s3"] + j, .13, .3)
add(breath(1.1, .9, .2), TL["s4"] + .05, .09, -.2); add(breath(.8, 1.2, .1), VO["d1"] + 2.7, .08, -.2)
for j in range(6):
    add(breath(.42, 1.35, .1), TL["s5"] + .12 + j * .5, .05 + .012 * j, .2)
add(BASS, TL["s6"] + .62, .5); add(breath(2., .55, .8), TL["s6"] + .9, .13)
add(crack(), TL["s6"] + 2.34, .6, .1); add(crack(.2), TL["s6"] + 2.66, .85, -.1); add(crack(.12), TL["s6"] + 3.2, .6)
x = RISE[:int(2.4 * SR)]; add(x * np.linspace(0, 1, len(x)) ** 2, TL["s7"] - .1 - len(x) / SR, .3)
A_ = TL["s7"]                                        # hamla
add(HIT, A_ - .02, 1.); add(BIG, A_, .6); add(HIT, A_ + .6, .8)
q = S_(1.75); sc = np.zeros(len(q))
for f0, g in ((310, 1.), (467, .7), (733, .5), (1170, .35)):
    ph = 2 * np.pi * np.cumsum(f0 * (1 + .5 * np.exp(-q * 5) + .05 * np.sin(2 * np.pi * 31 * q) + .1 * q)) / SR
    sc += g * np.sign(np.sin(ph)) * (.6 + .4 * np.sin(2 * np.pi * 57 * q))
sc = nrm(bp(sc + 1.6 * r.normal(size=len(q)), 260, 6500)) * np.minimum(1, q / .03) * np.minimum(1, (1.75 - q) / .02)
add(sc, A_, .6, -.25); add(np.roll(sc, 300), A_, .54, .25)
add(nrm(bp(nz(.3), 300, 4000)) * np.hanning(int(.3 * SR)), TL["s8"] + .2, .34); add(breath(.5, 1.5, .1), TL["s8"] + .45, .16)
for j in range(3):
    add(breath(.5, 1.2, .1), TL["s8"] + 1.1 + j * .85, .045)
add(BASS, TL["s8"] + 1.95, .42); add(HB, TL["s8"] + 3.0, .4)
# drone aur music
dr = (np.sin(2 * np.pi * 46 * t) + .7 * np.sin(2 * np.pi * 49.2 * t + .4) + .35 * np.sin(2 * np.pi * 69 * t)) / 2
dg = .07 * seg(0, 4.0) + .1 * seg(TL["s2"], TL["s6"] + .6, .6) + .15 * seg(TL["s6"] + .6, TL["s7"] - .35, .3) + .1 * seg(TL["s8"] + .6, DUR, .6)
Lc += dr * dg; Rc += dr * dg
du = np.interp(np.arange(N), np.arange(len(VOX[::480])) * 480, 1 - .55 * np.clip(np.convolve(VOX[::480], np.ones(40) / 40, "same") / .05, 0, 1))


def mus(f, a, b, g, st=0., fi=.8, fo=.5):
    x = load(P + "music/mixkit/" + f + ".mp3")[int(st * SR):]
    x = x[:int((b - a) * SR)].copy(); x /= np.sqrt((x ** 2).mean()) / .12
    k, o = int(fi * SR), int(fo * SR)
    x[:k] *= np.linspace(0, 1, k); x[-o:] *= np.linspace(1, 0, o)
    s = int(a * SR); x = x[:N - s] * g * du[s:s + len(x)][:N - s]
    Lc[s:s + len(x)] += x; Rc[s:s + len(x)] += x


mus("mystery-echoes", .2, TL["s3"], .4); mus("horror-piano", TL["s3"], TL["s6"] + .5, .42); mus("mystery-echoes", TL["s8"] + .4, DUR, .34, 8.)
gate = 1 - seg(TL["s7"] - .3, TL["s7"] - .01, .02) - seg(TL["blk"], TL["s8"] + .12, .015)         # hamle se pehle aur baad mukammal khamoshi
m = np.stack([Lc, Rc], 1) * gate.clip(0, 1)[:, None]
m = np.tanh(m * 1.25); m[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))[:, None]; m *= .9 / np.abs(m).max()
raw = m.astype(np.float32).tobytes(); IN = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-"]
e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *IN, "-af", "ebur128", "-f", "null", "-"], input=raw, capture_output=True).stderr.decode()
I = float(e[e.rindex("I:") + 2:].split()[0])          # ek hi gain: khamoshi khamosh, hamla sab se ooncha
subprocess.run(["ffmpeg", "-y", "-v", "error", *IN, "-af", f"volume={-15.5 - I}dB,alimiter=limit=0.87:attack=2:release=60:level=0", "-ar", "48000", "-c:a", "pcm_s16le", "mix30.wav"], input=raw, check=True)
print("asal loudness", I)
g = np.abs(m).max(1)
print("mix ok", DUR, "khamoshi:", round(float(g[int((A_ - .25) * SR):int((A_ - .05) * SR)].max()), 4))
