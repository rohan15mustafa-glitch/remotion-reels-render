"""v1208 edit plan (RAW timeline par likha) -> cut timeline par remap -> src/v1208Plan.json"""
import json
from pathlib import Path
from v1208_lines import LINES

keep = json.loads(Path("analysis/v1208.keep.json").read_text())


def remap(t):
    off = 0.0
    for a, b in keep:
        if t < a:
            return off
        if t <= b:
            return off + t - a
        off += b - a
    return off


def story(set_, actors=None, props=None, label=None, color=None, **kw):
    d = {"type": "story", "spec": {"set": set_, "actors": actors or [], "props": props or [], **kw}}
    if label:
        d["spec"]["label"] = label
    if color:
        d["spec"]["labelColor"] = color
    return d


def astro(kind, label=None, color=None, **kw):
    d = {"type": "astro", "spec": {"kind": kind, **kw}}
    if label:
        d["spec"]["label"] = label
    if color:
        d["spec"]["labelColor"] = color
    return d


def doc(kind, **kw):
    return {"type": "doc", "kind": kind, "props": kw}


RED, GREEN, BLUE, MAR, DARK = "#C0392B", "#1E8A3C", "#1D4ED8", "#7A2632", "#14532D"
A = lambda **k: k  # actor helper

# (raw start, raw end, cutaway, extra)
CUTS = [
    # ---- HOOK ----
    (1.09, 6.59, story("roof", [A(x0=200, x1=520, to=0.45, action="walk", after="lookup", expr="curious", s=0.75)], [{"kind": "moon", "x": 900, "y": 190, "s": 0.9}], "RAAT 9:12", "#2F5D8C"), {}),
    (8.74, 11.55, astro("moonstop", "CHAAND RUK GAYA!", RED), {}),
    (16.39, 19.04, doc("versus", left={"title": "MINUTE ✗", "sub": "foran nahi", "color": RED}, right={"title": "DIN ✓", "sub": "kai din lagenge", "color": GREEN}), {}),
    (19.17, 22.49, astro("seasky", "FILMON JAISA? NAHI", RED, text="FILMON MEIN…"), {}),
    (22.72, 26.0, astro("moonbreak", "AAKHRI 20 MINUTE", MAR), {}),
    (29.73, 31.90, story("lab", [A(x0=360, action="talk", outfit="labcoat", glasses=True, beard=True, s=0.8)], [{"kind": "board", "x": 780, "y": 300, "text": "Chaand gir sakta hai?"}], "SCIENTISTS KEHTE HAIN", DARK, bubble={"text": "Gir sakta hai!", "delay": 8}), {}),
    (34.37, 36.77, story("sea", [], [], "AAP KA SHEHER · AAP KA GHAR", "#2F5D8C"), {}),
    (37.06, 39.84, story("night", [A(x0=520, action="lookup", s=0.5, expr="happy", shirt="#3B7FC4"), A(x0=650, action="lookup", s=0.45, female=True, expr="happy", shirt="#E3A72F")], [{"kind": "moon", "x": 960, "y": 160, "s": 0.8}]), {}),
    (40.42, 43.81, story("street", [A(x0=-100, x1=1400, action="run", expr="shock", s=0.7), A(x0=-300, x1=1250, action="run", expr="shock", s=0.62, female=True, delay=9, shirt="#5FA64A"), A(x0=-500, x1=1100, action="run", expr="shock", s=0.66, outfit="kurta", beard=True, delay=17)], [{"kind": "moon", "x": 640, "y": 120, "s": 1.6}], "BHAAGNE KI JAGAH?", RED, shake=True), {}),
    (48.42, 52.25, astro("approach", "TAKKAR?", RED), {}),
    # ---- ORBIT EXPLAINED ----
    (56.64, 58.78, astro("orbit", "CHAAND HAR WAQT GIR RAHA HAI", BLUE), {}),
    (59.14, 63.42, astro("throw", "GEND SEEDHI PHENKO", BLUE), {}),
    (65.22, 70.14, astro("newton", "ITNE ZOR SE PHENKO…", BLUE, phase=0), {}),
    (70.85, 75.97, astro("newton", "CHAKKAR KAATNE LAGEGI", GREEN, phase=1), {}),
    (77.83, 83.42, astro("orbit", "ZAMEEN KHEENCHTI · CHAAND BHAAGTA", BLUE, phase=0.4), {}),
    (86.53, 90.72, astro("bary", "ZAMEEN BHI HILTI HAI", BLUE), {}),
    (91.46, 100.32, story("classroom", [A(x0=330, action="talk", outfit="labcoat", glasses=True, s=0.85)], [{"kind": "board", "x": 760, "y": 300, "text": "Zameen + Chaand"}]), {"lower": {"name": "Dr. Tony Cook", "role": "Physicist · Aberystwyth University", "year": "BBC Science Focus"}}),
    (100.87, 108.96, astro("seesaw", "JHOOLE KI MISAAL", "#C46A2B"), {}),
    (109.31, 112.73, doc("bigstat", value=81, suffix="x", label="Zameen chaand se bhaari")),
    (113.15, 118.97, astro("bary", "BALANCE POINT ZAMEEN KE ANDAR", BLUE), {}),
    (124.42, 127.65, astro("away", "DOOR JA RAHA HAI!", RED), {}),
    (128.10, 132.41, doc("timeline", title="APOLLO MISSIONS", items=[{"year": "1969", "label": "Apollo 11"}, {"year": "1971", "label": "Apollo 14"}, {"year": "1971", "label": "Apollo 15"}], active=0), {}),
    (132.77, 138.53, story("moon", [A(x0=150, x1=760, action="walk", outfit="astronaut", s=0.7, speed=0.7, hold={"box": True})], [], "100 CHHOTE SHEESHE", "#2F5D8C"), {}),
    (145.41, 151.90, astro("laser", "LASER SE FAASLA NAAPNA", DARK), {}),
    (152.16, 157.98, doc("bigstat", value=4, suffix=" cm / saal", label="Chaand door khisakta hai (NASA)", color=MAR), {}),
    (158.18, 160.80, doc("versus", left={"title": "CHAAND", "sub": "~4 cm / saal", "color": "#2F5D8C"}, right={"title": "NAKHUN", "sub": "~4 cm / saal", "color": "#C46A2B"}), {}),
    (161.89, 169.37, astro("tide", "TIDES · DIN MEIN 2 BAAR", "#2F5D8C"), {}),
    (169.63, 175.87, astro("bulge", "PAANI CHAAND KO AAGE DHAKELTA HAI", GREEN), {}),
    (178.18, 181.66, story("room", [A(x0=420, action="think", s=0.8, expr="curious")], [{"kind": "moon", "x": 860, "y": 240, "s": 0.8}], None, None, bubble={"text": "Bas dhakka de do!", "delay": 10}), {}),
    (182.24, 189.40, story("office", [A(x0=520, action="type", s=0.8, glasses=True, beard=True, outfit="casual", shirt="#2F5D8C", y=560)], [{"kind": "laptop", "x": 700, "y": 470, "s": 1.2}], "COMPUTER SIMULATION", "#2B2F3A"), {"lower": {"name": "Rhett Allain", "role": "Physicist · WIRED", "year": ""}}),
    (189.45, 195.68, astro("ellipse", "NATEEJA: CHAAND GIRA NAHI", RED), {}),
    (196.03, 204.57, astro("ellipse", "QAREEB AATE HI TEZ", "#C46A2B"), {}),
    (209.28, 212.54, doc("bigstat", value=0, suffix=" km/sec", label="Aage bhaagne wali raftaar = khatam", color=RED), {}),
    (213.44, 217.69, astro("moonstop", "MAAN LO… CHAAND RUK JAYE", MAR), {}),
    (220.48, 223.84, doc("bigstat", value=5, suffix=" DIN", label="Chaand ko girne mein", color=MAR), {}),
    (224.13, 228.80, doc("bigstat", value=384000, suffix=" km", label="Chaand ka faasla", color="#2F5D8C"), {}),
    (232.42, 234.88, astro("ant", "CHYUNTI KI CHAAL", "#C46A2B"), {}),
    (235.07, 237.18, story("night", [], [{"kind": "clock", "x": 640, "y": 380, "s": 2}], "5 DIN KA COUNTDOWN", RED), {}),
    (240.03, 244.09, astro("tide", "TIDES TEZI SE BADHTE HAIN", RED), {}),
    (244.48, 251.29, doc("bar", title="Tides ki taaqat (Dr. Tony Cook)", bars=[{"label": "Aaj", "value": 1, "color": "#2F5D8C"}, {"label": "Aadha faasla", "value": 8, "color": RED}], unit="x"), {}),
    (251.46, 255.93, doc("timeline", title="CHAAND KA SAFAR", items=[{"year": "Din 1", "label": "Ruka"}, {"year": "Din 4", "label": "Aadha raasta"}, {"year": "Din 5", "label": "Zameen"}], active=1), {}),
    (256.48, 262.78, story("street", [A(x0=1300, x1=-150, action="run", facing=-1, expr="shock", s=0.7), A(x0=1500, x1=-50, action="run", facing=-1, expr="shock", s=0.6, female=True, delay=7, shirt="#5FA64A")], [], "SAILAAB · TSUNAMI", RED, water=[760, 600]), {}),
    (264.42, 270.72, story("street", [A(x0=640, action="stand", s=0.8, expr="curious")], [], "ZAMEEN BHI UPAR NEECHE HOTI HAI", BLUE, shake=True), {}),
    (272.29, 278.60, astro("volcano", "ZALZALE · JWALAMUKHI", RED), {}),
    (281.89, 286.37, astro("seasky", "FILM: MOONFALL (2022)", "#2B2F3A", text="PAANI AASMAAN KI TARAF?"), {}),
    (290.56, 293.80, astro("tide", "TSUNAMI HAAN · UDNA NAHI", "#2F5D8C"), {}),
    (296.64, 308.89, astro("tug", "RASSA-KASHI", "#C46A2B"), {"lower": {"name": "Rhett Allain", "role": "Physicist · WIRED", "year": ""}}),
    # ---- REAL RISK: NASA ----
    (312.13, 316.09, doc("quote", text="NASA: chaand ke orbit ki qudrati jhool 2030s mein tides badhayegi", highlight=["jhool", "2030s", "tides"], source="BBC Science Focus"), {}),
    (316.19, 324.35, astro("wobble", "18.6 SAAL KI JHOOL", "#C46A2B"), {}),
    (324.64, 330.05, story("sea", [A(x0=1300, x1=-100, action="run", facing=-1, s=0.55, expr="shock", y=520), A(x0=1500, x1=50, action="run", facing=-1, s=0.5, female=True, delay=8, expr="shock", y=520, shirt="#5FA64A")], [], "SAAHILI ILAQON MEIN SAILAAB", RED, water=[700, 470]), {}),
    (330.50, 336.03, story("office", [A(x0=380, action="type", s=0.75, outfit="labcoat", y=560), A(x0=820, action="point", s=0.75, outfit="labcoat", female=True, facing=-1)], [{"kind": "laptop", "x": 560, "y": 470, "s": 1.1}], "NASA SEA LEVEL CHANGE TEAM", DARK), {}),
    (339.78, 344.19, story("sea", [], [], "FLOODS AAM HO JAYENGE", RED, water=[640, 440]), {}),
    (344.39, 351.58, story("room", [A(x0=380, action="sad", s=0.8, expr="sad")], [{"kind": "clock", "x": 820, "y": 300, "s": 1.3}], "KAI DIN YA HAFTE", MAR, water=[700, 610]), {}),
    (352.23, 360.03, story("street", [A(x0=200, x1=900, action="walk", s=0.75, expr="sad", speed=0.6)], [], "SADKEIN · GHAR · KAROBAR", RED, water=[640, 600], follow=False), {}),
    (360.29, 368.00, story("street", [A(x0=640, action="sad", outfit="kurta", beard=True, s=0.8, expr="sad")], [], "CHHOTE KAROBAR SAB SE ZYADA", MAR, water=[640, 610]), {}),
    (376.45, 383.97, story("sea", [], [], "KAMZOR NIKASI · DHANSTI ZAMEEN", RED, water=[600, 430]), {}),
    (386.50, 391.97, astro("wobble", "QUDRATI CYCLE · HAR 18.6 SAAL", GREEN), {}),
    (392.51, 396.06, astro("tide", "TIDES PAR ASAR", "#2F5D8C"), {}),
    (400.48, 407.61, doc("versus", left={"title": "JHOOL", "sub": "chaand ki · purani, qudrati", "color": "#2F5D8C"}, right={"title": "SEA LEVEL", "sub": "badhta samandar · asal khatra", "color": RED}), {}),
    (408.58, 410.69, doc("chapter", num="", title="2030 KA DAUR AHEM HAI"), {}),
    (416.07, 425.00, story("sea", [A(x0=200, x1=900, action="walk", s=0.55, expr="sad", speed=0.6, y=520)], [], "HIGH TIDE FLOODS ↑ (2030s)", RED, water=[620, 440]), {}),
    (429.57, 434.43, astro("orbit", "NA RUKTA HAI · NA GIRTA HAI", GREEN), {}),
    (441.03, 447.77, story("street", [A(x0=500, action="shock", s=0.75, expr="shock"), A(x0=780, action="sad", s=0.65, female=True, expr="sad", shirt="#5FA64A", facing=-1)], [], "INSANI ABADI KE LIYE MASLA", RED, water=[700, 590]), {}),
    (449.92, 453.12, story("sea", [A(x0=640, action="think", s=0.7, expr="curious", y=480)], [{"kind": "question", "x": 820, "y": 260, "s": 1}], "KYA HUM TAYYAR HAIN?", BLUE), {}),
    (453.54, 459.65, story("lab", [A(x0=380, action="talk", outfit="labcoat", glasses=True, s=0.8)], [{"kind": "board", "x": 760, "y": 300, "text": "TAYYARI ABHI SE"}], "NASA SCIENTISTS", DARK), {}),
    (464.29, 472.03, story("sea", [A(x0=300, action="point", outfit="uniform", s=0.7, y=500), A(x0=900, action="cheer", outfit="casual", s=0.65, y=500, facing=-1, expr="happy")], [{"kind": "warning", "x": 640, "y": 250, "s": 0.9}], "HIFAZATI QADAM ABHI SE", GREEN), {}),
    (473.09, 479.65, story("office", [A(x0=520, action="type", s=0.8, outfit="labcoat", y=560)], [{"kind": "laptop", "x": 700, "y": 470, "s": 1.2}], "KYA SCIENCE MADAD KAR SAKTI HAI?", BLUE), {}),
    (488.42, 495.93, story("street", [A(x0=500, action="point", outfit="uniform", s=0.75)], [], "BEHTAR DRAINAGE", GREEN, water=[600, 760]), {}),
    (500.39, 503.97, story("stage", [A(x0=440, action="talk", outfit="suit", s=0.75), A(x0=860, action="talk", outfit="labcoat", s=0.75, facing=-1, glasses=True)], [{"kind": "mic", "x": 640, "y": 470, "s": 0.8}], "SCIENTISTS + HUKOOMATEIN", "#2B2F3A"), {}),
    (504.45, 511.58, story("room", [A(x0=380, action="read", s=0.8, female=True, shirt="#7A2632"), A(x0=760, action="write", s=0.7, facing=-1)], [{"kind": "paper", "x": 1040, "y": 300, "s": 0.8, "text": "EMERGENCY PLAN"}], "DOCUMENTS · EMERGENCY PLAN", GREEN), {}),
    (514.08, 519.87, astro("orbit", "CHAAND NAHI GIR RAHA ✓", GREEN), {}),
    (523.75, 532.54, doc("versus", left={"title": "CHAAND", "sub": "na naya · na khatarnak", "color": "#2F5D8C"}, right={"title": "SAMANDAR", "sub": "climate change · asal masla", "color": RED}), {}),
    (539.01, 549.92, story("office", [A(x0=380, action="type", s=0.75, outfit="labcoat", y=560), A(x0=840, action="point", s=0.75, facing=-1, outfit="suit")], [{"kind": "laptop", "x": 560, "y": 470, "s": 1.1}], "DATA + MODELS = BEHTAR FAISLE", DARK), {}),
    (568.32, 575.45, doc("chapter", num="", title="2030 DOOR NAHI HAI"), {}),
    (578.21, 583.52, astro("orbit", "CHAAND NAHI · SAMANDAR BADAL RAHE HAIN", "#2F5D8C"), {}),
    (593.09, 599.10, story("room", [A(x0=560, action="think", s=0.8, expr="curious")], [{"kind": "bulb", "x": 820, "y": 220, "s": 0.9}], "AB FAISLA HAMARA HAI", BLUE), {}),
    (605.01, 607.36, story("room", [A(x0=420, action="write", s=0.8), A(x0=800, action="read", s=0.7, female=True, facing=-1, shirt="#7A2632")], [{"kind": "paper", "x": 1080, "y": 300, "s": 0.7, "text": "SAFETY PLAN"}], "SAFETY PLAN", GREEN), {}),
    (618.27, 623.42, story("street", [A(x0=560, x1=1500, action="walk", s=0.8, expr="happy")], [], "ABHI QADAM UTHAYEIN", GREEN, follow=True), {}),
    (627.65, 631.55, astro("orbit", "CHAAND EARTH PAR NAHI GIR RAHA ✓", GREEN), {}),
]

