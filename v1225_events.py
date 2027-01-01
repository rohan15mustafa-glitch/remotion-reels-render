"""v1225 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1225_lines import LINES, DROPS as _D
AMBER = "2008 2001 2016 2017 2007 1990s 3 4 5 9 14 16 18 20 wehr ekirch hadza brown tanzania pehredaar cycle apnea alarm hotel".split()
RED = "bimari dar maut khatre sher cheetay darawna ghabra sharaab".split()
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
CHAPTERS = [{"at": 0, "name": "00 · RAAT 3 BAJE"}]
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
def cyc(a, b, title, sub, c, value=0): X(a, b, "cycle", cells=c, title=title, sub=sub, value=value)
def jolt(a): X(a, 0.5, "jolt")
def gauge(a, b, title, sub, vals, labels, c): X(a, b, "gauge", cells=c, title=title, sub=sub, vals=vals, lines=labels)


# ---------- HOOK ----------
full("Raat ko hamari", "andhera hai", "room", "Raat ka andhera", "Kamra bilkul khamosh", tone="teal", mx=4)
jolt("aap ki aankh khul")
full("Aap phone uthate", "4 baj rahe hain", "phone", "4:00 AM", "Roz ki tarah", tone="amber", s="L")
fact("Kal raat bhi", "Parson bhi", "ROZ", "Kal bhi, parson bhi,", "WAHI WAQT")
slam("Koi bimari to nahi", "dar lagta hai", ["BIMARI?", "AWAAZ?", "YA KUCH AUR?"], "kuch aur", "3 SAWAL", "RAAT")
q("Aur sab se bada", "saath hota hai", "SAB SE BADA SAWAL")
fact("Kyun ke aap akele", "Bilkul bhi nahi", "JAWAB", "Aap akele", "NAHI HO")
date("Saal 2008 mein", 2.2, "2008 · AMERICA")
num("Takreeban 9 hazaar", "kitni dafa khulti hai", 9000, "LOGON SE POOCHA", "Ohayon et al. · 2008")
dots("Har 3 mein se 1", "jaag jata hai", "HAFTE MEIN 3 RAATEIN", 9, 3, "1", "Ohayon · J Psychiatr Res 2008")
pct("Aur har 4 mein", "to har raat", "HAR RAAT JAAGTE HAIN", [33, 25], ["HAFTE MEIN 3 RAATEIN", "HAR RAAT"], ["Aur har 4", "har raat"], "Ohayon et al. · 2008")
num("Science kehti hai", "dafa jaagte ho", 5, "DAFA HAR RAAT", "kam se kam")
fact("Aur subah aap ko", "yaad nahi hota", "SUBAH", "Ek bhi", "YAAD NAHI")
slam("To sawal yeh nahi", "chal jata hai", ["KYUN KHULTI HAI? NAHI", "PATA KYUN CHALTA HAI?"], "pata", "ASAL SAWAL", "RAAZ")
# ---------- 01 ----------
ch("Neend ek seedhi", "01", "Neend ka jhoola")
full("Yeh ek jhoole", "tarah hai", "swing", "Neend = jhoola", "Seedhi lakeer nahi", tone="teal", s="L", mx=2.6)
cyc("Aap gehri neend", "5 se 6 cycles hoti hain", "SLEEP CYCLE", "DEDH GHANTA", ["Is ek chakkar"])
X("Is ek chakkar", 2.6, "glossary", img="hypno", title="Sleep Cycle", sub="~90 minute ka ek chakkar", side="R")
cyc("Har cycle ke aakhir", "ek do minute", "HAR CYCLE KA SIRA", "THORA SA JAAGNA", ["Har cycle", "thori der", "Kuch second", "ek do minute"])
card("Sleep doctors ek", "yaad hi nahi rakhta", "5 minute ka rule", "SLEEP DOCTORS", "5 minute se kam jaage", "Dimagh yaad nahi rakhta", s="R", tone="amber", icon="brain")
side("Gehri neend zyada", "kam ho chuki hoti hai", "eeg", "L", "Gehri neend", "RAAT KA PEHLA HISSA", "Shuru mein zyada", "3 baje tak kam", tone="teal", icon="brain")
route("Is waqt neend", "aankh khul jati hai", "PATLI CHADAR", "3 BAJE KYA JAGATA HAI?", ["Halki awaaz", "Garmi", "Peshab"], ["clock", "fire", "toilet"], ["halki awaaz", "garmi", "peshab"])
full("Aur har raat ek", "ek hi waqt sote ho", "clock", "Har raat wahi waqt?", "Roz wahi sone ka waqt", tone="amber")
fact("Cycles ki lambai", "wahi aa jata hai", "ISI LIYE", "Jaagne ka waqt bhi", "ROZ WAHI")
q("Kya ho agar", "asli aadat ho", "LEKIN RUKO")
# ---------- 02 ----------
ch("1990s ke shuru", "02", "Do neendein")
date("America ke ek scientist", 2.0, "1990s · AMERICA")
card("Thomas Wehr", "ajeeb tajurba kiya", "Thomas Wehr", "SCIENTIST · NIMH, AMERICA", "Neend ka tajurba", "14 ghante andhera", s="R", tone="amber", icon="brain")
full("Kuch logon ko", "na koi kaam", "room", "Har roz 14 ghante andhera", "Na roshni, na kaam", tone="teal", s="L")
cyc("Kuch hafton baad", "doosri neend", "WEHR KA NATEEJA", "NEEND 2 HISSON MEIN", ["Phir 1 se 3"], value=1)
face("Roger Ekirch", "hila diya", "ekirch", "A. Roger Ekirch", "Historian · Virginia Tech")
side("Us ne 16 saal", "kitabein parhin", "court", "L", "16 saal ki khoj", "PURANE RECORDS", "Court records", "Diaries, kitabein", tone="amber", icon="eye")
paper("Aur 2001 mein", "hila diya", "Sleep We Have Lost: Pre-industrial Slumber in the British Isles", "American Historical Review · 2001", "A. Roger Ekirch", "AHR 106(2)", "First sleep aur second sleep", "2001")
slam("Pata chala ke", "kehte the", ["PEHLI NEEND", "DOOSRI NEEND"], "doosri", "BIJLI SE PEHLE", "TAREEKH")
full("Aadhi raat ke", "baat karta", "candle", "Aadhi raat ko sab jaagte", "Ibadat, padosi se baat", tone="amber", s="R")
fact("Aur yeh itni aam", "nahi padti thi", "AAM BAAT", "Kisi ko samjhane ki", "ZAROORAT NAHI")
full("Phir bijli ke bulb", "der se sone lage", "bulb", "Bijli ka bulb", "Log der se sone lage", tone="amber", s="L", mx=3.0)
fact("Aur do neendein", "ek ban gayin", "PHIR", "Do neendein", "EK BAN GAYIN")
q("Lekin hamare jism", "thora darawna hai", "SAWAL")
# ---------- 03 ----------
ch("Socho", "03", "Andar ka pehredaar")
full("khule aasman", "neeche sota tha", "savanna", "Khule aasman ke neeche", "Hazaron saal pehle", tone="teal")
split("Aas paas sher", "tha maut", ["lion", "leopard"], ["SHER", "CHEETAY"], ["KHATRA", "KHATRA"], ["Gehri neend", "= maut"], "RAAT KA KHATRA")
X("Scientists isay pehredaar", 2.8, "glossary", img="fire", title="Pehredaar Theory", sub="Sentinel hypothesis", side="R")
fact("Yani raat ko", "hifazat ka system hai", "HIFAZAT", "Thora thora jaagna,", "ALARM SYSTEM")
full("Tanzania mein Hadza", "jeete hain", "hadza", "Hadza · Tanzania", "Aaj bhi shikari", tone="amber", s="L")
date("2017 mein un ki", 2.0, "2017 · 20 DIN")
num("20 dinon mein poora", "18 minute soya", 18, "MINUTE · SAB EK SAATH SOYE", "Samson et al. · 2017", tone="red")
paper("Baaqi har waqt", "jaag raha tha", "Chronotype variation drives night-time sentinel-like behaviour in hunter-gatherers", "Proc. Royal Society B · 2017", "Samson, Crittenden, Mabulla, Mabulla, Nunn", "2017", "Sirf 18 minute sab ek saath soye", "jaag raha")
full("Aur yeh pehredaar aap", "zinda hai", "hadza2", "Pehredaar aap mein bhi", tone="teal", mx=2.4)
full("2016 mein America", "nayi jagah sote ho", "brown", "Brown University", "2016 · pehli raat ki study", tone="amber")
X("to dimagh ka ek hissa", "jaldi utha deta hai", "brain", img="brain", title="BAAYAN HISSA JAAGTA HAI", sub="First-night effect · Tamaki 2016", tags=["BAAYAN", "DAAYAN"], vals=["0.9", "0.3"], lines=["ZYADA JAAGTA", "SOTA"], tone="amber")
full("Is liye hotel", "neend nahi aati", "hotel", "Hotel ki pehli raat", "Neend kyun nahi aati", tone="teal", s="L", mx=3.0)
side("Dimagh ke andar", "khul jati hai", "lc", "R", "Dimagh ka alarm", "LOCUS COERULEUS", "Khaas chemical chhodta", "Aankh foran khulti", tone="amber", icon="warn")
q("Lekin har dafa", "ghanti bajata hai", "KHATRE KI GHANTI")
# ---------- 04 ----------
ch("Kuch logon ki saans", "04", "Khatre ki ghanti")
side("baar baar ruk", "kehte hain", "apnea", "L", "Sleep Apnea", "SAANS RUK JATI HAI", "Neend mein baar baar", "Saans rukti hai", tone="red", icon="warn")
card("Har dafa saans", "chal pade", "Dimagh ghabra kar jagata", "HAR DAFA", "Saans ruki", "Thora sa jaaga", s="R", tone="red", icon="brain")
num("Yeh ek raat mein", "dafa ho sakta hai", 100, "DAFA TAK · EK RAAT", "darjanon, balke sainkron", tone="red")
full("Zor ke kharrate", "nishaniyan hain", "cpap", "Kharrate + hanpna", "Nishaniyan", tone="red", s="L", mx=3.0)
pct("Ek survey mein 3", "washroom jana", "SAB SE AAM WAJAH", [75], ["WASHROOM"], ["washroom"], "Survey · 3 chauthai log", tone="teal")
route("Phir hai sharaab", "aankh khol deta hai", "AUR WAJAHEIN", "AANKH KAUN KHOLTA HAI?", ["Sharaab", "Bhaari khana", "Seene mein jalan", "Sugar"], ["alcohol", "food", "heartburn", "hourglass"], ["sharaab", "bhaari khana", "seene mein", "sugar"])
full("3 baje dimagh ke", "kyun lagte hain", "worry", "3 baje kaale khayal", "Kyun?", tone="red", s="R", mx=3.2)
slam("Kyun ke andhere", "pahaad lagti hai", ["NA DOST", "NA HAL"], "pahaad", "ANDHERE MEIN", "3 AM")
card("Doctor kehte hain", "doctor se milo", "Doctor se kab milo?", "3 · 3 · 3 RULE", "Hafte mein 3 raatein", "3 mahine tak", s="L", tone="teal", icon="shield")
# ---------- 05 ----------
ch("Yaad hai shuru", "05", "Asal jawab")
cyc("Woh aap ki neend", "cycle ka kinara hai", "JAWAB 1", "CYCLE KA KINARA", ["kinara"])
full("Woh hazaron saal", "sab theek hai", "fire", "Hazaron saal purana pehredaar", "Sab theek hai?", tone="amber", s="L")
fact("Asal masla jaagna", "ghadi dekhna", "ASAL MASLA", "Jaag kar ghabrana,", "GHADI DEKHNA")
paper("2007 ki ek research", "door chali jati hai", "Clock monitoring and insomnia", "Behaviour Research and Therapy · 2007", "Tang, Schmidt, Harvey", "2007", "Ghadi dekhne se pareshani badhti hai", "pareshani")
slam("To agli dafa", "Ghadi mat dekhna", ["PHONE MAT", "GHADI MAT"], "mat", "AGLI DAFA", "RAAT")
full("Bas itna sochna", "duty kar raha hai", "moon", "Pehredaar ki duty", tone="teal", mx=3.0)
side("Aur phir aankhein", "so sako", "sleep", "R", "Shukriya keh do", "SUKOON SE SO", "Pehredaar ka kaam", "Aap ki hifazat", tone="amber", icon="shield")
X("Video achhi lagi", "subscribe kar lo", "sub")
END_AT = 1e5
SILENCE_HITS = []
DROPS = list(_D)
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("01", "curiosity-staring-at-night-sky.mp3", .07), ("02", "documentary-discover.mp3", .075), ("03", "dark-unforgiven.mp3", .07), ("04", "mystery-fragments-of-bangkok.mp3", .07), ("05", "dreamy-feedback-dreams.mp3", .08)]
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
            if i and not i.startswith("mx_") and not os.path.exists(f"public/v1225img/{i}.jpg"): print("NO IMG", i)
    for I in INSERTS:
        for _, v in I["vis"]:
            if not os.path.exists(f"public/v1225img/{v['img']}.jpg"): print("NO IMG", v["img"])
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
