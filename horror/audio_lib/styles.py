"""Har line ka lehja. lines.txt ka 5th column style (na ho to auto()).
edge-tts (rate, pitch, volume) + baad ka process (post). Narrator ki asal aawaz badalti nahi, sirf raftaar/sur/qurbat."""
import numpy as np
from . import enhance as E

# naam: (rate %, pitch Hz, volume %, post, extra khamoshi pehle sec)
S = dict(
    normal=(0, 0, 0, None, 0.),            # aam kahani: "ek kahani thi, us ke 2 bache the"
    warm=(-3, -2, 0, None, 0.),            # ghar, pyaar, yaad
    suspense=(-12, -6, -4, "close", .15),  # kuch ajeeb: dheema, neecha, qareeb
    dread=(-18, -10, -8, "dark", .25),     # darr barh raha: aur dheema, halki andheri goonj
    whisper=(-14, -4, -18, "whisper", .2), # chupke se (sirf jab kirdar chhup raha ho)
    reveal=(-8, -8, 0, "dry", .4),         # bara palta: sookha, seedha, aadha beat der se
    panic=(14, 14, 6, "tight", 0.),        # bhaagna/cheekh kar bolna
    scream=(18, 30, 10, "rough", 0.),      # cheekh
    ghost=(-16, -12, 0, "ghost", .2),      # bhoot: neechi tah + lambi goonj + double
    child_ghost=(-10, 40, -6, "ghost_hi", .2),
    flash=(-4, -4, 0, "radio", .1),        # flashback/purani yaad: patli aawaz
)
WORDS = dict(dread=["andhera", "khoon", "chheekh", "laash", "saans", "aawaz aayi", "peeche", "koi tha", "achanak", "darwaza", "kadmon", "saya"],
             suspense=["raat", "akeli", "khamosh", "ajeeb", "dheere", "suna", "dekha", "kyun", "tab hi", "us waqt"])

def auto(text, tension=0.):
    """style ka andaza: tension 0..1 (kahani ka graph) + darawne lafz"""
    t = text.lower()
    if t.strip().endswith("!") and tension > .6: return "panic"
    if tension > .75 or any(w in t for w in WORDS["dread"]): return "dread"
    if tension > .4 or any(w in t for w in WORDS["suspense"]): return "suspense"
    return "normal"

def tts_args(style, base_rate=0, base_pitch=0):
    r, p, v, _, _ = S[style]
    return dict(rate=f"{base_rate + r:+d}%", pitch=f"{base_pitch + p:+d}Hz", volume=f"{v:+d}%")

def pre_pause(style): return S[style][4]

def post(x, style, sr=48000):
    k = S[style][3]
    if k is None: return E.voice(x, sr)
    if k == "close": return E.voice(E.shelf(x, sr, 180, 2.5), sr, presence=2.)          # qareeb: neeche ka bhaari pan
    if k == "dark": return E.reverb(E.voice(E.lowpass(x, sr, 6500), sr), sr, 1.6, .16, 2500)
    if k == "whisper": return E.voice(E.highpass(x, sr, 260), sr, presence=4.) * .8
    if k == "dry": return E.voice(x, sr, presence=3.)
    if k == "tight": return E.voice(E.highpass(x, sr, 120), sr, presence=3., comp=5.)
    if k == "rough": return E.voice(E.roughness(x, sr, 70, .35), sr, comp=6.)
    if k == "ghost": return E.ghost(x, sr)
    if k == "ghost_hi": return E.ghost(x, sr, down=1.25)
    if k == "radio": return E.voice(E.lowpass(E.highpass(x, sr, 400), sr, 3200), sr)
    return x
