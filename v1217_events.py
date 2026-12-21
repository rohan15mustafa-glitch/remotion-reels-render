"""v1217 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1217_lines import LINES, DROPS as _D
AMBER = "2005 2009 2002 2013 1999 2001 59 500 5 15 25 17 19 50 36 26 18 100 sau maoa amygdala fallon dunedin lahore netherlands mendota wisconsin fbi bulb switch pyaar chingari barood gene unsath atharah pachaas".split()
RED = "qatil qatilon psychopath darinde andhera zulm khauf maut murda jaan khatarnak bahana trigger bandooq phansi qatal".split()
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
CHAPTERS = [{"at": 0, "name": "00 · EK SCAN, 2005"}]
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
# ---------- HOOK ----------
date("October 2005", 1.3, "OCTOBER 2005"); full("America ki ek university", 1.6, "uci", "Ek American university", tone="teal")
full("Ek neuroscientist", "dher laga hai", "desk_scans", "Dimagh ke scans ka dher", s="L")
fact("Us ka naam hai James", "Fallon", "NEUROSCIENTIST", "Us ka naam:", "JAMES FALLON")
full("Woh ek ek scan", "bhi normal", "scan_normal", "Normal. Normal. Normal.", tone="teal"); X("us ka haath ruk", "jata hai", "freeze", title="HAATH RUK GAYA")
brain("Ek scan bilkul alag", "andhera hai", "EK SCAN BILKUL ALAG", "HAMDARDI · ZAMEER · QABOO", ["pfc", "acc", "amy"], ["off", "off", "off"], ["ZAMEER", "HAMDARDI", "QABOO"], tone="red")
full("Psychopath qatilon ke", "scans mein", "scan_dark", "Qatilon ke scans jaisa", tone="red", s="L")
slam("Magar yeh scan", "insaan ka tha", ["JAIL SE NAHI", "EK AZAAD INSAAN KA"], "azaad", "WOH SCAN", "2005")
fact("Kya qatil paida", "jate hain", "SAWAL", "Paida hote hain ya", "BANAYE JATE HAIN?"); full("Kya yeh sab khoon", "likha hota hai", "dna", "Khoon mein likha?", tone="red")
full("Aur kya aisa koi", "sakta hai", "dark_street", "Aap ke aas paas?", tone="red", s="L"); q("Us scan ka naam", "aakhir mein", "WAADA")
# ---------- 01 ----------
ch("Pehle ek number", "01", "Sau mein ek"); num("har sau mein se ek", "ho sakta hai", 1, "HAR 100 MEIN SE", "psychopath ho sakta hai")
full("Ek shaadi hall", "mehmaan hain", "wedding_crowd", "500 mehmaan", "Shaadi hall"); num("taqreeban paanch log", "mehsoos nahi hota", 5, "LOG", "500 mein se, hisaab se", "red")
full("Aur jail ke andar", "bataayi jati hai", "prison_yard", "Jail ke andar", "15 se 25 feesad", tone="red", s="L")
X("Lekin ruk jaiye", 1.0, "freeze", title="RUK JAIYE")
X("Psychopath ka matlab qatil", "jhoot bolta hai", "cnsplit", imgs=["scared_eyes", "prison"], vals=["PSYCHOPATH", "QATIL"], tags=["HAMDARDI KAM", "JAAN LETA HAI"], lines=["meetha, jhootha", "alag cheez"], label="FARQ SAMJHO")
fact("Magar aksar psychopath", "nahi karte", "ZAROORI", "Aksar psychopath", "QATAL NAHI KARTE")
side("FBI ke mutabiq", "jaan le", "fbi", "R", "Serial killer", "FBI KI TAREEF", "Alag alag waqiat", "2 ya zyada jaanein", tone="red", icon="warn")
slam("to un mein se sirf", "kyun bante hain", ["SIRF CHAND HI", "DARINDE KYUN?"], "darinde", "ASAL SAWAL", "01")
# ---------- 02 AMYGDALA ----------
ch("Pehli parat aap ki", "02", "Dimagh ka alarm"); full("Aap ke dimagh ke andar", "kaan ki seedh", "brain", "Aap ka dimagh", tone="teal")
X("badaam jitna", "hai amygdala", "glossary", img="amyg_glow", title="Amygdala", sub="Badaam jitna hissa", side="L")
full("Isay apne ghar ka fire", "samajh lijiye", "smokedet", "Ghar ka fire alarm", tone="amber"); full("Raat ko gali mein", "alarm bajta hai", "dark_street", "Khatra? Alarm bajta hai", tone="red", s="L")
full("Kisi bachay ko rota", "haath hota hai", "child_alone", "Dil baith jata hai", tone="teal")
brain("agar yeh alarm dheema", "ho jaye to", "AGAR ALARM DHEEMA HO JAYE?", "AMYGDALA", ["amy"], ["on"], ["AMYGDALA"], flips=["dheema ho jaye"], tone="amber")
date("Saal 2009 mein", "scan kiye", "2009 · 59 LOGON KE SCAN"); full("Un mein psychopath bhi", "log bhi", "pet", "Psychopath + aam log", s="L")
X("Psychopath logon ka amygdala", "chhota nikla", "ledger", label="PSYCHOPATH KA AMYGDALA", value=19, hi="FEESAD CHHOTA", sub="17-19% · aam logon ke muqable", **{"from": 0})
full("Matlab doosre insaan ka khauf", "kaanpti hui", "scared_eyes", "Saamne khauf", tone="red"); brain("Lekin us ke andar ka alarm", "dheema bajta hai", "ANDAR KA ALARM: DHEEMA", "AMYGDALA", ["amy", "pfc"], ["on", "on"], ["AMYGDALA", "ZAMEER"], flips=["bohat dheema", "bajta hai"], tone="red")
slam("Dimagh kharab", "Case band", ["DIMAGH KHARAB,", "INSAAN QATIL?"], "qatil", "CASE BAND?", "02")
fact("Yeh sirf unsath", "study thi", "LEKIN", "Sirf 59 logon ki", "STUDY"); full("thappar tak nahi mara", 1.4, "comfort", "Kabhi thappar tak nahi", tone="teal", s="L")
fact("Scan yeh bata sakta", "ya nahi", "SCAN KI HAD", "Alarm dheema: haan.", "AAG LAGEGI? PATA NAHI")
# ---------- 03 GENE ----------
ch("Ab chalte hain dunya", "03", "Warrior gene"); X("Zealand ka ek shehar", 3.0, "minimap", lon=170.5, lat=-45.9, place="DUNEDIN, NEW ZEALAND")
full("Yahan scientists ne", "peecha kiya", "boys_70s", "70s ke bachay", "Saalon tak peecha", tone="teal"); full("Phir unhon ne larkon", "khaas gene dekha", "dna", "Ek khaas gene", s="L")
X("hai MAOA", 2.6, "glossary", img="maoa", title="MAOA", sub="Media: \"warrior gene\"", side="R"); slam("Media ne isay", "jangju gene", ["WARRIOR GENE", "YANI JANGJU GENE"], "jangju", "MEDIA KA NAAM", "MAOA")
full("Yeh gene dimagh mein", "sust hota hai", "dna", "Chemicals ki safai", tone="teal")
full("ke mohalle mein kachra", "rehta hai", "garbage_lane", "Hafte mein ek dafa", "Kachra jama hota rehta hai", tone="amber", s="L")
date("Lekin 2002 mein", "palat gayi", "2002 · NATEEJA"); 
X("Khatra un larkon mein", "ek saath", "cnsplit", imgs=["dna", "shadow_hand"], vals=["SUST GENE", "+ ZULM"], tags=["AKELA: KAM ASAR", "DONO: KHATRA"], lines=["gene", "bachpan"], label="2002 · DUNEDIN")
fact("Yani science abhi", "kar rahi hai", "IMAANDARI", "Science abhi bhi", "BEHAS KAR RAHI HAI")
full("Gene barood ho sakta", "khud nahi phatta", "gunpowder", "Gene = barood", tone="amber"); full("Usay ek chingari", "chahiye", "powder_spark", "Chingari chahiye", tone="red", s="L")
q("jahan insaan ko sab se", "Apne ghar mein", "CHINGARI KAHAN LAGTI HAI")
# ---------- 04 BACHPAN ----------
ch("Saal 2005 mein do", "04", "Bachpan ka zakham"); date("do researchers ne", 1.8, "2005 · 50 SERIAL KILLERS")
X("Un mein se aadhon", "jinsi zulm hua tha", "ledger", label="50 SERIAL KILLERS KA BACHPAN", value=50, hi="FEESAD: ZEHNI ZULM", sub="36% maar peet · 26% jinsi zulm", **{"from": 0})
full("Ab aap zara ek chhote", "usay maarta hai", "shadow_hand", "Jis haath ne sambhalna tha", tone="red")
full("Woh rota hai", "chhor deta hai", "child_alone", "Koi nahi aata", tone="teal", s="L"); slam("Is liye ke us ne", "koi ahmiyat nahi", ["DARD KI", "KOI AHMIYAT NAHI"], "ahmiyat", "BACHAY NE SEEKH LIYA", "04")
q("Aur jis bachay ko lage", "ahmiyat dega", "SAWAL")
full("Lekin yahan ek bohat", "ghaur se suniye", "comfort", "Zaroori baat", tone="teal"); fact("Zulm sehne wale bohat", "nahi bante", "SACH", "Zulm sehne wale aksar", "QATIL NAHI BANTE")
full("Bohat se log to ulta", "kaisa hota hai", "hands_soft", "Zyada narm dil", tone="teal", s="L"); fact("Aadhe qatilon mein", "nahi mila", "ULTA DEKHO", "Aadhe qatilon mein", "ZULM KA ZIKR NAHI")
X("Yani bachpan bhi akela", 1.6, "freeze", title="AKELA JAWAB NAHI")
# ---------- 05 LAHORE ----------
ch("To kya koi aisa case", "05", "Lahore, 1999"); full("Aur woh case kisi Hollywood", "film ka nahi", "minar", "Hollywood nahi", "Lahore", tone="red")
full("Khat mein", "jaan li hai", "letter_desk", "Ek khat, ek iqraar", tone="red", s="L"); num("ne sau bachon", "ke larke", 100, "BACHAY", "us ka apna iqraar · 6-16 saal", "red")
full("bohat se aise bachay", "rehte thay", "child_alone", "Ghar se bhaage bachay", tone="teal")
full("Police us ke ghar", "aur tasveerein", "evidence", "Saboot", "Kapre aur tasveerein", tone="red", s="L"); X("Poora mulk hil", 1.3, "freeze", title="MULK HIL GAYA")
X("Tees December ko", "pakra jata hai", "cd", cells=["Tees December", "akhbar ke daftar", "wahin se pakra"], imgs=["letter_desk", "lahore", "handcuffs"], speed=1, **{"from": 0})
q("Us ne kaha ke ek purane", "chal basi", "US KA DAWA"); slam("ke jaise us ki", "maayen royengi", ["SAU MAAYEN", "ROYENGI"], "royengi", "US KI QASAM", "LAHORE")
full("Kitni aasani se", "bana liya", "jail_cell", "Khud ko mazloom bana liya", tone="red", s="L")
X("Woh wajah nahi deta", "bahana deta hai", "cnsplit", imgs=["comfort", "jail_cell"], vals=["WAJAH", "BAHANA"], tags=["NAHI", "HAAN"], lines=["jo samjhaye", "jo bachaye"], label="DIMAGH KI CHAAL")
full("Maayen sab ki", "nahi leta", "mothers", "Badla masoom bachon se?", tone="teal")
full("Adalat ne", "maut ki saza di", "court", "Maut ki saza", tone="red", s="L"); date("lekin October 2001", "murda mila", "OCTOBER 2001 · KOTHRI MEIN MURDA")
fact("Sau ki ginti", "dafan ho gaya", "DHYAN RAHE", "100 ki ginti:", "SIRF US KA IQRAAR")
# ---------- 06 NETHERLANDS ----------
ch("Lekin ek sawal zinda", "06", "Hamdardi ka switch"); q("Aise logon ko saamne", "nahi chahte", "SAWAL")
X("Netherlands saal 2013", 2.6, "minimap", lon=5.3, lat=52.1, place="NETHERLANDS · 2013"); full("Scientists ne atharah", "scanner mein litaya", "mri_man", "18 psychopath mujrim", "Brain scanner", tone="teal")
full("Do haath ek", "pyaar se chhoote hain", "hands_soft", "Pyaar se", tone="teal", s="L"); full("Phir ek haath doosre", "dard deta hai", "hands_pain", "Dard", tone="red")
brain("Aam insaan yeh dekhe", "lagi ho", "AAM INSAAN", "DARD DEKHA = DARD MEHSOOS", ["ins", "acc", "amy"], ["on", "on", "on"], ["INSULA", "HAMDARDI", "AMYGDALA"])
brain("Psychopath mujrimon ka dimagh", "khamosh", "PSYCHOPATH MUJRIM", "KAAFI HAD TAK KHAMOSH", ["ins", "acc", "amy"], ["off", "off", "off"], ["INSULA", "HAMDARDI", "AMYGDALA"], tone="red")
q("Is dafa koshish karo", "mehsoos karo", "SCIENTISTS KA EK JUMLA")
brain("Aur kamaal ho gaya", "kam reh gaya", "KAMAAL HO GAYA", "WOHI DIMAGH JAAG UTHA", ["ins", "acc", "amy"], ["off", "off", "off"], ["INSULA", "HAMDARDI", "AMYGDALA"], flips=["khamosh dimagh jaag", "jaag utha", "Aam logon"])
full("Hamdardi ka bulb", "band tha", "bulb_off", "Bulb toota nahi", "Bas switch band", tone="teal", s="L"); full("Hamara bulb khud", "jalana parta hai", "bulb_on", "Haath barha kar jalana", tone="amber")
fact("Tasalli is liye", "mumkin hai", "TASALLI", "Shayad", "ILAJ MUMKIN HAI"); slam("ke kuch log switch", "band kar dete hain", ["BHAROSA JEETO,", "PHIR SWITCH BAND"], "band", "AUR DAR YEH", "06")
# ---------- 07 MENDOTA ----------
ch("kya is switch ko hamesha", "07", "Mendota ka tareeqa"); side("America ki riyasat Wisconsin", "samajh liya tha", "wisconsin", "R", "Mendota, Wisconsin", "NAUJAWAN MUJRIM", "Jinhein baqi jailon ne", "Na-qabil-e-ilaj samjha", tone="teal", icon="shield")
X("Aam jail ka usool", "sakht saza", "cnsplit", imgs=["prison", "treatment"], vals=["SAZA", "INAAM"], tags=["AAM JAIL", "MENDOTA"], lines=["bura = aur saza", "achha = chhota inaam"], label="DO RAASTE")
full("Mendota ne ulta raasta", "chhota sa inaam", "reward", "Chhota sa inaam", tone="amber")
X("Ek jaiza kehta hai", "kam thi", "ledger", label="DOBARA JURM", value=50, hi="FEESAD SE BHI KAM", sub="doosron ke muqable · aadhe se kam", **{"from": 0})
full("Woh farishte nahi", "bach gayin", "treatment", "Jaanein bach gayin", tone="teal", s="L")
full("America mein serial killers", "tezi se giri", "cases_drop", "70-80s: urooj", "Phir tezi se giri", tone="amber")
full("Maahireen kehte hain", "1.0", "cctv", "Cameras", tone="teal", s="L") if False else full("Maahireen kehte hain", "DNA", "cctv", "Cameras, DNA", tone="teal", s="L")
full("mobile phones aur zyada", "mushkil kar diya", "mobile", "Shikar mushkil", tone="teal")
# ---------- 08 RAAZ ----------
ch("Lekin abhi sab se bara", "08", "Scan kis ka tha?"); full("Shuru mein maine ek scan", "baat ki thi", "scan_dark", "Wohi scan", tone="red")
full("Fallon ne us scan", "ghalti hui hai", "desk_scans", "Code check", "Machine ki ghalti?", s="L")
slam("Woh scan us ka apna", "apna tha", ["WOH SCAN", "FALLON KA APNA THA"], "apna", "KOI GHALTI NAHI", "2005")
side("Jo aadmi saalon se", "jaisa nikla", "scan_dark", "R", "James Fallon", "QATILON KE DIMAGH PARHTA THA", "Apna dimagh unhi jaisa", tone="red", icon="eye")
full("Us ke khandan ke shajre", "ilzam tha", "old_tree", "Khandan ka shajra", "Qatal ke ilzam", tone="red", s="L"); fact("apni hi maa ke qatal", "phansi hui thi", "SHAJRE MEIN", "Maa ke qatal par", "PHANSI")
fact("Genes ke test mein", "mil gayin", "GENE TEST", "Wahan bhi", "KHATRE KI NISHANIYAN")
brain("Dimagh wohi", "kyun nahi bana", "DIMAGH WOHI. KHOON WOHI.", "PHIR QATIL KYUN NAHI?", ["pfc", "acc", "amy"], ["off", "off", "off"], ["ZAMEER", "HAMDARDI", "QABOO"], tone="red")
full("Woh professor bana", "Baap bana", "dad_kid", "Professor. Shohar. Baap.", tone="teal"); q("Usay bachpan mein pyaar", "bacha liya", "FALLON KA JAWAB")
full("Barood maujood tha", "kabhi nahi lagi", "gunpowder", "Barood tha, chingari nahi", tone="amber", s="L")
X("Thora dimagh", "apna faisla", "cnsplit", imgs=["brain", "child_alone"], vals=["DIMAGH", "BACHPAN"], tags=["THORA KHOON", "AAKHIR MEIN: FAISLA"], lines=["qudrat", "zindagi"], label="KOI EK WAJAH NAHI")
full("Gene bandooq bhar", "zindagi dabati hai", "gun_load", "Gene bandooq bharta hai", "Trigger zindagi dabati hai", tone="red")
full("Is liye agar aap ke ghar", "laga lijiye", "hug_home", "Aaj gale laga lijiye", tone="amber", s="L")
END_AT = 1e5

END = {"lines": ["DIMAGH", "BACHPAN", "PYAAR"], "title": "QATIL", "sub": "KYUN BANTE HAIN?"}
SILENCE_HITS = []
DROPS = list(_D) + [(455.64, 455.87)]  # quote ke baad khamoshi
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("02", "documentary-discover.mp3", .075), ("04", "sad-fallen.mp3", .07), ("05", "dark-unforgiven.mp3", .07), ("06", "mystery-echoes.mp3", .075), ("07", "documentary-discover.mp3", .075), ("08", "sad-fallen.mp3", .07)]
_M = [(_at[n], f, v) for n, f, v in _M if n in _at]
MUSIC = [{"at": a, "dur": (_M[i + 1][0] - a if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (a, f, v) in enumerate(_M)]
INSERTS = [
 {"at": 336.0, "vs": 336.0, "key": "vo1", "text": "Woh Lahore ka hai. December 1999. Lahore mein police aur ek akhbar ko ek khat milta hai. Likhne wale ka naam hai Javed Iqbal.", "kind": "full", "img": "lahore", "title": "Lahore · December 1999", "sub": "Ek khat", "tone": "red"},
 {"at": 607.9, "vs": 596.0, "key": "vo2", "text": "ke us ek lamhe ne kya kuch rok diya. Video achhi lagi ho to like karein, aur channel ko subscribe kar lein. Apna khayal rakhiye.", "kind": "full", "img": "hug_home", "title": "Ek lamha", "sub": "Apna khayal rakhiye", "tone": "amber"},
]
BG = {"brain", "side", "full", "stageC", "chapter", "freeze", "cnslam", "cnsplit", "cd", "depth"}
EVENTS.sort(key=lambda e: e["at"])
for a, b in zip(EVENTS, EVENTS[1:]):
    if a["at"] + a["dur"] > b["at"]: a["dur"] = round(b["at"] - a["at"], 3)
if __name__ == "__main__":
    import os
    print("NAHI MILE:", MISS)
    for e in EVENTS:
        if e["dur"] < .8: print("chhota", e["kind"], e["at"], e["dur"], e.get("title"))
        for i in [e.get("img")] + e.get("imgs", []):
            if i and not os.path.exists(f"public/v1217img/{i}.jpg"): print("NO IMG", i)
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