POPS = [
    (0.32, 1.0, "SOCHO…"),
    (14.59, 1.6, "BOHAT AJEEB"),
    (32.58, 1.8, "APNE BAARE MEIN SOCHO"),
    (44.58, 1.6, "BUNKER?"),
    (46.40, 1.6, "ASAL SAWAL"),
    (83.65, 1.8, "ORBIT"),
    (121.89, 2.2, "ASAL KAHANI"),
    (176.13, 1.6, "GIRAYEIN KAISE?"),
    (217.92, 2.2, "FORAN? BILKUL NAHI"),
    (237.70, 2.0, "ABHI RUKO…"),
    (286.66, 3.4, "KYA AISA HOGA? NAHI ✗"),
    (308.99, 3.0, "ASLI KHATRA"),
    (368.99, 2.6, "NAYA NORMAL"),
    (384.16, 2.2, "CHAAND RUK RAHA HAI? NAHI"),
    (425.05, 4.2, "LUNAR WOBBLE = GRAVITY"),
    (480.39, 3.2, "JAANNA KAAFI NAHI · AMAL ZAROORI"),
    (536.71, 2.0, "ABHI SE TAYYARI"),
    (632.48, 3.0, "SHARE KAREIN"),
]

# (raw time, file, vol) — sirf matlab wali jagah, kam
SFX = [
    (10.24, "impact/deep-heartbeat-impact", 0.55),
    (14.2, "riser/mysterious-riser-brass", 0.35),
    (22.72, "impact/big-cinematic-impact", 0.45),
    (48.42, "suspense/suspense-swell", 0.35),
    (184.0, "typing/laptop-typing", 0.35),
    (213.44, "impact/deep-heartbeat-impact", 0.5),
    (288.10, "wrong/wrong-bass-buzzer", 0.35),
    (305.63, "correct/correct-answer-tone", 0.35),
    (308.99, "impact/short-bass-hit", 0.45),
    (385.86, "wrong/wrong-bass-buzzer", 0.3),
    (428.87, "wrong/wrong-bass-buzzer", 0.3),
    (500.6, "camera/reporters-camera-flashes", 0.25),
    (514.08, "correct/correct-answer-tone", 0.35),
    (629.86, "correct/confirmation-tone", 0.3),
]

