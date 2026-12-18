"""v1216 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1216_lines import LINES, DROPS as _D
AMBER = "2017 2014 1400 2023 5000 270 2011 1300 2016 13401 2026 12 2030 1963 75 15 3 600 99 55 2 hawaii kauai zealand argentina switzerland bunker tunnel nda sirf baarah din insaaniyat bharosa agi raaz jawab shelter pandrah".split()
RED = "event tabahi khatam dar jung nuclear bimari hack raakh khatra thief chor qayamat doobne bekaar bhooke missile collar mazaq".split()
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
CHAPTERS = [{"at": 0, "name": "00 · REGISTAN, 2017"}]
def ch(a, n, t):
    k = len(EVENTS); X(a, 1.15, "chapter", num=n, title=t)
    if len(EVENTS) > k: CHAPTERS.append({"at": EVENTS[-1]["at"], "name": f"{n} · {t.upper()}"})
PORTRAIT = {"rushkoff", "zuck", "thiel", "hoffman", "trump", "karenhao"}  # chehra upar, naam neeche
def side(a, b, img, s, title, sub, *l, tone="teal", icon="question", **k): X(a, b, "side", img=img + "_p" if img in PORTRAIT else img, side=s, title=title, sub=sub, lines=list(l), tone=tone, icon=icon, **k)
def full(a, b, img, title, sub=None, tone="amber", s="R", **k): X(a, b, "full", img=img, title=title, sub=sub, tone=tone, side=s, **k)
def face(a, b, img, title, sub, s="R"): X(a, b, "face", img=img, title=title, sub=sub, side=s)
def slam(a, b, lines, hi, sub, label): X(a, b, "cnslam", lines=lines, hi=hi, sub=sub, label=label)
def fact(a, b, label, text, hi): X(a, b, "fact", label=label, text=text, hi=hi)
def num(a, b, v, label, sub, tone="amber"): X(a, b, "counter", value=v, label=label, sub=sub, tone=tone, side="R")
def q(a, b, by): X(a, b, "quote", by=by)
def date(a, b, t): X(a, b, "date", text=t)
# ---------- HOOK ----------
date("Saal 2017", 1.2, "SAAL 2017"); full("Ek registan", "private resort", "resort_ai", "Registan ke beech", "Luxury private resort")
fact("Fee itni", "ban jaye", "FEE", "Ek lecture ki qeemat:", "AADHE SAAL KI TANKHWAH")
face("Professor ka naam", "mashhoor tha", "rushkoff", "Douglas Rushkoff", "Professor, author")
full("kamre mein sirf", "se paanch", "five", "Sirf 5 aadmi", "Duniya ke sab se ameer log", s="L")
slam("The Event", "kaise rakhun", ["GUARDS KO", "QAABU KAISE KARUN?"], "qaabu", "ASAL SAWAL", "THE EVENT")
full("Jin logon", "cheez hai", "jet", "Sab kuch hai"); X("kis cheez se dar", "rahe hain", "freeze", title="DAR KIS CHEEZ KA?")
full("Aur agar sab", "kaam aayega", "cashfloor", "Paisa kis kaam ka?", tone="red", s="L"); q("Is sawal ka jawab", "ud gaye", "PROFESSOR")
# ---------- 01 ----------
ch("Pehle yeh samajh", "01", "The Event"); full("jin ki apps", "mein hain", "phone", "Aapke phone mein", tone="teal")
full("Jin ke paas private jets", "jets hain", "jet", "Private jet"); full("private islands hain", 1.3, "island", "Private island", tone="teal", s="L")
full("zameen khod rahe", "rahe hain", "excavator", "Zameen khod rahe hain"); full("Concrete daal rahe", "rahe hain", "concrete", "Concrete", tone="teal", s="L")
full("Mulkon ki shehriyat", "rahe hain", "passport", "Shehriyat khareedna"); full("Door daraaz", "bana rahe hain", "tunnel_ai", "Khufia ghar", tone="red", s="L")
side("Rushkoff ne baad", "code word tha", "rushkoff", "R", "The Event", "EK CODE WORD", "Koi bhi aisi tabahi", "Jo sab kuch gira de", tone="red", icon="warn")
full("Mausam ki tabahi", 1.2, "storm", "Mausam", tone="red"); full("khaane ki kami", 1.1, "drought", "Khaane ki kami", s="L"); full("aisi bimari", "ruke na", "virus", "Bimari", tone="red")
full("nuclear jung", 1.1, "nuke", "Nuclear jung", tone="red", s="L"); full("koi aisa computer hack", "band kar de", "hacker", "Computer hack", tone="teal")
fact("Yeh sirf yeh pooch", "khud kaise bachenge", "ASAL BAAT", "Tabahi se nahi,", "BACHNE KA SAWAL")
# ---------- 02 HAWAII ----------
ch("Hawaii mein ek", "02", "Hawaii ka raaz"); X("jazeera hai Kauai", 3.2, "glossary", img="kauai", title="Kauai", sub="Hawaii · satellite se", side="L")
full("Hara bhara", "ghira hua", "napali", "Kauai", "Hawaii, America", tone="teal"); date("Yahan 2014", "shuru hua", "2014 · KO'OLAU RANCH")
side("Maalik the", "tech founder", "zuck", "R", "Mark Zuckerberg", "FACEBOOK KE FOUNDER", "Ko'olau Ranch, Kauai", tone="amber", icon="eye")
num("Zameen takreeban 1,400", "sama jaayein", 1400, "ACRE", "kai gaon sama jaayein"); full("chhe foot oonchi", "dekh sake", "wall", "6 foot oonchi deewar", s="L")
date("Phir December 2023", "Wired magazine", "DEC 2023 · WIRED MAGAZINE")
X("Do bade mansions", "concrete se bhara hua", "depth", cells=["Do bade mansions", "Un se ek tunnel", "zameen ke neeche", "Apni bijli", "Darwaza metal"], title="KO'OLAU RANCH · ANDAZAN NAQSHA", sub="ZAMEEN KE NEECHE", imgs=["napali", "tunnel_ai", "bo_bunker", "pantry", "gu_door"], lines=["2 MANSION", "TUNNEL", "5,000 SQ FT PANNAH GAAH", "BIJLI + KHAANA", "METAL + CONCRETE DARWAZA"])
X("lagat 270 million", "se zyada", "ledger", label="ZAMEEN + TAMEER", value=270, hi="MILLION DOLLAR", sub="Ko'olau Ranch · se zyada", **{"from": 0})
side("carpenters aur electricians", "NDA sign karwaya gaya", "carpenter", "L", "NDA", "RAAZ RAKHNE KA MUAHIDA", "Andar kya ban raha hai?", "Batana mana hai", tone="red", icon="shield")
X("khufia bunker hai", "jaisa shelter hai", "stageC", img="zuck_s", side="L", title="Nahi, chhota sa shelter", sub="Basement jaisa")
slam("Basement ke liye", "karwata hai", ["BASEMENT KE LIYE", "NDA KAUN KARWATA HAI?"], "nda", "AAP KHUD SOCHO", "HAWAII")
# ---------- 03 THIEL ----------
ch("Asal kahani to", "03", "12 din ki shehriyat"); side("Ek billionaire", "mein se ek", "thiel", "R", "Peter Thiel", "PAYPAL KE CO-FOUNDER", "Facebook ke shuru ke investor", tone="amber", icon="eye")
num("1,300 se zyada", "padte hain", 1300, "DIN SE ZYADA", "aam aadmi ke liye, 5 saal mein", "teal"); date("ko 2011 mein", "mil gayi", "2011 · NEW ZEALAND")
X("Sirf baarah din", 2.6, "cnsplit", imgs=["nz", "queenstown"], vals=["1,300+", "12"], tags=["AAM AADMI", "THIEL"], lines=["din lazmi", "din guzaare"], label="SHEHRIYAT")
X("New Zealand hi kyun", 3.2, "minimap", lon=172.5, lat=-41, place="NEW ZEALAND"); full("Bade mulkon se door", "ugaane wala mulk", "queenstown", "Sab se door", "Apna khaana khud ugata hai", tone="teal")
side("LinkedIn ke co-founder", "raaz khola", "hoffman", "L", "Reid Hoffman", "LINKEDIN KE CO-FOUNDER", "Raaz khud khola", tone="teal", icon="eye")
num("takreeban aadhe log", "apocalypse insurance", 50, "FISAD (TAKREEBAN)", "super ameer log"); X("qayamat ka beema", 2.2, "glossary", img="fallout", title="Apocalypse insurance", sub="Qayamat ka beema", side="L")
q("main New Zealand", "raha hoon", "AMEER AADMI KA ISHAARA"); X("Wink wink", 0.9, "freeze", title="WINK WINK")
side("2016 ke American", "ek hafte mein", "trump", "R", "Donald Trump", "2016 · ELECTION KI JEET", "Sirf ek hafte mein...", tone="red", icon="clock")
X("13,401 Americans", "registration karwai", "ledger", label="NEW ZEALAND JAANE MEIN DILCHASPI", value=13401, hi="AMERICANS", sub="Sirf 1 hafta · 2016", **{"from": 0})
fact("aam hafte se", "zyada thi", "FARQ", "Aam hafte se", "17 GUNA ZYADA"); full("doosre kone", "ja pahunche", "earth", "Doosra kona", tone="red", s="L")
# ---------- 04 ----------
ch("2026 mein unhone", "04", "Teesri jung shuru?"); full("Los Angeles", 1.1, "losangeles", "Los Angeles"); full("Miami ke ghar", "chhode", "miami", "Miami", tone="teal", s="L")
full("shehar Buenos Aires", 2.4, "buenos", "Buenos Aires", "Argentina"); num("12 million dollar", "khareed liya", 12, "MILLION DOLLAR", "ka ek mahal")
full("safaid naqaab pehen", "jama hue", "masks", "Safaid naqaab", "September 2026", tone="red", s="L"); slam("Peter Thief", "Peter chor", ["PETER THIEF", "YANI PETER CHOR"], "thief chor", "POSTER PAR LIKHA THA", "BUENOS AIRES")
side("Martin Varsavsky", "kar rahe hain", "varsavsky", "R", "Martin Varsavsky", "TECH ENTREPRENEUR", "Argentina mein ranch", tone="teal", icon="eye"); date("August 2026 mein", "Financial Times", "AUG 2026 · FINANCIAL TIMES")
q("Pehle hi", "khinch chuki hain", "MARTIN VARSAVSKY"); full("nuclear dhamakon ki", "door hai", "mushroom", "Raakh se door", tone="red"); full("yahan itna khaana", "chal sake", "argentina", "Khaana aur energy", "Argentina", tone="teal", s="L")
fact("jung shuru ho", "chuki hai", "KHULE AAM", "Keh rahe hain:", "JUNG SHURU HO CHUKI"); q("Asal dar woh", "bana rahe hain", "ASAL DAR")
# ---------- 05 AI ----------
ch("Yeh shakhs", "05", "Jo bana rahe, wohi dar"); face("co-founders mein se", "se ek", "ilya", "Ilya Sutskever", "OpenAI ke co-founder"); full("Yani sab se bade AI", "mein se ek", "openai", "OpenAI", "ChatGPT ki company", tone="teal")
side("Journalist Karen Hao", "bana lega", "karenhao", "L", "Karen Hao", "JOURNALIST · KITAAB", "Ilya ko yaqeen tha:", "AGI bahut jald", tone="amber", icon="eye")
X("AGI yani aisi", "samajhdar ho", "glossary", img="agi", title="AGI", sub="Insaan jitni samajhdar machine", side="L")
slam("AGI release karne", "zaroor banayenge", ["AGI SE PEHLE", "BUNKER ZAROOR BANAYENGE"], "bunker", "ILYA · KAREN HAO KI KITAAB", "OPENAI")
full("khud AI bana", "raha hai", "ilya_full", "Khud AI bana raha hai", "Ilya Sutskever"); full("zameen ke neeche chhupne", "jagah chahiye", "tunnel_ai", "Chhupne ki jagah", tone="red", s="L")
fact("Jo log din", "bana rahe hain", "AJEEB HISSA", "Jo bana rahe hain,", "WOHI DAR RAHE HAIN")
full("Ek taraf jung", 1.1, "mushroom", "Ek taraf jung", tone="red"); full("Doosri taraf aisi", "kya karegi", "agi", "Doosri taraf AI", tone="teal", s="L"); full("woh khud apne", "bana rahe hain", "bo_bunker", "Beech mein yeh log", "Apne bunker mein")
# ---------- 06 BAZAAR ----------
ch("America ki state Kansas", "06", "Qayamat ka bazaar"); full("missile silo hai", "khada hota tha", "silo", "Missile silo", "Cold War ka zamana", tone="red"); full("Aaj yahan luxury", "Survival Condo", "condo", "Survival Condo", "Aaj: luxury flats")
X("pandrah manzil gehri", "sab kuch", "depth", cells=["pandrah manzil gehri", "75 log", "Swimming pool", "gym", "cinema"], value=15, title="SURVIVAL CONDO · KANSAS", sub="MANZIL NEECHE", imgs=["silo", "condo", "pool", "gym", "cinema"], lines=["9 FOOT MOTA CONCRETE", "75 LOG · 5 SAAL", "SWIMMING POOL", "GYM", "CINEMA"])
X("Aadhi manzil ki", "3 million dollar", "cnsplit", imgs=["condo", "silo"], vals=["$1.5M", "$3M"], tags=["AADHI MANZIL", "POORI MANZIL"], lines=["15 lakh dollar", "30 lakh dollar"], label="SURVIVAL CONDO")
side("Vivos naam ki", "rakhe hain", "igloo", "L", "Vivos", "SOUTH DAKOTA", "Takreeban 600 fauji bunker", "Doosri Jung-e-Azeem ke", tone="amber", icon="shield")
num("99 saal ki", "dollar ki hai", 55, "HAZAAR DOLLAR", "99 saal ki lease"); fact("doctor ya engineer", "mil sakta hai", "MAZEDAAR", "Hunar hai to", "DISCOUNT BHI")
side("Atlas Survival Shelters", "bunker becha", "tunnel_ai", "R", "Atlas Survival Shelters", "RON HUBBARD · DEC 2026", "Aaj hi ek bunker becha", "Takreeban 2 million dollar", tone="amber", icon="warn")
full("jaise Titanic par", "elaan kar de", "titanic", "Titanic"); full("jahaz doobne wala", "wala hai", "sinking", "Jahaz doobne wala hai", tone="red", s="L"); full("Achanak har kisi", "jacket chahiye", "lifejacket", "Life jacket chahiye", tone="teal")
full("Khaana jama ho", "ho gaya", "pantry", "Khaana jama", s="L"); q("Lekin ek cheez", "rahi thi", "MASLA")
# ---------- 07 GUARD ----------
ch("Wapas chalte hain", "07", "Guard ka sawal"); full("registan wale kamre", "kamre mein", "five", "Wohi kamra"); slam("Main apne guards", "kaise rakhun", ["GUARDS KO", "QAABU KAISE KARUN?"], "qaabu", "WOHI SAWAL", "THE EVENT")
face("hathiyar band guards", "chahiye honge", "gu_face", "Security guard", "Bunker ki hifazat")
full("Jab duniya khatam", "mein doge", "gu_door", "Tankhwah kis cheez mein?"); full("Paisa to bekaar", "chuka hoga", "cashfloor", "Paisa bekaar", tone="red", s="L")
X("Aur agar guards", "kaun rokega", "stageC", img="gu_turn", side="R", title="Zaroorat hi nahi?", sub="Phir kaun rokega"); X("naya leader", "chun lenge", "freeze", title="NAYA LEADER?")
full("Khaane ke godaam", "pata ho", "padlock", "Hal 1: Taale", "Code sirf boss ke paas"); full("Guards ke gale", "daal do", "collar", "Hal 2: Collar", "Guards ke gale mein", tone="red", s="L"); full("guards ki jagah robots", "jaayein to", "robots", "Hal 3: Robots", tone="teal")
side("BBC ki ek", "bodyguard se hui", "bbc", "L", "BBC reporter", "PURANE BODYGUARD SE MULAQAT", "Boss: ek billionaire", "Us ka apna bunker tha", tone="teal", icon="eye")
face("Reporter ne poocha", "kya karoge", "gu_face", "Bodyguard", "Jawab kya tha?"); slam("pehli priority hogi", "ghus jaana", ["PEHLA KAAM:", "BOSS KO KHATAM"], "khatam", "PHIR KHUD BUNKER MEIN", "BODYGUARD")
fact("reporter ke mutabiq", "raha tha", "BBC", "Woh mazaq", "NAHI KAR RAHA THA")
# ---------- 08 ----------
ch("Ab us sawal", "08", "Asal jawab"); side("Rushkoff ne un", "achha sulook karo", "rushkoff", "R", "Rushkoff ka jawab", "ABHI SE", "Unke saath achha sulook karo", tone="amber", icon="light"); full("Unhein apne ghar", "tarah samjho", "bo_guard_ok", "Ghar walon ki tarah", s="L")
X("Matlab collar nahi", 0.9, "freeze", title="COLLAR NAHI"); q("Bas insaaniyat", 1.4, "JAWAB")
full("khatra bahar hai", "us paar", "crowd", "Khatra bahar?", tone="teal"); full("asal khatra deewar", "andar hai", "gu_turn", "Khatra andar hai", tone="red", s="L")
X("Ab zara Switzerland", 2.6, "minimap", lon=8.2, lat=46.8, place="SWITZERLAND"); side("Wahan 1963 se", "jagah ho", "swiss", "R", "Switzerland", "1963 SE QANOON", "Har shehri ke liye", "Shelter mein jagah", tone="teal", icon="shield")
full("sab ke liye", "bane hain", "shelter_all", "Sab ke liye", tone="teal", s="L")
X("Ek taraf poori", "akele bachne ki", "cnsplit", imgs=["shelter_all", "bo_bunker"], vals=["SAB", "AKELE"], tags=["SWITZERLAND", "BILLIONAIRES"], lines=["ek saath bachna", "sab ko chhod kar"], label="DO RAASTE")
full("duniya ke khatam hone", "raaz pata hai", "bo_bunker", "Koi raaz nahi", "Phir tayyari kyun?", tone="teal"); fact("insaanon par bharosa", "nahi raha", "ASAL WAJAH", "Insaanon par", "BHAROSA NAHI RAHA"); full("tareekh gawah", "haath pakadte hain", "hands_ai", "Haath pakadne wale", "Wohi bachte hain")
X("koi bunker itna", "bacha sake", "depth", cells=["koi bunker itna", "jo insaan ko"], title="KOI BUNKER ITNA GEHRA NAHI", sub="NEECHE", imgs=["tunnel_ai", "bo_bunker"], lines=["GEHRA", "AKELA"])
_e = find("Agar is kahani", cur); END_AT = round(WORDS[_e[0]][1], 2) if _e else 1e5
X("channel subscribe karo", 5.0, "sub")
END = {"lines": ["TAALE", "COLLAR", "BHAROSA"], "title": "DUNIYA KA", "sub": "AKHRI DIN?"}
SILENCE_HITS = []
DROPS = list(_D) + [(40.94, 41.20), (379.70, 380.10), (569.34, 569.80), (572.53, 572.84)]  # jumle ke beech saans/khamoshi
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("01", "dark-unforgiven.mp3", .07), ("02", "curiosity-staring-at-night-sky.mp3", .08), ("03", "documentary-discover.mp3", .075), ("04", "dark-vampires-in-the-city.mp3", .07), ("05", "tech-cyberpunk-city-2.mp3", .06), ("06", "mystery-fragments-of-bangkok.mp3", .08), ("07", "horror-piano.mp3", .07), ("08", "sad-fallen.mp3", .07)]
_M = [(_at[n], f, v) for n, f, v in _M if n in _at]
MUSIC = [{"at": a, "dur": (_M[i + 1][0] - a if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (a, f, v) in enumerate(_M)]
INSERTS = [
 {"at": 240.0, "vs": 240.0, "key": "vo1", "text": "Lekin phir kuch ajeeb hua.", "kind": "full", "img": "nzsouth", "title": "Phir kuch ajeeb hua", "sub": "Peter Thiel", "tone": "red"},
 {"at": 471.32, "vs": 471.32, "key": "vo2", "text": "Bahar bhooke, ghusse mein bhare log honge.", "kind": "full", "img": "crowd", "title": "Bahar: bhooke log", "tone": "red"},
]
# bg scenes ek doosre par na charhein
BG = {"side", "full", "stageC", "chapter", "freeze", "cnslam", "cnsplit", "cd", "depth"}
EVENTS.sort(key=lambda e: e["at"])
for a, b in zip(EVENTS, EVENTS[1:]):
    if a["at"] + a["dur"] > b["at"]: a["dur"] = round(b["at"] - a["at"], 3)
if __name__ == "__main__":
    import os
    print("NAHI MILE:", MISS)
    for e in EVENTS:
        if e["dur"] < .8: print("chhota", e["kind"], e["at"], e["dur"], e.get("title"))
        for i in [e.get("img")] + e.get("imgs", []):
            if i and not os.path.exists(f"public/v1216img/{i}.jpg"): print("NO IMG", i)
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
