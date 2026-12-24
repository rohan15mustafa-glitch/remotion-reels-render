"""v1219 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1219_lines import LINES, DROPS as _D
AMBER = "19 2021 75 25 1900 1951 1953 2026 287 3700 3,700 2019 6 73 60 77 36 18 1959 1865 1280 1,280 2025 rem chicago freud sigmund aserinsky kleitman armond nathaniel eugene erik hoel antti revonsuo finland italy denmark misr turkey karabasan pandafeche lincoln abraham lamon buffalo kerr christopher taala aankhein khwab baayein daayein jouvet michel allah teesra".split()
RED = "maut darr daraune khatarnak bimari parkinson's parkinsons qatal goli jinn bojh dushmanon shaitan khatra khatre kharab ghalti".split()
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
CHAPTERS = [{"at": 0, "name": "00 · KHWAB KE ANDAR SE"}]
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
date("America ki ek", "ek lab", "AMERICA · NEEND KI LAB"); full("Bistar par ek", "neend mein hai", "psg1", "Gehri neend", "Lab ki misaali tasveer", tone="teal"); full("Sar par taarein", "bilkul saakit", "psg2", "Taarein. Khamoshi.", tone="amber", s="L")
X("Khwab ke andar", 1.0, "freeze", title="KHWAB SE JAWAB")
paper("2021 mein chhapi", "research hai", "Real-time dialogue between experimenters and dreamers during REM sleep", "Current Biology · 2021", "K. R. Konkoly, K. A. Paller aur saathi", "10.1016/j.cub.2021.01.026", "Soya hua insaan sawal sun kar jawab de sakta hai", "asal research")
full("Khwab aate kyun", "aate kyun hain", "gypsy", "Khwab kyun?", tone="teal"); full("Subah hote hi", "kyun jate hain", "chai", "Subah tak ghayab", tone="amber", s="L")
q("Kya khwab mustaqbil", "bata sakte hain", "SAWAL"); full("aapko aisi bimari", "nahi hui", "corridor", "Bimari ki khabar?", tone="red")
fact("Aaj neend ka", "uthate hain", "AAJ", "Neend ka", "PARDA UTHEGA")
pct("Agar umar 75", "neend mein", "ZINDAGI KA HISAAB", [75, 25], ["POORI UMAR", "SIRF NEEND MEIN"], ["umar 75", "25 saal"], "Hisaab: taqreeban teesra hissa", 75, " SAAL")
full("aap urte ho", "urte ho", "paraglide", "Urte ho", tone="teal"); full("girte ho", "girte ho", "falling", "Girte ho", tone="amber", s="L"); full("bhaagte ho magar", "nahi uthte", "fogroad", "Bhaag nahi paate", tone="red")
full("Saal 1900 ke", "Freud aaya", "freud", "Sigmund Freud", "Saal 1900 ke aas paas", tone="amber"); full("aur us ne kaha ke khwab", "khwahishein hain", "freudbook", "Dabi hui khwahishein", "Freud ki kitaab", tone="teal", s="L")
card("soye hue dimagh", "machine nahi", "Machine nahi thi", "FREUD KA MASLA", "Kahaniyan: haan", "Dimagh ke andar: nahi", s="L", tone="red")
fact("Science ke paas aaj", "jawab nahi hai", "SACH PEHLE", "Ek pakka jawab", "ABHI NAHI HAI")
# ---------- 01 ----------
ch("December 1951 Chicago", "01", "Armond ki aankhein"); full("Chicago", "ek student", "uchicago", "Chicago, 1951", "University of Chicago", tone="teal"); card("itna ghareeb tha", "churane pare", "Eugene Aserinsky", "CHICAGO KA STUDENT", "Jeb khaali", "Aalu tak churaye", tone="amber")
full("Bachay ke sar", "taarein lagayin", "eegcap", "Sar par taarein", "Aaj ki misaali tasveer", tone="teal", s="L"); X("batti bujhayi", 0.9, "freeze", title="ANDHERA")
full("Kuch der baad machine", "hilne lagin", "psg", "Sooiyan hil gayin", "REM neend ki lakeerein", tone="amber")
slam("Magar kamre mein Armond", "neend mein tha", ["AANKHEIN BAND THIN", "GEHRI NEEND"], "band", "PHIR MACHINE KYUN HILI?", "1951")
brain("Lekin yahan to dimagh", "jaag raha tha", "NEEND MEIN DIMAGH", "SAB SOCHTE THAY: AARAM", ["pfc", "amy", "ins"], ["off", "on", "on"], ["", "JAZBAAT", "EHSAAS"])
paper("September 1953 mein", "chhaap di", "Regularly occurring periods of eye motility, and concomitant phenomena, during sleep", "Science · 4 September 1953", "E. Aserinsky, N. Kleitman", "10.1126/science.118.3062.273", "Neend mein aankhein baar baar tez harkat karti hain", "aur us ke", "amber")
q("Main khwab dekh", "raha tha", "JAGAYE GAYE LOG"); X("Is neend ko", "Eye Movement", "glossary", img="psg", title="REM neend", sub="Rapid Eye Movement", side="L")
full("Yaani raat ko cinema", "shuru hota hai", "cinema", "Asal show ab shuru", tone="amber"); q("Lekin yeh show", "liye hai", "AGLA SAWAL")
# ---------- 02 ----------
ch("Pehla jawab", "02", "Jaan aur yaadein"); paper("Finland ke scientist", "practice hain", "The reinterpretation of dreams: an evolutionary hypothesis of the function of dreaming", "Behavioral and Brain Sciences · 2000", "Antti Revonsuo, Finland", "10.1017/S0140525X00004015", "Khwab asal mein khatre ki practice hain", "khwab asal mein", "red")
full("Purane insaan ke", "maut tha", "lions", "Ek ghalti = maut", tone="red", s="L"); full("To dimagh ne raat", "khol liya", "cave", "Muft training center", tone="amber"); full("Koi peeche bhaag", "chhup rahe ho", "alley", "Koi peeche hai", tone="red")
fact("Chot nahi lagti", "mil jata hai", "FAIDA", "Chot nahi,", "TAJURBA HAAN"); full("Shayad isi liye itne", "hote hain", "nightmare", "Isi liye daraune", "Fuseli · 1781", tone="red", s="L")
face("2021 mein Erik", "khayal diya", "hoel", "Erik Hoel", "Neuroscientist"); full("jo bacha sirf", "phans jata hai", "classroom", "Sirf ratta", "Naye sawal par phans gaya", tone="red")
paper("Hamara dimagh bhi", "leta hai", "The overfitted brain: Dreams evolved to assist generalization", "Patterns · 2021", "Erik Hoel", "10.1016/j.patter.2021.100244", "Khwab dimagh ko ratte se bachate hain", "ek jaisi")
full("Khwab us mein jaan", "tayyar rahe", "stair", "Jaan boojh kar gadbad", tone="teal", s="L"); fact("Yeh sab theories", "faisla nahi", "YAAD RAHE", "Theories hain,", "AAKHRI FAISLA NAHI")
date("Magar April 2026", "2026 mein", "APRIL 2026 · ITALY"); led("Italy ki ek", "reports parkhin", "ITALY KI TEAM", 3700, "REPORTS", "287 logon ke khwab"); fact("Khwab din ki copy", "nahi hote", "NATEEJA", "Khwab din ki", "COPY NAHI")
# ---------- 03 ----------
ch("Aankh khuli khwab", "03", "Bhoolne ka button"); full("Aur chaye aane", "sab saaf", "tea", "Chaye aayi, khwab gaya", tone="amber")
paper("2019 mein scientists ne chuhon", "jaag uthte hain", "REM sleep-active MCH neurons are involved in forgetting hippocampus-dependent memories", "Science · 2019", "S. Izawa, A. Yamanaka aur saathi", "10.1126/science.aax9238", "REM neend ke kuch cells bhoolne mein hissa lete hain", "khaas cells")
split("Jab in cells ko", "to kharab", ["labmice", "mouse2"], ["BEHTAR", "KHARAB"], ["CELLS BAND", "CELLS CHALU"], ["yaadasht", "yaadasht"], "CHUHON PAR TAJURBA")
full("dimagh khwab ke dauran", "daba deta hai", "hippo", "Bhoolne ka button", "Hippocampus: yaadon ka ghar", tone="amber", s="L")
card("Agar har khwab asal", "par larte", "Yeh rehmat hai", "SOCHO", "Khwab = asal yaad?", "Bhai se jhagda pakka", tone="teal", icon="brain")
paper("Denmark ki ek", "nahi kiya", "The sensory construction of dreams and nightmare frequency in congenitally blind and late blind individuals", "Sleep Medicine · 2014", "A. Meaidi, R. Kupers aur saathi · Denmark", "10.1016/j.sleep.2013.12.008", "Nabeena logon ke khwab aawaz, khushbu aur lams se bante hain", "nabeena logon", "teal")
full("Un ke khwab aawazon", "bane thay", "rose", "Aawaz, khushbu, lams", tone="amber", s="L")
pct("lekin un ke taqreeban 25", "6 fisad", "DARAUNE KHWAB", [25, 6], ["PAIDAISHI NABEENA", "DEKHNE WALE"], ["25 fisad", "dekhne walon"], "Meaidi aur saathi, 2014 · taqreeban", 100, "%", "red")
full("khwab wohi darr", "maujood ho", "scared", "Zindagi ka darr", tone="red")
# ---------- 04 ----------
ch("Raat ke teen", "04", "Jism ka taala"); full("Kamra wohi hai", "wohi hai Magar", "darkbed", "Kamra wohi hai", tone="teal"); slam("aap hil nahi", "nahi nikalti", ["HIL NAHI SAKTE", "AAWAZ NAHI"], "nahi", "RAAT KE 3 BAJE", "04")
full("Aur kone mein", "khara hai", "tunnel", "Koi khara hai", tone="red", s="L"); fact("jinn ne daba", "daba liya", "HAMARE HAAN", "Log kehte hain:", "JINN NE DABA LIYA")
full("Misr mein bhi", "jata hai", "cairo", "Misr", "Wahan bhi jinn", tone="amber"); full("Turkey mein is", "Karabasan hai", "turkey", "Karabasan", "Turkey", tone="red", s="L"); full("aur Italy mein", "Pandafeche", "rome", "Pandafeche", "Italy", tone="teal")
full("Alag mulk magar", "ek jaisi", "nightmare", "Kahani ek jaisi", tone="red"); full("Science is ko", "kehti hai", "psg3", "Sleep paralysis", "Lab ki misaali tasveer", tone="amber"); full("REM neend mein dimagh aapke", "kar deta hai", "brainstem", "Patthe band", "Brainstem se hukm", tone="teal", s="L")
full("Yeh hifazat ka", "taala hai", "lock", "Hifazat ka taala", tone="amber"); split("Aankhein khuli hain", "soya hua hai", ["eye", "sleep"], ["JAAGI", "SOYA"], ["AANKHEIN", "JISM"], ["khuli hain", "taale mein"], "TAALA ATAK GAYA")
paper("Aur Misr mein ek", "darr bhi", "Explanations of sleep paralysis among Egyptian college students and the general population in Egypt and Denmark", "Transcultural Psychiatry · 2014", "Baland Jalal aur saathi", "10.1177/1363461513503378", "Misr ke aam logon mein 48% ne wajah jinn batayi", "ghaibi hamla", "red")
X("Yaani darr is", "sakta hai", "loop", title="CHAKKAR", lines=["DARR", "TAALA"])
# ---------- 05 ----------
ch("Phir billiyan so", "05", "Jab taala toot jaye"); full("Aur neend mein hi", "khari huin", "cat", "Neend mein uth gayin", tone="amber"); full("Aisi billiyan un", "hi nahi", "cathiss", "Na-maujood dushman", tone="red", s="L")
full("Kuch insaan bhi", "maarte hain", "fist", "Neend mein mukke", tone="red"); X("Is ka naam hai REM", "behaviour disorder", "glossary", img="brainstem", title="REM sleep behaviour disorder", sub="Neend mein khwab par amal", side="L")
paper("2019 mein aise", "study chhapi", "Risk and predictors of dementia and parkinsonism in idiopathic REM sleep behaviour disorder: a multicentre study", "Brain · 2019", "R. B. Postuma aur saathi · 24 centres", "10.1093/brain/awz030", "1,280 mareez, 12 saal mein 73% ko dimaghi bimari", "1,280", "red")
pct("Andaza nikla ke", "ho sakti hai", "12 SAAL KE ANDAR", [73], ["PARKINSON'S YA US JAISI BIMARI"], ["73 fisad"], "Postuma aur saathi, Brain 2019 · andaza", 100, "%", "red"); full("Yaani haath kaanpne", "khwab ne", "oldhands", "Barson pehle ishara", tone="amber", s="L")
full("to doctor ko", "dikhao", "doctor", "Doctor ko dikhao", tone="teal")
pct("Jin logon ko har", "zyada mila", "WAQT SE PEHLE MAUT KA KHATRA", [1, 3], ["BAAQI LOG", "HAR HAFTE DARAUNE KHWAB"], ["Jin logon", "teen guna"], "2025 ki research · taalluq hai, wajah sabit nahi", 3, "x", "teal"); fact("Khwab ne maara", "nahi hua", "DHYAN DO", "Khwab ne maara?", "YEH SABIT NAHI")
# ---------- 06 ----------
ch("Kehte hain ke America", "06", "Kal ki khabar"); full("sadar Abraham Lincoln", "khwab dekha", "lincoln", "Abraham Lincoln", "America ke sadar", tone="amber"); full("White House mein", "rahe thay", "whitehouse", "White House", "Log ro rahe thay", tone="teal", s="L")
q("Lincoln ne poocha", "mar gaya", "KHWAB MEIN"); slam("Jawab mila sadar", "diya gaya", ["SADAR.", "USE QATAL KAR DIYA"], "qatal", "KHWAB KA JAWAB", "LINCOLN"); full("Aur phir April", "di gayi", "assass", "April 1865", "Khwab sach?", tone="red")
full("Yeh kahani Lincoln", "baad chhaapi", "lamon", "Ward Hill Lamon", "Bees saal baad chhaapi", tone="amber", s="L"); fact("Us ki tareekhein", "nahi miltin", "SHAK", "Tareekhein", "AAPAS MEIN NAHI MILTIN"); full("Is liye kai", "shak karte hain", "ford", "Historians ka shak", "Ford's Theatre", tone="teal")
full("Jo hazaron ghalat", "gine hi nahi", "crowd", "Ghalat kisi ne nahi gine", tone="red"); q("To kya har", "be-maani hai", "SAWAL")
full("pareshan karne wala", "taraf se", "alley", "2 · Pareshan karne wala", tone="red"); full("aur teesra", "karta hai", "stars", "3 · Apne aap se baatein", tone="amber", s="L", nobub=True); full("Science sirf is", "sakti hai", "psg", "Science sirf yeh naape", tone="teal", nobub=True); full("Baaqi iman ka", "khamosh hai", "badshahi", "Iman ka maamla", "Machine khamosh", tone="amber")
# ---------- 07 ----------
ch("America ka shehar Buffalo", "07", "Aakhri khwab"); X("Buffalo", 1.2, "minimap", lon=-78.88, lat=42.89, place="BUFFALO, NEW YORK", speed=160); full("Wahan ek hospice", "guzarte hain", "hospicebed", "Hospice", "Misaali tasveer", tone="teal", s="L")
card("Doctor Christopher Kerr", "ki team ne", "Dr Christopher Kerr", "HOSPICE BUFFALO", "Aakhri dinon ke khwab", "Mareezon se seedha sawal", tone="amber")
pct("77 fisad mareezon", "manzar bataye", "AAKHRI DINON KE KHWAB", [77], ["KHAAS KHWAB YA MANZAR"], ["77 fisad"], "Mukhtalif studies ko mila kar · taqreeban"); full("In mein aksar", "purane dost", "album", "Bichhre hue apne", tone="amber", s="L")
paper("Ek study mein 60", "sukoon mila", "End-of-life dreams and visions: a longitudinal study of hospice patients' experiences", "Journal of Palliative Medicine · 2014", "C. W. Kerr aur saathi", "10.1089/jpm.2013.0371", "Bichhre hue logon ke khwab zyada sukoon dete hain", "khwabon se", "teal")
pct("taqreeban 19 fisad", "bhi thay", "KHWAB KA ASAR", [60, 19], ["SUKOON MILA", "TAKLEEF DEH"], ["taqreeban 19", "19 fisad"], "Ek study ke mutabiq · taqreeban", 100, "%", "teal"); q("aur dimagh jaise", "nahi ho", "KHAMOSH AAWAZ")
# ---------- 08 ----------
ch("Ab wapas chalte", "08", "Aankhon ka jawab"); full("Yaad hai woh larka", "raha tha", "psg1", "Wohi larka", "Lab ki misaali tasveer", tone="teal"); slam("Aath mein se chhe", "kitne bache", ["8 - 6 = ?", "SOTE HUE JAWAB"], "?", "SAWAL", "08")
full("Us ka jism to", "band tha", "lock", "Jism taale mein", tone="amber", s="L"); full("aankhein. Wohi jinhon", "khola tha", "psg2", "Aankhein azaad", "Armond wala raaz", tone="amber", nobub=True)
X("Larke ne band", "do dafa", "eog", cells=["Baayein", "daayein", "Baayein daayein do", "daayein do"], title="BAND PALKON KE PEECHE", hi="2", nobub=True); X("Jawab do", "sahi", "cnslam", lines=["JAWAB: 2", "BILKUL SAHI"], hi="2", sub="KHWAB KE ANDAR SE", label="JAWAB")
dots("36 logon mein", "kar paye", "36 MEIN SE SIRF 6", 36, 6, "sirf 6", "Konkoly aur saathi, Current Biology 2021"); pct("aur sahi jawab", "mein mile", "SAHI JAWAB", [18], ["KOSHISHON MEIN"], ["18 fisad"], "Konkoly aur saathi, 2021 · taqreeban")
fact("khwab ke andar bhi", "ho sakta hai", "SABOOT", "Khwab ke andar bhi", "EK HOSH ZINDA"); X("Jo sunta hai", 2.6, "freeze", title="SUNTA. SOCHTA. JAWAB DETA.")
full("Shayad darr se", "ke liye", "lions", "Darr se larna", tone="red"); full("yaadein sanwarne ke", "ke liye", "album", "Yaadein sanwarna", tone="teal", s="L"); full("aur khud se", "ke liye", "stars", "Khud se milna", tone="amber")
full("Aaj raat jab", "yaad rakhna", "pillow", "Aaj raat", tone="teal", s="L"); full("lekin aapke andar", "rahi hogi", "starry", "Ek poori duniya", tone="amber"); full("Jahan bichhre hue", "badalta hai", "fogtree", "Bichhre hue milte hain", tone="teal", s="L")
q("Aankhein band hoti", "insaan nahi", "AAKHRI BAAT"); X("channel ko subscribe", 3.0, "sub")
END_AT = 1e5
SILENCE_HITS = []
import json as _j
_N = [f.split("_")[0] for f in _j.load(open("cloudprep/v1219.order.json"))]
def pos(n): return _N.index(str(n)) * 8.0
DROPS = list(_D) + [(pos(32) + 7.62, pos(32) + 8)]
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("01", "documentary-discover.mp3", .075), ("02", "curiosity-staring-at-night-sky.mp3", .075), ("03", "documentary-discover.mp3", .07), ("04", "dark-unforgiven.mp3", .075), ("06", "mystery-fragments-of-bangkok.mp3", .07), ("07", "sad-fallen.mp3", .08), ("08", "dreamy-feedback-dreams.mp3", .08)]
MUSIC = [{"at": _at[n], "dur": (_at[_M[i + 1][0]] - _at[n] if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (n, f, v) in enumerate(_M)]
def F(img, title, sub=None, tone="amber"): return {"kind": "full", "img": img, "title": title, "sub": sub, "tone": tone}
def I(after, key, text, *vis):  # after = is clip ke khatam hone par
    a = pos(after) + 8.0
    return {"at": a, "vs": pos(after), "key": key, "text": text, "vis": list(vis)}
INSERTS = [
 I(2, "a1", "Aath mein se chhe nikalo, kitne bache?", (0, {"kind": "cnslam", "lines": ["8 - 6 = ?"], "hi": "?", "sub": "SOYE HUE LARKE SE SAWAL", "label": "LAB"})),
 I(2, "a2", "Kamre mein khamoshi hai. Aur phir woh", (0, F("psg3", "Khamoshi", tone="teal"))),
 I(21, "b1", "Dimagh ko ek dukaan samjho. Din bhar saaman aata raha, aur raat ko dukaandaar shutter gira kar faisla karta hai ke kya rakhna hai aur kya phenkna hai.", (0, F("shop", "Dimagh = dukaan", "Din bhar saaman aaya")), (.45, F("shutter", "Raat ko shutter", tone="teal")), (.72, {"kind": "cnsplit", "imgs": ["album", "crowd"], "vals": ["RAKHO", "PHENKO"], "tags": ["AHEM", "BEKAAR"], "lines": ["khaas yaad", "aam baat"], "label": "RAAT KA FAISLA"})),
 I(21, "b2", "Khwab shayad isi kaam ki jhalak hain. Lekin phir khwab itne ajeeb kyun?", (0, F("dream", "Isi kaam ki jhalak", tone="teal")), (.55, F("stair", "Itne ajeeb kyun?"))),
 I(21, "b3", "Aap apne school mein ho, magar woh school aap ki nani", (0, F("classroom", "School", tone="teal")), (.5, F("haveli", "Ya nani ka ghar?"))),
 I(27, "c1", "ke bare waqiaat mil kar unhein nayi shakal dete hain.", (0, F("gypsy", "Nayi shakal", "Shakhsiyat + bare waqiaat"))),
 I(27, "c2", "To agar khwab itne kaam ki cheez hain, phir subah tak ghayab kyun ho jate", (0, F("clouds", "Subah tak ghayab?", tone="teal"))),
 I(32, "d1", "sirf aapke khwab mein kahi thi.", (0, F("sleep", "Sirf khwab mein"))),
 I(32, "d2", "Ab ek aur sawal. Jis insaan ne paidaish se kabhi roshni nahi dekhi, woh khwab mein kya dekhta", (0, F("braille", "Ek aur sawal", tone="teal")), (.5, F("hall", "Kabhi roshni nahi dekhi"))),
 I(42, "e1", "To khwab ka kirdar aapke asli kamre mein khara nazar aata hai.", (0, F("tunnel", "Khwab ka kirdar", "Asli kamre mein", "red"))),
 I(42, "e2", "Ek mashhoor andaze ke mutabiq taqreeban har paanch mein se ek insaan zindagi mein kam az kam", (0, {"kind": "dots", "title": "HAR 5 MEIN SE 1", "value": 5, "n1": 1, "sub": "Mashhoor andaza · taqreeban", "cells": [2.4]})),
 I(45, "f1", "Agar yeh taala kabhi lage hi na, to kya hoga?", (0, F("lock", "Taala lage hi na?", tone="red"))),
 I(45, "f2", "1959, France. Scientist Michel Jouvet ne billiyon ke dimagh ka woh chhota hissa nakaara kiya", (0, F("lyon", "1959 · France", "Lyon", "teal")), (.28, F("jouvet", "Michel Jouvet")), (.62, F("brainstem", "Woh chhota hissa", tone="red"))),
 I(50, "g1", "darwaza khatkhata diya tha.", (0, F("door", "Darwaza khatkhataya"))),
 I(50, "g2", "Ghabrana nahi. Kabhi kabhar neend mein barbarana yeh bimari nahi.", (0, {"kind": "full", "icon": "brain", "title": "Ghabrana nahi", "sub": "Barbarana bimari nahi", "tone": "teal"})),
 I(50, "g3", "Lekin koi baar baar neend mein larta ho, ya khud ko", (0, F("fist", "Baar baar larna?", tone="red"))),
 I(53, "h1", "Ho sakta hai asal wajah tension, kharab neend ya koi bimari ho.", (0, F("darkbed", "Asal wajah?", "Tension · neend · bimari", "red"))),
 I(53, "h2", "Khwab jism ka haal bata sakta hai. Lekin kya woh kal ka haal bhi bata sakta", (0, F("psg2", "Jism ka haal", tone="teal")), (.48, F("clock", "Kal ka haal?"))),
 I(58, "i1", "Duniya mein aath arab log hain, aur har raat arbon khwab.", (0, {"kind": "full", "img": "crowd", "title": "8 arab log", "sub": "Har raat arbon khwab", "tone": "amber"})),
 I(58, "i2", "Kuch ka ittefaq se sach ho jana hairat ki baat nahi. Jo khwab sach", (0, F("lantern", "Ittefaq", "Kuch to sach honge", "teal"))),
 I(60, "j1", "Hamara deen is par ek khoobsurat taqseem deta hai. Sahih Muslim ki hadees ke mutabiq khwab teen tarah ke hain.", (0, F("faisal", "Hamara deen", tone="teal")), (.5, F("medina", "Khwab: 3 qismein", "Sahih Muslim"))),
 I(60, "j2", "Achha khwab Allah ki taraf se khushkhabri,", (0, F("medina", "1 · Khushkhabri", "Allah ki taraf se", "teal"))),
 I(65, "k1", "Aap khwab mein kya dekh rahe ho? Mukhtalif", (0, F("buffalo2", "Kya dekh rahe ho?", "Kerr ka sawal"))),
]
BG = {"brain", "side", "full", "stageC", "chapter", "freeze", "cnslam", "cnsplit", "cd", "depth", "sizewar", "eggscale", "bars", "loop", "paper", "pct", "dots", "eog"}
EVENTS.sort(key=lambda e: e["at"])
for a, b in zip(EVENTS, EVENTS[1:]):
    if a["at"] + a["dur"] > b["at"]: a["dur"] = round(b["at"] - a["at"], 3)
HID = [(pos(40) + 1.0, pos(40) + 8), (pos(62) + 2.3, pos(62) + 7.99), (pos(71), pos(71) + 8)]  # source mein ghalat angrezi likhai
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
            if i and not i.startswith("mx_") and not os.path.exists(f"public/v1219img/{i}.jpg"): print("NO IMG", i)
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
