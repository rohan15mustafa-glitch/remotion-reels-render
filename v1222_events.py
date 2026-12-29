"""v1222 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1222_lines import LINES, DROPS as _D
AMBER = "1955 2013 area postrema blood-brain barrier vagus nerve garcia rodents chuha chowkidar countdown warning laar tezab diaphragm parasympathetic retrograde contraction effect brainstem rocket dhakka fauj kaan aant".split()
RED = "zeher ulti matli alarm khatra tezab gadbad bimari hathyar kamzori zeher.".split()
norm = lambda s: re.sub(r"[^a-z0-9.]", "", s.lower()).strip(".")
WORDS = []
for a, b, text, _c in LINES:
    ws = text.split(); tot = sum(len(w) + 2 for w in ws); t = a
    for w in ws:
        d = (b - a) * (len(w) + 2) / tot; WORDS.append((norm(w), t, t + d)); t += d
MISS, cur = [], 0
def find(p, i0):
    ps = [norm(x) for x in p.split()]
    for i in range(i0, len(WORDS) - len(ps) + 1):
        if all(WORDS[i + j][0] == x for j, x in enumerate(ps)): return i, i + len(ps) - 1
    return None
EVENTS = []
def X(a, b, kind, cells=None, mx=None, **k):
    """a = pehle alfaaz, b = aakhri alfaaz (ya number: itne second)."""
    global cur
    r = find(a, cur)
    if not r: MISS.append((kind, a)); return
    s = WORDS[r[0]][1]; cur = r[0]
    if isinstance(b, (int, float)): e = s + b
    else:
        q = find(b, r[0])
        if not q: MISS.append((kind, b)); return
        e = WORDS[q[1]][2]
    if mx: e = min(e, s + mx)
    if cells:
        cs, j = [], r[0]
        for c in cells:
            q = find(c, j)
            if not q: MISS.append((kind, c)); return
            j = q[0]; cs.append(round(WORDS[j][1], 2))
        k["cellsAt"] = cs
    EVENTS.append({"at": round(s, 2), "dur": round(e - s, 3), "kind": kind, **k})
CHAPTERS = [{"at": 0, "name": "00 · RAAT KE 2 BAJE"}]
def ch(a, n, t):
    k = len(EVENTS); X(a, 1.15, "chapter", num=n, title=t)
    if len(EVENTS) > k: CHAPTERS.append({"at": EVENTS[-1]["at"], "name": f"{n} · {t.upper()}"})
PORTRAIT = set()
def side(a, b, img, s, title, sub, *l, tone="teal", icon="question", **k): X(a, b, "side", img=img + "_p" if img in PORTRAIT else img, side=s, title=title, sub=sub, lines=list(l), tone=tone, icon=icon, **k)
def full(a, b, img, title, sub=None, tone="amber", s="R", **k): X(a, b, "full", img=img, title=title, sub=sub, tone=tone, side=s, **k)
def face(a, b, img, title, sub, s="R"): X(a, b, "face", img=img, title=title, sub=sub, side=s)
def slam(a, b, lines, hi, sub, label): X(a, b, "cnslam", lines=lines, hi=hi, sub=sub, label=label)
def fact(a, b, label, text, hi): X(a, b, "fact", label=label, text=text, hi=hi)
def num(a, b, v, label, sub, tone="amber"): X(a, b, "counter", value=v, label=label, sub=sub, tone=tone, side="R")
def q(a, b, by): X(a, b, "quote", by=by)

def date(a, b, t): X(a, b, "date", text=t)
def brain(a, b, title, sub, tags, vals, labels, flips=None, tone="amber"): X(a, b, "brain", cells=flips, title=title, sub=sub, tags=tags, vals=vals, lines=labels, tone=tone)
def war(a, b, title, hi, c, lines=None): X(a, b, "sizewar", cells=c, title=title, hi=hi, lines=lines or ["CHHOTA", "DARMIYANI", "BARA"])
def card(a, b, t, sub, *l, s="R", tone="teal", icon="brain"): X(a, b, "side", side=s, title=t, sub=sub, lines=list(l), tone=tone, icon=icon)
def split(a, b, imgs, vals, tags, lines, label): X(a, b, "cnsplit", imgs=imgs, vals=vals, tags=tags, lines=lines, label=label)
def paper(a, b, title, journal, by, doi, finding, mark, tone="amber"): X(a, b, "paper", cells=[mark], title=title, sub=journal, by=by, hi=doi, lines=[finding], tone=tone)
def pct(a, b, title, vals, names, c, src, full_=100, unit="%", tone="amber"): X(a, b, "pct", cells=c, title=title, vals=[str(v) for v in vals], lines=names, tags=[unit], value=full_, sub=src, tone=tone)
def dots(a, b, title, n, on, c, src): X(a, b, "dots", cells=[c], title=title, value=n, n1=on, sub=src)
def led(a, b, label, v, hi, sub, **k): X(a, b, "ledger", label=label, value=v, hi=hi, sub=sub, **{"from": 0}, **k)

def route(a, b, title, sub, labels, imgs, c, **k): X(a, b, "route", cells=c, title=title, sub=sub, lines=labels, imgs=imgs, **k)
def cd(a, b, imgs, c): X(a, b, "cd", cells=c, imgs=imgs, speed=1, **{"from": 0})
def endof(n): return max(b for a, b, t, c in LINES if c == str(n))

# ---------- HOOK ----------
date("Raat ke do baj", 1.6, "RAAT · 2:00 AM")
full("Aap gehri neend", "aankh khulti hai", "night", "Raat ke 2 baje", "Achanak aankh khulti hai", tone="teal")
full("Munh mein paani bharne", "nigalna parta hai", "saliva", "Munh mein paani", "Baar baar nigalna", tone="amber", s="L")
fact("Aapko pata hai", "hota foran nahi", "WARNING", "Kuch hone wala hai,", "LEKIN FORAN NAHI")
full("Aap washroom ki taraf", "intezar karte ho", "toilet", "1 minute... 2... 5", "Intezar", tone="teal")
slam("Lekin aap ne kabhi", "phenk deta", ["SEEDHA BAHAR", "KYUN NAHI?"], "kyun", "ULTI KA RAAZ", "SAWAL")
card("Yeh warning kyun", "bade plan ka hissa", "3 sawal", "AAJ KI VIDEO", "Warning kyun?", "Munh mein paani kahan se?", "2 minute ki deri kyun?", tone="amber", icon="question")
fact("ke ulti bas pet", "bhram tod degi", "BHRAM", "Ulti = pet ka", "REVERSE GEAR?")
# ---------- 01 ----------
ch("Pehle ek baat samajh", "01", "Purana security system")
fact("Ulti koi bimari", "security system hai", "SACH", "Ulti bimari nahi,", "SECURITY SYSTEM")
full("jab insaan jungle mein", "sada hua gosht", "jungle", "Jungle ka khaana", "Phal, patta, sada gosht", tone="teal", s="L")
full("Duniya ka ek mashhoor", "ulti nahi kar sakta", "night", "Ek jaanwar...", "Zindagi bhar ek baar bhi nahi", tone="red")
q("Aur insaan ne usi kamzori", "hathyar bana liya", "OPEN LOOP")
fact("Un do minute mein", "chala raha hota hai", "2 MINUTE", "Khaali nahi,", "POORA MISSION")
# ---------- 02 ----------
ch("Kahani shuru hoti hai", "02", "Dimagh ka chowkidar")
full("jahan dimagh reedh", "chhota sa hissa hai", "brainstem", "Dimagh ka pichla hissa", "Jahan reedh ki haddi milti hai", tone="teal")
X("Science is ko kehti hai area postrema", 2.6, "glossary", img="areapostrema", title="Area Postrema", sub="Dimagh ka chowkidar", side="R")
full("is liye us ke gird", "barrier kehte hain", "bbb", "Blood-Brain Barrier", "Dimagh ki hifazati deewar", tone="amber", s="L")
slam("Lekin area postrema ke paas", "Jaan boojh kar nahi hai", ["YAHAN DEEWAR NAHI", "JAAN BOOJH KAR"], "deewar", "AREA POSTREMA", "RAAZ")
side("Yeh ek tarah ka zinda", "nahi aa gaya", "areapostrema", "R", "Zinda sensor", "KHOON CHAKHTA HAI", "Har waqt check", "Zeher to nahi?", tone="teal", icon="brain")
split("Koi kharab khaana", "bacteria ka zeher", ["alcohol", "bacteria"], ["SHARAAB", "BACTERIA"], ["zyada", "ka zeher"], ["", ""], "KHOON MEIN ZEHER")
fact("Jaise hi yeh kuch", "alarm baj jata hai", "ALARM", "Kuch ghalat?", "ALARM!")
# ---------- 03 ----------
ch("Lekin alarm bajna sirf", "03", "Char raaste")
route("Yeh nerves ka ek poora", "balance ka system hota hai", "VOMITING CENTER", "4 RAASTE · 1 MARKAZ", ["PET + AANT", "KHOON", "KAAN", "DIMAGH"], ["intestine", "bbb", "ear", "brain"], ["Pehla raasta", "Doosra raasta", "Teesra raasta"])
full("Isi liye safar mein", 2.2, "carsick", "Safar mein matli", tone="teal", s="L")
route("Aur chautha raasta", 3.2, "VOMITING CENTER", "RAASTA 4", ["PET + AANT", "KHOON", "KAAN", "DIMAGH"], ["intestine", "bbb", "ear", "brain"], ["Aur chautha raasta", "Aur chautha raasta", "Aur chautha raasta", "aapka dimagh khud"], mx=3.2)
full("Koi gandi badbu", "ghoomne lagta hai", "smell", "Badbu, manzar, tension", tone="red")
slam("Matli asal mein ek warning", "Lait jao", ["RUK JAO.", "MUJHE KAAM KARNE DO."], "ruk", "JISM KI WARNING", "MATLI")
# ---------- 04 ----------
ch("Lekin agar warning hi", "04", "Munh ka paani")
full("Woh paani woh laar", "doosri tayyari hai", "saliva", "Laar = doosri tayyari", tone="teal")
X("Isay parasympathetic system", 2.6, "glossary", title="Parasympathetic", sub="Hazme ka nizaam", side="R")
full("Aur yeh nizaam laar", "full speed", "salivary", "Laar ke glands", "Full speed", tone="amber", s="L")
full("ke ulti se pehle ki yeh laar", "halka kar deti hai", "teeth", "Laar = fauj", "Daanton par dhaal", tone="teal")
paper("Yeh baat pakki hai", "daanton ko bachati hai", "Saliva and dental health", "Journal of the American Dental Association · 2008", "Dodds MW, Johnson DA, Yeh CK", "Review", "Laar tezab ko neutral karti hai aur enamel bachati hai", "neutral", "amber")
fact("Lekin ulti se pehle wali", "research kam hai", "ABHI", "Is par pukhta research", "KAM HAI")
full("Daanton ke doctor kehte", "aadha ghanta", "toothbrush", "Foran brush NAHI", "30 minute ruko", tone="red", s="L")
full("Kyunki tezab se daant", "ghis deta hai", "enamel", "Naram enamel", "Brush ghis deta hai", tone="red")
# ---------- 05 ----------
ch("yeh sab to munh mein", "05", "Ulti lehar")
full("Kutton par hui research", "chhoti aant ke beech se", "dog", "Kutton par research", tone="amber")
X("Science mein isay retrograde", 2.8, "glossary", img="peristalsis", title="Retrograde Giant Contraction", sub="Ulti taraf lehar", side="R")
fact("Aur sab se hairat ki baat", "pahunch jati hai", "HAIRAT", "Ubkaai se pehle", "PET TAK")
full("Matlab jab aap washroom", "yaar aa kyun nahi rahi", "toilet", "Aa kyun nahi rahi?", tone="teal", s="L")
full("to us waqt aapki aant", "peeche na reh jaye", "stomach", "Aant khaali, pet bhara", "Taake zeher peeche na rahe", tone="amber")
cd("jaise rocket launch", "final dhakka", ["rocket", "fuel"], ["jaise rocket launch", "Fuel bhara jata"])
# ---------- 06 ----------
ch("Ab shuru hoti hai ubkaai", "06", "Final dhakka")
full("Ubkaai ke dauran", "zor lagati hain", "diaphragm", "Diaphragm + muscles", "Ek saath zor", tone="teal", s="L")
fact("Andar dabaao barhta", "pressure test hai", "PRESSURE", "Andar dabaao", "BARHTA JATA HAI")
full("Pet ki muscles poori", "sab kuch bahar", "muscles", "Poori taqat", tone="red")
full("Is poore waqt aapka", "lag chuki hoti hai", "heart", "Chehra peela, dil tez", "Sara khoon ek mission par", tone="amber", s="L")
q("Lekin jism ka kaam", "Yaad rakhna", "AAKHRI KAAM")
# ---------- 07 ----------
ch("Saal 1955", "07", "Garcia effect")
side("America mein John Garcia", "parh rahe the", "labrat", "R", "John Garcia", "SCIENTIST · 1955", "Chuhe + radiation", tone="amber", icon="brain")
split("Radiation se pehle chuhe", "meetha paani chhod diya", ["sugarwater", "radiation"], ["PEETE THE", "CHHOD DIYA"], ["Radiation se pehle", "Radiation ke baad"], ["meetha paani", "meetha paani"], "GARCIA KA TAJURBA")
fact("Aur hairat ki baat", "seekh liya gaya", "SIRF", "Ek hi baar mein", "SEEKH LIYA")
slam("Lekin matli ke saath", "Garcia effect", ["EK BAAR MEIN SEEKHA", "UMAR BHAR YAAD"], "umar", "GARCIA EFFECT", "1955")
card("Yeh jism ki teesri", "dobara na karo", "3 hifazatein", "JISM KA PLAN", "1. Warning", "2. Safai", "3. Yaaddasht", tone="amber", icon="brain")
# ---------- 08 ----------
ch("Lekin ab socho", "08", "Jo ulti nahi kar sakte")
full("Woh hai chuha", 1.8, "rat", "Chuha", tone="red")
paper("2013 mein scientists", "kar sakte", "Why Can't Rodents Vomit? A Comparative Behavioral, Anatomical, and Physiological Study", "PLOS ONE · 2013", "Horn CC, Kimball BA, Wang H, et al.", "doi:10.1371/journal.pone.0060537", "Rodents mein ulti ka program hi nahi", "Rodents", "red")
split("Unhon ne chuhe guinea pig", "ulti nahi ki", ["mouse", "guineapig"], ["0", "0"], ["CHUHA", "GUINEA PIG"], ["ulti", "ulti"], "NATEEJA")
fact("Un ke brainstem mein", "na dhakka", "BRAINSTEM", "Na countdown,", "NA DHAKKA")
full("Aur yahi wajah hai", "bahar nikaal nahi sakta", "rodenticide", "Chuha maar zeher", "Bahar nahi nikaal sakta", tone="red", s="L")
split("Ghora aur khargosh", "nahi kar pate", ["horse", "rabbit"], ["GHORA", "KHARGOSH"], ["ulti nahi", "ulti nahi"], ["", ""], "YEH BHI")
# ---------- 09 ----------
ch("raat ke do baje", "09", "Countdown tha")
full("Woh matli woh ghabrahat", "alarm baja raha tha", "areapostrema", "Chowkidar", "Jo alarm baja raha tha", tone="teal")
slam("Woh countdown tha", "Woh countdown tha", ["WOH KAMZORI NAHI THI.", "COUNTDOWN THA."], "countdown", "2 MINUTE KI DERI", "SACH")
END_AT = 1e5
SILENCE_HITS = []
DROPS = list(_D) + [(35.83, 36.22), (231.75, 231.99), (484.33, 484.56), (503.86, 503.99), (39.62, 39.98)]  # check ki khamoshi
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("02", "documentary-discover.mp3", .075), ("05", "tech-cyberpunk-city-2.mp3", .065), ("07", "mystery-fragments-of-bangkok.mp3", .07), ("08", "dark-unforgiven.mp3", .07), ("09", "documentary-discover.mp3", .08)]
MUSIC = [{"at": _at[n], "dur": (_at[_M[i + 1][0]] - _at[n] if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (n, f, v) in enumerate(_M)]
INSERTS = [
 {"key": "vo1", "at": endof(8), "text": "Sirf ek hi cheez zindagi bachati thi: zeher ko khoon tak pahunchne se pehle bahar nikaal dena. Aur yeh system itna qeemti hai ke", "vis": [(0, {"kind": "full", "img": "vomiting", "title": "Zeher bahar nikaalo", "sub": "Khoon tak pahunchne se pehle", "tone": "red", "side": "R"})]},
 {"key": "vo2", "at": endof(20), "text": "Jab alarm bajta hai, to signal brainstem ke ek ilaaqe mein jata hai jisay log aam taur par vomiting center kehte hain. Lekin yeh koi ek button nahi hai.", "vis": [(0, {"kind": "full", "img": "medulla", "title": "Vomiting center", "sub": "Brainstem mein", "tone": "amber", "side": "L"})]},
 {"key": "vo3", "at": endof(31), "text": "Ab zara socho, aapke pet mein kya hota hai? Tezab. Itna tez tezab ke woh khaane ko gala deta hai. Pet ki deewar par ek khaas parat hoti hai jo us ko bachati hai. Lekin aapke daanton ke paas aisi koi parat nahi. Scientists ka ek mashhoor khayal yeh hai", "vis": [(0, {"kind": "full", "img": "stomach", "title": "Pet = tezab", "sub": "Khaana gala deta hai", "tone": "red", "side": "R"}), (0.45, {"kind": "full", "img": "mucosa", "title": "Pet ki khaas parat", "sub": "Deewar ko bachati hai", "tone": "teal", "side": "L"}), (0.75, {"kind": "full", "img": "tooth2", "title": "Daanton ke paas parat nahi", "tone": "red", "side": "R"})]},
 {"key": "vo4", "at": endof(42), "text": "Hum isay ulti lehar keh lete hain. Yeh lehar aant ka sara maal, jis mein woh zeher bhi ho sakta hai jo aage nikal gaya tha,", "vis": [(0, {"kind": "full", "img": "peristalsis", "title": "Ulti lehar", "sub": "Neeche se upar", "tone": "amber", "side": "L"})]},
 {"key": "vo5", "at": endof(57), "text": "Yeh cheez pi thi, phir tabiyat kharab hui. Dobara", "vis": [(0, {"kind": "full", "img": "labrat", "title": "Yeh pi thi, tabiyat kharab", "sub": "Dobara nahi", "tone": "red", "side": "R"})]},
 {"key": "vo6", "at": endof(60), "text": "pet ghoomne lagta hai.", "vis": [(0, {"kind": "full", "img": "nausea", "title": "Pet ghoomne lagta hai", "tone": "red", "side": "L"})]},
 {"key": "vo7", "at": endof(68), "text": "jo aapke daanton ke aage dhaal ban kar khari thi. Aur woh do minute ki deri, jis mein aap soch rahe the ke aa kyun nahi rahi,", "vis": [(0, {"kind": "full", "img": "teeth", "title": "Daanton ki dhaal", "tone": "teal", "side": "R"}), (0.5, {"kind": "full", "img": "toilet", "title": "Aa kyun nahi rahi?", "sub": "2 minute ki deri", "tone": "amber", "side": "L"})]},
 {"key": "vo8", "at": endof(71), "vs": 470.0, "text": "taake agli baar aap khud bach jao. Agli dafa jab ulti se pehle munh mein paani aaye, to ghussa mat karna. Bas itna yaad rakhna: Jo jism ulti se pehle aapko khabar deta hai, woh dushman nahi. Woh chowkidar hai.", "vis": [(0, {"kind": "full", "img": "saliva", "title": "Ghussa mat karna", "sub": "Munh mein paani = khabar", "tone": "teal", "side": "R"}), (0.55, {"kind": "full", "img": "areapostrema", "title": "Dushman nahi", "sub": "CHOWKIDAR", "tone": "amber", "side": "L"})]},
 {"key": "vo9", "at": endof(71) + 0.01, "vs": 490.0, "text": "Aur woh tab bhi jaag raha hota hai jab aap so rahe hote ho. Agar aaj kuch naya seekha, to video like karo, kisi dost ko bhejo, aur channel subscribe kar lo. Apna khayal rakhna.", "vis": [(0, {"kind": "full", "img": "night", "title": "Woh tab bhi jaagta hai", "sub": "Jab aap so rahe hote ho", "tone": "teal", "side": "R"}), (0.45, {"kind": "full", "img": "brain", "title": "Like · Share · Subscribe", "sub": "Apna khayal rakhna", "tone": "amber", "side": "L"})]},
]
BG = {"route", "brain", "side", "full", "stageC", "chapter", "cnslam", "cnsplit", "cd", "depth", "sizewar", "eggscale", "bars", "loop", "paper", "pct", "dots", "eog"}
EVENTS.sort(key=lambda e: e["at"])
for a, b in zip(EVENTS, EVENTS[1:]):
    if a["at"] + a["dur"] > b["at"]: a["dur"] = round(b["at"] - a["at"], 3)
HID = []
if __name__ == "__main__":
    import os
    print("NAHI MILE:", MISS)
    for e in EVENTS:
        if e["dur"] < .8: print("chhota", e["kind"], e["at"], e["dur"], e.get("title"))
        for i in [e.get("img")] + e.get("imgs", []):
            if i and not i.startswith("mx_") and not os.path.exists(f"public/v1222img/{i}.jpg"): print("NO IMG", i)
    for I in INSERTS:
        for _, v in I["vis"]:
            if not os.path.exists(f"public/v1222img/{v['img']}.jpg"): print("NO IMG", v["img"])
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
