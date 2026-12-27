"""v1221 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1221_lines import LINES, DROPS as _D
AMBER = "2026 2036 2040 2008 2021 2024 2023 1923 musk elon altman openai chatgpt agi imf goldman sachs pakistan yap palau rai germany zimbabwe kenya givedirectly trillion crore feesad bharosa robot robots ai credits compute universal high basic income x hunar zameen waqt tawajjo izzat shohrat pehchan".split()
RED = "hitler maut bhooke raakh khatra qaid deewar tsunami berozgari bekaar ghurbat ghusse qarz mehngai daraar band".split()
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
CHAPTERS = [{"at": 0, "name": "00 · 2036 KA DAAWA"}]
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

# ---------- HOOK ----------
date("July 2026", 1.6, "JULY 2026")
full("ameer tareen tech founder", "interview de rahe hain", "musk", "Elon Musk", "Duniya ka sab se ameer aadmi", tone="amber")
slam("Meri prediction hai", "maayne nahi rakhega", ["2036 MEIN PAISA", "MAAYNE NAHI RAKHEGA"], "2036 maayne", "ELON MUSK · 2026", "PREDICTION")
full("Jis ke liye log pardes", "rishte todte hain", "migrant", "Paise ke liye pardes", tone="teal", s="L")
fact("Woh paisa sirf das", "bekaar", "SIRF 10 SAAL", "Woh paisa", "BEKAAR?")
card("To phir aap ki tankhwah", "laga kar khareeda", "Aap ka kya hoga?", "SAWAL", "Tankhwah? Bank balance?", "Abba ka plot?", tone="red", icon="question")
split("Agar paisa hi nahi", "ghareeb kaun", ["skyscraper", "farmer"], ["?", "?"], ["AMEER KAUN", "GHAREEB KAUN"], ["paisa na raha to", "paisa na raha to"], "BARA SAWAL")
full("Ya AI ki wajah", "ho sakta hai", "humanoid", "2040 tak sach?", "AI ka daur", tone="teal")
fact("Aaj is video mein", "teh tak jayenge", "AAJ", "Is sawal ki", "TEH TAK")
# ---------- 01 ----------
ch("Pehle yeh samjho", "01", "Hawa mein nahi")
full("Goldman Sachs duniya", "ek hai", "goldman", "Goldman Sachs", "Duniya ka bara bank", tone="amber", s="L")
num("takreeban tees crore", "zad mein hain", 30, "CRORE NAUKRIYAN", "AI automation ki zad mein")
full("IMF jis ke darwaze", "baar baar jaata hai", "imfhq", "IMF", "Pakistan bhi baar baar", tone="teal")
pct("kehta hai ke duniya ki", "saath feesad", "AI SE MUTASIR NAUKRIYAN", [40, 60], ["DUNIYA", "AMEER MULK"], ["chalees feesad", "saath feesad"], "IMF Staff Discussion Note · Jan 2024")
side("Feb 2026 mein IMF", "tsunami kaha", "georgieva", "R", "Kristalina Georgieva", "IMF KI SARBARAH", "Mazdooron ke liye", "AI = tsunami", tone="red", icon="question")
full("ChatGPT banane", "warning likhi thi", "openai", "OpenAI", "Investors ke agreement mein warning", tone="amber", s="L")
X("ke AGI ke baad", 2.4, "glossary", title="AGI", sub="Insaan jitni zaheen AI", side="R")
q("Paisa lene wale khud", "na rahe", "OPENAI KA AGREEMENT")
fact("To kya sach mein", "hone wala hai", "SAWAL", "Kya paisa", "KHATAM HONE WALA HAI?")
# ---------- 02 ----------
ch("Paisa asal mein hai kya", "02", "Paisa hai kya?")
full("Aap kahoge note", "Bank balance", "coins", "Note, sikka, bank balance", tone="teal")
X("Prashant Mahasagar", 2.6, "minimap", lon=138.1, lat=9.5, place="YAP · PRASHANT MAHASAGAR", speed=160)
full("Sadiyon pehle yahan", "jaate the", "outrigger", "400 km samandar", "Yap se Palau tak", tone="teal", s="L")
full("bare bare gol pathar", "Kai tan wazni", "raistone", "Rai: pathar ka paisa", "12 feet tak bare", tone="amber")
full("Phir woh in pattharon", "Jaan ka khatra", "pacific", "Mahinon ki mehnat", "Jaan ka khatra", tone="red", s="L")
X("In pattharon ko rai", 2.2, "glossary", img="raistone", title="Rai", sub="Yap ka pathar wala paisa", side="R")
full("Sab se bare pathar", "badal gaya hai", "yap", "Pathar wahin, maalik badla", tone="teal")
slam("Paisa ek bharosa hai", "kiya hua hai", ["PAISA CHEEZ NAHI", "PAISA BHAROSA HAI"], "bharosa", "YAP KA SABAQ", "SACH")
full("Aap ki jeb wala note", "qeemat hai", "money", "Sirf kaaghaz ka tukra", "Qeemat = sab ka maan'na", tone="amber", s="L")
# ---------- 03 ----------
ch("Saal 1923 Germany", "03", "Paise ki maut")
full("Pehli jang-e-azeem", "qarz tha", "reichsbank", "Bhaari qarz", "Germany · 1923", tone="red")
fact("Hukoomat ne hal nikala", "Aur chhaapo", "HAL", "Aur note chhaapo.", "AUR CHHAAPO")
split("Jang se pehle", "upar chala gaya", ["papiermark", "weimar"], ["4", "1 TRILLION+"], ["JANG SE PEHLE", "NOVEMBER 1923"], ["mark = 1 dollar", "mark = 1 dollar"], "GERMANY")
full("Log tankhwah suitcase", "nahi milta", "weimar", "Suitcase mein tankhwah", "Rehri bhar notes", tone="amber", s="L")
led("Ek student ne yaad", "ka ho chuka tha", "EK CUP COFFEE", 7000, "7000", "Pehla cup 5000 mark · doosra 7000", tone="red")
full("Logon ki saari umar", "raakh ban gayi", "papiermark", "Bachat raakh", tone="red")
side("Aur is ghusse aur ghurbat", "Hitler", "hitler", "L", "Adolf Hitler", "GHUSSA + GHURBAT", "Is se taqat mili", tone="red", icon="question")
X("Ab aate hain 2008", 2.4, "minimap", lon=29.15, lat=-19.0, place="ZIMBABWE · 2008", speed=160)
num("Wahan mehngai saal", "pohanch gayi", 23, "CRORE % MEHNGAI", "Zimbabwe · 2008", tone="red")
fact("Qeematein har pachees", "rahi theen", "HAR 25 GHANTE", "Qeematein", "DOUBLE")
full("Hukoomat ne sau trillion", "sab se bara note", "zimdollar", "100 trillion dollar note", "Duniya ka sab se bara", tone="amber", s="L")
full("Aur ek akhbaar ne likha", "gaariyon ki thi", "bread", "Ek double roti", "= 10 saal pehle ki 12 gaariyan", tone="red")
slam("Log arab-pati the", "bhooke the", ["ARAB-PATI", "AUR BHOOKE"], "bhooke", "ZIMBABWE 2008", "PAISE KI MAUT")
q("Jab bharosa jaata hai", "ban jaata hai", "SABAQ")
# ---------- 04 ----------
ch("AI wala khatra", "04", "Ulta khatra")
fact("Is dafa masla yeh", "hi na rahe", "ULTA", "Mehnga nahi,", "ITNA SASTA")
full("Ek shirt ki qeemat", "transport hai", "cotton", "Kapas, bijli, transport", tone="teal", s="L")
full("Lekin sab se bara hissa", "deni parti hai", "tailor", "Sab se bara hissa", "Insaan ki mehnat", tone="amber")
full("Ab socho ke yeh saari", "Din raat kaam", "robotarm", "Na thakan, na chutti", "Na tankhwah", tone="teal", s="L")
side("OpenAI ke CEO", "zero ki taraf", "altman", "R", "Sam Altman", "OPENAI CEO · 2021", "Mazdoori ki qeemat", "Zero ki taraf", tone="amber", icon="brain")
card("ek aisi duniya jahan", "aadha sasta ho jaye", "Har 2 saal: aadha", "ALTMAN KI TASVEER", "Ghar, taaleem", "Khana, kapre", s="L", tone="teal", icon="brain")
full("Woh kehte hain ke jab robot", "na kar sake", "factory", "Itna maal, itni services", tone="amber")
q("Cheezein hi har taraf", "kis kaam ka", "MUSK")
fact("Agar sab kaam robot", "kamaye ga kaise", "MUSHKIL SAWAL", "Insaan kamaye ga", "KAISE?")
# ---------- 05 ----------
ch("Musk ke paas is ka jawab", "05", "Universal High Income")
side("Universal HIGH Income", "checks bheje", "musk", "R", "Universal HIGH Income", "ELON MUSK · APRIL 2026", "X par post", "Sab ko checks", tone="amber", icon="question")
fact("Yeh post karorron", "dekhi", "X", "Yeh post", "KARORON NE DEKHI")
split("Yaad rakhna woh basic", "achhi zindagi", ["bank", "beachhouse"], ["BASIC", "HIGH"], ["SIRF GUZAARA", "ACHHI ZINDAGI"], ["nahi", "haan"], "MUSK KA FARQ")
side("Un ka idea thora", "Basic Compute ho", "altman", "L", "Sam Altman", "2024", "Universal Basic", "COMPUTE", tone="teal", icon="brain")
full("balki AI ki taqat", "kisi ko de do", "datacenter", "AI ki taqat ka hissa", "Istemaal, becho, ya do", tone="teal")
paper("Kenya mein ek idara", "dollar de raha hai", "Universal Basic Income: Short-Term Results from a Long-Term Experiment in Kenya", "Working paper · 2023", "A. Banerjee, M. Faye, A. Krueger, P. Niehaus, T. Suri", "GiveDirectly · 12 saal UBI", "Log kahil nahi hue: karobaar aur bachat barhi", "kahil", "amber")
full("Ulta karobaar shuru", "kamane lage", "farmer", "Karobaar, bachat, kamaai", tone="amber", s="L")
q("Magar is khoobsurat", "bari daraar hai", "LEKIN")
# ---------- 06 ----------
ch("Chalo ek lamhe", "06", "2040 ki subah")
full("Aap subah uthte ho", "kar raha hai", "robotarm", "Naukri robot ke paas", tone="teal", s="L")
full("Lekin phone par ek message", "aa gaye hain", "smartphone", "Is mahine ke AI credits", tone="amber")
card("Pehla rasta", "nahi sota", "Rasta 1: Jannat", "2040", "Robot khana, ghar, ilaaj", "Credits sab ko barabar", tone="teal", icon="brain")
card("Doosra rasta digital", "currency par kaam kar rahe hain", "Rasta 2: Digital qaid", "130 MULK", "Apni digital currency", "Note khatam", s="L", tone="red", icon="question")
full("agar aap ki saari rozi", "aur rasta", "cbdc", "Ek button par rozi", "Credits band", tone="red")
card("Teesra rasta deewar", "guzaara karti hai", "Rasta 3: Deewar", "KUCH COMPANIYAN", "Robot unke paas", "Baaqi duniya tukron par", tone="red", icon="question")
X("Musk ke apne plan", 2.4, "face", img="musk", title="Elon Musk", sub="Checks kis ke tax se?", side="R")
fact("Yani faasla aur barh", "sakta hai", "PAKISTAN JAISE MULK", "Faasla", "AUR BARH SAKTA HAI")
# ---------- 07 ----------
ch("jo yeh khwab dikhane", "07", "Jo kam rahega")
full("Maan lo robot har cheez", "Sab kuch", "humanoid", "Robot sab bana dein", tone="teal", s="L")
fact("Robot nayi zameen", "bana sakta", "ZAMEEN", "Robot nayi zameen", "NAHI BANA SAKTA")
full("Aap ke din mein chaubees", "zyada nahi hoga", "hourglass", "Waqt: sirf 24 ghante", tone="teal", s="L")
fact("Tawajjo", "sab kuch ho", "KAMI", "Jab sab ke paas sab kuch,", "TAWAJJO")
side("khud maante hain", "kami nahi hogi", "musk", "R", "Elon Musk", "DEC 2023 · X", "Koi kami nahi", "Siwaye jo hum kam maanein", tone="amber", icon="question")
# ---------- 08 ----------
ch("Aur jis cheez se hisaab", "08", "Paisa marega nahi")
date("Yaad hai shuru mein", "maayne nahi rakhega", "ELON MUSK · 2036")
card("Paisa pathar se sikka", "le lega", "Paisa ki shaklein", "SAFAR", "Pathar → sikka → kaaghaz", "Screen → credit / compute", tone="amber", icon="brain")
slam("Asal sawal yeh hai", "maalik kaun hoga", ["ROBOTS KA MAALIK", "KAUN HOGA?"], "maalik", "ASAL SAWAL", "2040")
full("Aur jis ke paas sirf credits", "diya jaye", "wealth", "Jitna diya jaye", tone="red", s="L")
# ---------- 09 ----------
ch("Yap ke log jaante", "09", "Sabaq")
full("Germany aur Zimbabwe", "raakh hai", "zimbabwe", "Bharosa toota, kaaghaz raakh", tone="red")
slam("paisa khatam nahi hota", "haath badalta hai", ["PAISA KHATAM NAHI HOTA", "SIRF HAATH BADALTA HAI"], "haath", "2040 KA SABAQ", "SABAQ")
fact("Isliye aaj seekhna", "hunar hoga", "KAL KI DAULAT", "Note nahi,", "HUNAR")
X("channel subscribe", 3.0, "sub")
END_AT = 1e5
SILENCE_HITS = []
import json as _j
_N = [f.split("_")[0] for f in _j.load(open("cloudprep/v1221.order.json"))]
def pos(n): return _N.index(str(n)) * 8.0
DROPS = list(_D) + [(44.58, 45.09), (226.49, 226.79), (395.26, 395.48), (535.49, 535.78)]  # check ki khamoshi
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("01", "documentary-discover.mp3", .075), ("03", "dark-unforgiven.mp3", .07), ("04", "tech-cyberpunk-city-2.mp3", .065), ("06", "mystery-fragments-of-bangkok.mp3", .07), ("07", "curiosity-staring-at-night-sky.mp3", .07), ("09", "documentary-discover.mp3", .08)]
MUSIC = [{"at": _at[n], "dur": (_at[_M[i + 1][0]] - _at[n] if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (n, f, v) in enumerate(_M)]
INSERTS = [
 {"key": "vo1", "at": 455.9, "text": "kis ke tax se aayenge. Aur hum jaise mulk? IMF khud kehta hai ke ghareeb mulkon mein AI ka asar shayad der se aaye,", "vis": [(0, {"kind": "full", "img": "imfhq", "title": "Ghareeb mulk", "sub": "AI ka asar der se", "tone": "teal", "side": "R"})]},
 {"key": "vo2", "at": 471.95, "text": "jo koi robot zyada nahi bana sakta. Zameen. Samandar ke kinare wala ghar duniya mein mehdood hai. Islamabad ke Margalla ke saamne wali jagah", "vis": [(0, {"kind": "full", "img": "beachhouse", "title": "Zameen", "sub": "Samandar ka kinara mehdood", "tone": "amber", "side": "L"}), (0.62, {"kind": "full", "img": "islamabad", "title": "Margalla ke saamne", "sub": "Islamabad", "tone": "teal", "side": "R"})]},
 {"key": "vo3", "at": 487.9, "text": "to log us cheez ke peeche bhagenge jo sirf kuch ke paas ho. Izzat. Shohrat. Pehchan. Aur mazedaar baat yeh hai ke yeh baat Musk", "vis": [(0, {"kind": "full", "img": "skyscraper", "title": "Izzat, shohrat, pehchan", "sub": "Jo sirf kuch ke paas ho", "tone": "amber", "side": "L"})]},
 {"key": "vo4", "at": 495.95, "text": "hum khud kam qarar dein. Yahi asal raaz hai. Jab tak duniya mein ek bhi cheez kam hai, insaan us ka hisaab rakhega.", "vis": [(0, {"kind": "full", "img": "gold", "title": "Kami = hisaab", "sub": "Yahi asal raaz", "tone": "amber", "side": "L"})]},
]
BG = {"brain", "side", "full", "stageC", "chapter", "freeze", "cnslam", "cnsplit", "cd", "depth", "sizewar", "eggscale", "bars", "loop", "paper", "pct", "dots", "eog"}
EVENTS.sort(key=lambda e: e["at"])
for a, b in zip(EVENTS, EVENTS[1:]):
    if a["at"] + a["dur"] > b["at"]: a["dur"] = round(b["at"] - a["at"], 3)
HID = []
for e in EVENTS:
    if e["kind"] in BG and any(e["at"] < b and e["at"] + e["dur"] > a for a, b in HID): e["nobub"] = True
for a, b in HID:  # do scene ke beech speaker ki jhalak nahi
    hs = [e for e in EVENTS if e["kind"] in BG and e["at"] < b and e["at"] + e["dur"] > a]
    assert hs and hs[0]["at"] <= a + 0.3, (a, hs[:1])
    for x, y in zip(hs, hs[1:]): x["dur"] = round(y["at"] - x["at"], 3)
    if hs[-1]["at"] + hs[-1]["dur"] < b: hs[-1]["dur"] = round(b - hs[-1]["at"], 3)
if __name__ == "__main__":
    import os
    print("NAHI MILE:", MISS)
    for e in EVENTS:
        if e["dur"] < .8: print("chhota", e["kind"], e["at"], e["dur"], e.get("title"))
        for i in [e.get("img")] + e.get("imgs", []):
            if i and not i.startswith("mx_") and not os.path.exists(f"public/v1221img/{i}.jpg"): print("NO IMG", i)
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