# mood-matched music sections (raw start)
MUSIC = [
    (0.0, "music/mixkit/dark-vampires-in-the-city.mp3"),  # hook: suspense
    (52.71, "music/mixkit/documentary-discover.mp3"),  # orbit samjhana: curiosity
    (213.44, "music/mixkit/dark-unforgiven.mp3"),  # chaand ruk gaya: tension
    (308.99, "music/mixkit/mystery-echoes.mp3"),  # NASA asli khatra: serious
    (473.09, "music/mixkit/dreamy-feedback-dreams.mp3"),  # tayyari / umeed
]

cuts = []
for row in CUTS:
    a, b, c = row[:3]; extra = row[3] if len(row) > 3 else {}
    s, e = remap(a), remap(b)
    cap = 5.2 if extra.get("lower") else 4.2
    cuts.append({"atSec": round(s, 3), "durSec": round(min(e - s, cap), 3), **c, **extra})


def overlaps(t, d):
    return any(x["atSec"] - 0.2 < t + d and t < x["atSec"] + x["durSec"] + 0.2 for x in cuts)


pops = []
for a, d, text in POPS:
    s = remap(a)
    inside = any(x["atSec"] - 0.1 <= s < x["atSec"] + x["durSec"] + 0.1 for x in cuts)
    nxt = min([x["atSec"] for x in cuts if x["atSec"] > s] + [9999])
    d2 = min(d, nxt - 0.15 - s)
    if not inside and d2 >= 0.8:
        pops.append({"atSec": round(s, 3), "durSec": round(d2, 2), "text": text})
    else:
        print("pop skip:", text.encode("ascii", "replace"))
starts = [remap(a) for a, b, t in LINES]
punch = []
for s in starts[1:]:
    if not punch or s - punch[-1] >= 5:
        punch.append(round(s, 3))
sfx = [{"atSec": round(remap(t), 3), "file": f, "vol": v} for t, f, v in SFX]
music = [{"atSec": round(remap(t), 3), "file": f} for t, f in MUSIC]
Path("src/v1208Plan.json").write_text(json.dumps({"cuts": cuts, "pops": pops, "punchIns": punch, "sfx": sfx, "music": music}, indent=1, ensure_ascii=False), encoding="utf-8")
tot = sum(c["durSec"] for c in cuts)
print(len(cuts), "cutaways,", len(pops), "pops; b-roll", round(tot, 1), "s of", round(sum(b - a for a, b in keep), 1))
