"""v1224 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1224_lines import LINES, DROPS as _D
AMBER = "1890 1959 1988 2016 22 50 7 60 70 80 66 45 48 10 mitchell oswald coolidge oxford colorado scotland hypnic jerk reticular system chowkidar alarm".split()
RED = "gir girne khatarnak darr bimari dhamaka gayab jhatka".split()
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
CHAPTERS = [{"at": 0, "name": "00 · NEEND KA JHATKA"}]
def ch(a, n, t):
    k = len(EVENTS); X(a, 1.15, "chapter", num=n, title=t)
    if len(EVENTS) > k: CHAPTERS.append({"at": EVENTS[-1]["at"], "name": f"{n} · {t.upper()}"})
PORTRAIT = set()
def side(a, b, img, s, title, sub, *l, tone="teal", icon="question", **k): X(a, b, "side", img=img + "_p" if img in PORTRAIT else img, side=s, title=title, sub=sub, lines=list(l), tone=tone, icon=icon, **k)
def full(a, b, img, title, sub=None, tone="amber", s="R", mx=3.3, **k): X(a, b, "full", mx=mx, img=img, title=title, sub=sub, tone=tone, side=s, **k)
def face(a, b, img, title, sub, s="R"): X(a, b, "face", img=img, title=title, sub=sub, side=s)
def slam(a, b, lines, hi, sub, label): X(a, b, "cnslam", mx=3.6, lines=lines, hi=hi, sub=sub, label=label)
def fact(a, b, label, text, hi): X(a, b, "fact", label=label, text=text, hi=hi)
def num(a, b, v, label, sub, tone="amber"): X(a, b, "counter", value=v, label=label, sub=sub, tone=tone, side="R")
def q(a, b, by): X(a, b, "quote", by=by)

def date(a, b, t): X(a, b, "date", text=t)
def brain(a, b, title, sub, tags, vals, labels, flips=None, tone="amber"): X(a, b, "brain", cells=flips, title=title, sub=sub, tags=tags, vals=vals, lines=labels, tone=tone)
def war(a, b, title, hi, c, lines=None): X(a, b, "sizewar", cells=c, title=title, hi=hi, lines=lines or ["CHHOTA", "DARMIYANI", "BARA"])
def card(a, b, t, sub, *l, s="R", tone="teal", icon="brain"): X(a, b, "side", mx=5, side=s, title=t, sub=sub, lines=list(l), tone=tone, icon=icon)
def split(a, b, imgs, vals, tags, lines, label): X(a, b, "cnsplit", imgs=imgs, vals=vals, tags=tags, lines=lines, label=label)
def paper(a, b, title, journal, by, doi, finding, mark, tone="amber"): X(a, b, "paper", cells=[mark], title=title, sub=journal, by=by, hi=doi, lines=[finding], tone=tone)
def pct(a, b, title, vals, names, c, src, full_=100, unit="%", tone="amber"): X(a, b, "pct", cells=c, title=title, vals=[str(v) for v in vals], lines=names, tags=[unit], value=full_, sub=src, tone=tone)
def dots(a, b, title, n, on, c, src): X(a, b, "dots", cells=[c], title=title, value=n, n1=on, sub=src)
def led(a, b, label, v, hi, sub, **k): X(a, b, "ledger", label=label, value=v, hi=hi, sub=sub, **{"from": 0}, **k)

def route(a, b, title, sub, labels, imgs, c, **k): X(a, b, "route", cells=c, title=title, sub=sub, lines=labels, imgs=imgs, **k)
def cd(a, b, imgs, c): X(a, b, "cd", cells=c, imgs=imgs, speed=1, **{"from": 0})
def endof(n): return max(b for a, b, t, c in LINES if c == str(n))

def tug(a, b, title, sub, c, vals, **k): X(a, b, "tug", cells=c, title=title, sub=sub, vals=vals, lines=["JAAG TEAM", "NEEND TEAM"], **k)
def trace(a, b, title, sub, c, hi="JHATKA!"): X(a, b, "trace", cells=c, title=title, sub=sub, hi=hi, lines=["DIMAGH", "DIL", "SAANS"])
def jolt(a): X(a, 0.5, "jolt")
def gauge(a, b, title, sub, vals, labels, c): X(a, b, "gauge", cells=c, title=title, sub=sub, vals=vals, lines=labels)

# ---------- HOOK ----------
full("Raat ka waqt hai", "lete ho", "bed", "Raat ka waqt", "Neend aane wali hai", tone="amber", mx=4)
jolt("aap gir rahe ho")
full("Pair kisi seedhi", "gayab ho gayi", "stairs", "Seedhi se phisle?", "Ya zameen gayab?", tone="red", s="L")
jolt("zor se jhatka khata")
fact("Aap to bistar", "nahi gire", "ASAL", "Aap to bistar par hi ho,", "KAHIN NAHI GIRE")
slam("To yeh hua kya", "kyun jagaya", ["BIMARI?", "YA DIMAGH KI CHAAL?"], "dimagh", "SAWAL", "NEEND")
q("Aur sab se ajeeb baat", "saath nahi hota", "OPEN LOOP")
X("Doctors is jhatke", 3.0, "glossary", img="brain", title="Hypnic Jerk", sub="Neend ka jhatka", side="R")
pct("Neend ke doctoron", "mehsoos karte hain", "KITNE LOGON KO?", [70], ["SLEEP DOCTORS (AASM)"], ["70"], "American Academy of Sleep Medicine")
dots("Yani har 10", "7 log", "HAR 10 MEIN SE", 10, 7, "7", "AASM")
num("Scotland ki sarkari", "bataati hai", 80, "FEESAD TAK", "NHS Scotland")
fact("Aur takreeban har 10", "raat hota hai", "HAR RAAT", "Har 10 mein se", "1 AADMI")
full("Lekin is ka pakka", "kisi ke paas nahi", "brain", "Pakka jawab?", "Aaj tak kisi ke paas nahi", tone="red")
X("Ke jab aap so", "kya hota hai", "stageC", img="eeg", title="Us ek second mein", sub="Andar kya hota hai?", side="L")
# ---------- 01 ----------
ch("Yeh kahani shuru", "01", "1890 se shuru")
date("America ke ek doctor", 2.2, "1890 · AMERICA")
face("Weir Mitchell", "baare mein likha", "mitchell", "S. Weir Mitchell", "Doctor · America · 1890")
card("Ke kuch logon", "ud jaati hai", "Neend hi ud gayi", "MITCHELL NE LIKHA", "Itne zyada jhatke", "Ke neend hi na aaye", s="R", tone="amber", icon="eye")
date("Phir aaya saal 1959", 2.2, "1959 · ENGLAND")
full("England ki Oxford University", "researcher the", "oxford", "Oxford University", "England · 1959", tone="teal")
card("Ian Oswald", "lab mein sulaate the", "Ian Oswald", "NEEND KE RESEARCHER · 1959", "Dimagh ke researcher", "Logon ko lab mein sulaate", s="R", tone="amber", icon="brain")
side("Un ke sir seene", "record ho", "psg", "L", "Neend ki lab", "SIR · SEENA · JISM", "Dimagh", "Dil", "Saans", tone="teal", icon="brain")
fact("Un ka pehla aadmi", "lagte the", "22 SAAL", "Takreeban har raat", "JHATKE")
trace("Aur jab jhatka laga", "Saans hil gayi", "OSWALD KI LAB · 1959", "LIVE", ["tez bijli"])
dots("Oswald ne apne 50", "kabhi nahi hua", "SIRF 7 KO KABHI NAHI HUA", 50, 43, "7", "Oswald · 1959")
jolt("Oswald ko khud jhatka")
full("Aur saath mein unhein", "taraf aa rahi hai", "brick", "Aadhi eent moonh par!", "Oswald ka apna jhatka", tone="red", s="L")
slam("Lekin sawal wahin", "karta kyun hai", ["SAWAL WAHIN", "DIMAGH KYUN?"], "kyun", "1959 KE BAAD", "SAWAL")
# ---------- 02 ----------
ch("Is ko samajhne", "02", "Dimagh ki rassa kashi")
side("Pehli team", "hoshiyaar ho", "ras", "R", "Jagaane wali team", "RETICULAR ACTIVATING SYSTEM", "Aap ko jagaa kar rakhti", "Chust, hoshiyaar", tone="amber", icon="eye")
side("Doosri team aap ko", "chup karana", "hypothal", "L", "Sulaane wali team", "DIMAGH KA CHHOTA HISSA", "Aap ko sulaati", "Jagaane wali ko chup", tone="teal", icon="brain")
tug("Har raat in dono", "aakhri zor lagaati hai", "RASSA KASHI", "HAR RAAT", ["Har raat", "sulaane wali team jeetne", "Lekin yeh ladai", "aakhri zor lagaati"], ["0", "0.65", "0.5", "-0.3"], mx=15)
jolt("jhatka ban kar")
full("Jaise bujhne se pehle", "tez jalta hai", "candle", "Bujhne se pehle diya", "Ek dafa tez jalta hai", tone="amber", s="L")
fact("Agar yeh sirf ladai", "kahan se aata hai", "LEKIN", "Girne ka ehsaas", "KAHAN SE?")
# ---------- 03 ----------
ch("Yahan doosri soch", "03", "Girne ka alarm")
side("Jab aap so rahe", "gayab ho raha hai", "muscle", "R", "Muscles dheele", "SAHARA GAYAB", "Muscles achanak dheele", "Dimagh ko ajeeb signal", tone="teal", icon="brain")
full("Dimagh is ko ghalat", "signal bhejta hai", "falling", "Hum gir rahe hain!", "Dimagh ki ghalat fehmi", tone="red", s="L")
jolt("Sambhlo")
slam("Pakdo", "woh jhatka", ["SAMBHLO!", "PAKDO!"], "pakdo", "YAHI HAI JHATKA", "ALARM")
fact("Lekin dimagh ko girne", "saal purana hai", "SAWAL", "Girne ka itna darr", "KYUN?")
full("University of Colorado", "Frederick Coolidge", "colorado", "Frederick Coolidge", "Psychologist · Colorado", tone="teal")
full("hamare purane purkhe", "sote the", "orangutan", "Darakhton par neend", "Purane purkhe", tone="amber")
full("Neeche khatarnak janwar", "janwar the", "leopard", "Neeche khatra", tone="red", s="L", mx=2.4)
X("Ek shaakh", "gir jaata", "stageC", img="chimp", title="Jo jaaga, bacha", sub="Jo nahi jaaga, gira", side="R")
side("Coolidge kehte hain laakhon", "abhi tak saath hai", "tree", "L", "Purana alarm", "LAAKHON SAAL", "Hum darakht chhod aaye", "Alarm abhi tak saath", tone="amber", icon="warn")
# ---------- 04 ----------
ch("Lekin kuch logon ke liye", "04", "Jhatke ke saath")
date("Saal 2016 mein", 2.0, "2016 · NAYI STUDY")
pct("Takreeban 66", "chamak dikhi", "JHATKE KE SAATH", [66, 45, 48], ["GIRNA", "CURRENT", "ROSHNI"], ["66", "45", "48"], "Study · 2016")
full("Aur kuch logon ne", "dhamaka suna", "lightning", "Andar dhamaka", tone="red", s="L")
fact("Aur takreeban teen chauthai", "Aksar girne ka", "3/4", "Saath mein sapna,", "AKSAR GIRNE KA")
route("Jab chai ya coffee", "taaqat dete hain", "JAAG TEAM", "KAB ZYADA HOTA HAI?", ["Chai, coffee", "Cigarette", "Stress", "Kam neend", "Raat ki exercise"], ["coffee", "cigarette", "stress", "eyes", "exercise"], ["chai", "Cigarette", "Stress", "Neend poori", "exercise"])
side("To kya yeh khatarnak", "dikhana chahiye", "doctor", "R", "Khatarnak?", "ZYADA TAR: BILKUL NAHI", "Din mein bhi jhatke", "Neend hi na aaye: doctor", tone="red", icon="warn")
X("Saal 1988 mein", "hypnic jerks", "glossary", img="eeg", title="Intensified Hypnic Jerks", sub="1988 · alag naam", side="R")
# ---------- 05 ----------
ch("To yaad hai shuru", "05", "Asal jawab")
q("Kyun ke us second", "koshish kar raha tha", "JAWAB")
slam("Lekin asal twist", "kisi ka nahi", ["3 SOCH", "0 PAKKA SABOOT"], "0", "ASAL TWIST", "SACH")
fact("1890 se aaj tak", "lagta kyun hai", "1890 SE AAJ", "Itni science ke baad bhi,", "PAKKA JAWAB NAHI")
full("To agli dafa", "darna mat", "sleep", "Darna mat", tone="teal", mx=3.0)
side("Woh ek purana chowkidar", "duty nahi bhoola", "moon", "L", "Purana chowkidar", "LAAKHON SAAL SE", "Dushman nahi", "Apni duty nahi bhoola", tone="amber", icon="shield")
fact("Agar aap ko bhi", "zaroor batana", "COMMENT", "Aap ko bhi lagta hai?", "BATAO")
X("Video achhi lagi", "subscribe kar lo", "sub")
END_AT = 1e5
SILENCE_HITS = []
DROPS = list(_D)
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("01", "documentary-discover.mp3", .075), ("02", "curiosity-staring-at-night-sky.mp3", .07), ("03", "dreamy-feedback-dreams.mp3", .07), ("04", "mystery-fragments-of-bangkok.mp3", .07), ("05", "documentary-discover.mp3", .08)]
MUSIC = [{"at": _at[n], "dur": (_at[_M[i + 1][0]] - _at[n] if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (n, f, v) in enumerate(_M)]
INSERTS = []
BG = {"tug", "trace", "gauge", "route", "brain", "side", "full", "stageC", "chapter", "cnslam", "cnsplit", "cd", "depth", "sizewar", "eggscale", "bars", "loop", "paper", "pct", "dots", "eog"}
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
            if i and not i.startswith("mx_") and not os.path.exists(f"public/v1224img/{i}.jpg"): print("NO IMG", i)
    for I in INSERTS:
        for _, v in I["vis"]:
            if not os.path.exists(f"public/v1224img/{v['img']}.jpg"): print("NO IMG", v["img"])
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
