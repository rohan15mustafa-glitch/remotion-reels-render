"""Edit plan (purane part1-full timeline par likha) -> naye tight cut par remap -> src/part1Tight.json"""

import json
from pathlib import Path

keep = json.loads(Path("analysis/part1-tight.keep.json").read_text())


def remap(t: float) -> float:
    off = 0.0
    for a, b in keep:
        if t < a:
            return off
        if t <= b:
            return off + t - a
        off += b - a
    return off


# (start, end, kind, extra)
BROLL = [
    (14.7, 20.4, "grid", {"title": "SIMULATION?", "sub": "Advanced computer ke andar duniya"}),
    (22.5, 28.6, "planet", {"title": "SAB KUCH EK SYSTEM?", "sub": "Sitare · Zameen · Waqt"}),
    (51.6, 58.5, "game", {"title": "DIGITAL DUNIYA", "sub": "Video game ke characters"}),
    (81.0, 87.5, "grid", {"title": "ADVANCED CIVILIZATION", "sub": "Poori duniya ka detailed model"}),
    (103.5, 111.5, "paper", {"title": "Are You Living in a Computer Simulation?", "sub": "Nick Bostrom", "year": "2003"}),
    (111.9, 119.6, "three", {"active": 0, "sub": "3 POSSIBILITIES"}),
    (119.8, 127.6, "three", {"active": 1, "sub": "Nuclear war · Catastrophe · AI"}),
    (137.3, 145.7, "three", {"active": 2, "sub": "Simulation chalane mein dilchaspi nahi"}),
    (150.6, 157.5, "three", {"active": 3, "sub": "Realistic simulations + conscious observers"}),
    (157.6, 165.5, "counter", {"value": 1000000000, "title": "Simulated observers", "sub": "Lakhon ya arabon simulations"}),
    (186.8, 191.8, "bits", {"title": "INFORMATION", "sub": "Matter · Energy · Information"}),
    (197.9, 204.5, "bits", {"title": "\"IT FROM BIT\"", "sub": "John Archibald Wheeler"}),
    (228.4, 236.0, "blackhole", {"title": "BLACK HOLES", "sub": "Information hamesha ke liye kho jati hai?"}),
    (245.4, 252.5, "blackhole", {"title": "INFORMATION PARADOX", "sub": "Stephen Hawking"}),
    (257.0, 265.0, "pixels", {"title": "HOLOGRAPHIC PRINCIPLE", "sub": "3D duniya, 2D boundary par encoded?"}),
    (285.0, 296.0, "doubleslit", {"title": "DOUBLE SLIT EXPERIMENT", "sub": "Wave jaisa interference pattern"}),
    (301.9, 309.5, "game", {"title": "SIRF WAHI RENDER JO PLAYER DEKHE?", "sub": ""}),
    (344.9, 352.5, "pixels", {"title": "PLANCK LENGTH", "sub": "Universe ka sab se chhota scale"}),
    (380.0, 389.0, "paper", {"title": "Constraints on the Universe as a Numerical Simulation", "sub": "Beane · Davoudi · Savage", "year": "2012"}),
    (399.4, 407.0, "pixels", {"title": "LATTICE / GRID", "sub": "High energy cosmic rays"}),
    (452.7, 460.5, "counter", {"value": 100000000000, "title": "Galaxies · particles · brains", "sub": "Computing power kitni chahiye?"}),
    (486.0, 494.5, "brain", {"title": "CONSCIOUSNESS", "sub": "Kya simulation ko kuch mehsoos hoga?"}),
    (507.0, 515.0, "brain", {"title": "KHUSHI · DAR · MOHABBAT", "sub": "Feelings ya sirf behaviour?"}),
    (539.5, 546.5, "quote", {"title": "FALSIFIABILITY", "sub": "Kya is hypothesis ko ghalat sabit kiya ja sakta hai?"}),
    (566.5, 570.5, "quote", {"title": "REALITY KYA HAI?", "sub": ""}),
    (583.3, 587.0, "quote", {"title": "HAMEIN NAHI PATA", "sub": "Imandar jawab"}),
    (626.7, 632.7, "planet", {"title": "WO ASAL MEIN HAI KYA?", "sub": ""}),
]

POPS = [
    (11.4, 1.6, "HAQEEQAT?"),
    (33.4, 2.2, "SCIENCE FICTION?"),
    (42.4, 2.4, "SCIENTIFIC WAJAH?"),
    (64.6, 2.2, "CONSCIOUS CHARACTER"),
    (96.2, 2.6, "ANDAR SE BILKUL REAL?"),
    (128.2, 3.0, "NUCLEAR WAR · AI"),
    (168.6, 2.6, "AJEEB SAWAL"),
    (182.0, 2.2, "\"INFORMATION\""),
    (225.3, 2.6, "BLACK HOLES"),
    (265.2, 2.6, "FAKE DUNIYA? NAHI"),
    (296.3, 2.4, "MEASUREMENT"),
    (311.8, 2.4, "OBSERVATION ≠ DEKHNA"),
    (326.0, 2.6, "DECOHERENCE"),
    (356.4, 2.6, "UNIVERSE KA PIXEL?"),
    (371.4, 2.6, "TEST KAISE KAREIN?"),
    (428.5, 1.8, "ZAROORI NAHI"),
    (447.0, 3.0, "COMPUTING POWER"),
    (478.4, 2.6, "SPECULATION"),
    (501.0, 2.0, "KYA USE DARD HOGA?"),
    (519.2, 2.6, "SIMULATED CONSCIOUSNESS"),
    (548.9, 2.6, "CREATORS CONTROL KAREIN?"),
    (591.9, 2.6, "QUANTUM · INFORMATION"),
    (611.7, 2.4, "EK BAAT YAQEENI HAI"),
    (621.2, 3.0, "SAB SE BARA RAAZ"),
]

broll = []
for a, b, kind, extra in BROLL:
    s, e = remap(a), remap(b)
    broll.append({"atSec": round(s, 2), "durSec": round(e - s, 2), "kind": kind, **extra})


def overlaps(t, d):
    return any(x["atSec"] - 0.3 < t + d and t < x["atSec"] + x["durSec"] + 0.3 for x in broll)


pops = []
for a, d, text in POPS:
    s = remap(a)
    if not overlaps(s, d):
        pops.append({"atSec": round(s, 2), "durSec": d, "text": text})

starts = json.loads(Path("analysis/part1-tight.starts.json").read_text())
Path("src/part1Tight.json").write_text(json.dumps({"broll": broll, "pops": pops, "starts": starts}, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(broll), "b-roll,", len(pops), "pops; b-roll seconds:", round(sum(x["durSec"] for x in broll), 1))
