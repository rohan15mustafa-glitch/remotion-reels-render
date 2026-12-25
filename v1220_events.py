"""v1220 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1220_lines import LINES, DROPS as _D
AMBER = "2006 2019 2025 65 14 1.7 1.8 nav1.7 nav1.8 scn9a faahout cipa pakistan shimali scotland america britain india nature fda journavx ashlyn blocker geoffrey woods jo cameron devjit srivastava paul brand nociceptors alarm darwaza darwaze gene dna superhuman superpower pehredaar mohafiz tohfa".split()
RED = "khoon chaaqu maut kooda khatra khatre zakhmi kharab koorh leprosy bukhaar aag cheekh dushman andhe kamzor haddi nuqsaan".split()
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
CHAPTERS = [{"at": 0, "name": "00 · BAZAAR KA LARKA"}]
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
# ---------- HOOK (freeze BAND) ----------
X("Shimali Pakistan", 2.4, "minimap", lon=74.3, lat=35.9, place="SHIMALI PAKISTAN", speed=160)
full("Logon ka hujoom", "khara hai", "pakbazaar", "Bazaar ka hujoom", "Shimali Pakistan", tone="teal")
full("Woh apne haath", "uthata hai", "knife", "Tez chaaqu", tone="red", s="L")
slam("Khoon behta hai", "muskura raha hai", ["KHOON BEHTA HAI", "LARKA MUSKURA RAHA HAI"], "muskura", "SHIMALI PAKISTAN", "BAZAAR")
full("Phir woh jalte", "chalta hai", "firewalk", "Jalte koyle", "Nange paon", tone="red")
fact("Na cheekh na aansu", "ek shikan", "HAIRAT", "Na cheekh, na aansu,", "NA EK SHIKAN")
q("Log usay jaadugar", "samajhte the", "LOG KEHTE THE")
fact("Lekin sach yeh", "nahi hota tha", "SACH", "Is larke ko", "DARD HOTA HI NAHI THA")
full("woh ek chhat", "nahi utha", "roofs", "14vi saalgirah", "Chhat se kooda", tone="red", s="L")
q("to kya woh superhuman", "ban jayega", "SAWAL")
card("Kya yeh qudrat", "khamosh maut", "Tohfa ya maut?", "SAWAL", "Qudrat ka tohfa?", "Ya khamosh maut?", tone="red", icon="question")
full("Aur aap ka sar dard", "aap ki takleef", "headache", "Sar dard, chot, takleef", tone="amber")
fact("to yeh video", "tod degi", "AAJ", "Yeh bhram", "TOOTEGA")
# ---------- 01 ----------
ch("Pehle zara samjho", "01", "Jism ka alarm")
full("Aur is ghar mein laakhon", "lage hue hain", "smokealarm", "Laakhon alarm", "Jism ek ghar", tone="amber")
X("In alarm ko science", "kehte hain", "glossary", img="nociceptor", title="Nociceptors", sub="Dard ke alarm", side="L")
full("Jaise hi koi garam", "baj jaate hain", "fire", "Garmi, dhaar, chot", tone="red")
full("Aur ek bijli jaisa signal", "bhaagta hai", "neuron", "Bijli jaisa signal", "Nerve se dimagh tak", tone="teal", s="L")
card("Is signal ke do", "raftar se chalta hai", "Raasta 1: tez", "DARD KE DO RAASTE", "Dasiyon meter fi second", "Pehla jhatka", tone="amber", icon="brain")
q("jo kehta hai Haath", "hatao", "PEHLA SIGNAL")
card("Aur ek dheema raasta", "khayal rakho", "Raasta 2: dheema", "DARD KE DO RAASTE", "Baad wali jalan", "Zakham ka khayal", s="L", tone="teal", icon="brain")
full("Aap ne kabhi garam tawa", "aa gaya hoga", "pan", "Garam tawa", "Haath khud peeche", tone="red")
fact("Yeh dimagh ka faisla", "kamaal tha", "REFLEX", "Dimagh nahi,", "ALARM KA KAMAAL")
full("Agar ghar mein aag", "na baje", "smoke", "Aag lagi, ghanti chup", tone="red", s="L")
# ---------- 02 ----------
ch("Is haalat ka ek naam", "02", "Paidaishi khamoshi")
X("Congenital Insensitivity to Pain", "kar paana", "glossary", title="Congenital Insensitivity to Pain", sub="Paidaishi taur par dard na hona", side="L")
fact("Duniya mein aise log", "kam hain", "NAYAAB", "Aise log", "BOHAT HI KAM")
full("Ek aam bacha jab", "rok deta hai", "cryingbaby", "Daant nikalte hain", "Dard rok deta hai", tone="teal")
slam("Woh apni zabaan", "zakhmi kar liya", ["ZABAAN CHABA LI", "HONTH CHABA LIYE"], "chaba", "PATA HI NAHI CHALTA", "BACHPAN")
full("Aisa bacha agar gir", "toot jaye", "fracture", "Tooti haddi", tone="red", s="L")
full("Aur khelna shuru", "jati hai", "kidplay", "Tooti haddi ke saath khel", tone="red")
card("Aur maa baap ko tab", "badal jati hai", "Tab pata chala", "MAA BAAP", "Taang ki shakal badal gayi", "Dard ka koi ishara nahi tha", s="L", tone="red", icon="question")
q("Asal khatra to jism", "chhupa hota hai", "ASAL KHATRA")
# ---------- 03 ----------
ch("America mein Ashlyn", "03", "Ashlyn ki aankh")
card("Blocker naam ki", "maheene ki thi", "Ashlyn Blocker", "AMERICA", "Paidaishi CIPA", "Aath maheene ki umar", tone="amber", icon="question")
full("to us ki ek aankh", "kharaash thi", "eye", "Aankh par kharaash", tone="red")
fact("Lekin Ashlyn chup thi", "aaram se", "AJEEB", "Ashlyn chup thi", "BILKUL AARAM SE")
X("Is ka naam hai CIPA", "nahi aata", "glossary", title="CIPA", sub="Dard nahi + paseena nahi", side="L")
full("Paseena hamare jism", "cooling system hai", "sweat", "Jism ka cooling system", tone="teal")
full("to halka sa bukhaar", "barhta jata hai", "fever", "Garmi qaid", "Temperature barhta jata hai", tone="red", s="L")
dots("takreeban har paanch", "haar jata hai", "HAR 5 MEIN SE 1", 5, 1, "ek bacha", "Purani medical report · CIPA")
# ---------- 04 ----------
ch("Lekin sawal yeh hai ke aakhir", "04", "Pakistan ka raaz")
paper("Us ki kahani 2006", "Nature mein chhapi", "An SCN9A channelopathy causes congenital inability to experience pain", "Nature · December 2006", "J. J. Cox, F. Reimann aur saathi · C. G. Woods", "10.1038/nature05413", "Shimali Pakistan ki families mein SCN9A ki kharabi", "Nature", "red")
card("scientist Geoffrey Woods", "families ko dhoonda", "Geoffrey Woods", "BRITAIN · SCIENTIST", "Shimali Pakistan", "Teen families", tone="amber", icon="brain")
full("Yeh teeno families", "hota tha", "hunza", "Teen families", "Aapas mein rishtedaar", tone="teal", s="L")
full("Scientists ne in logon ka DNA", "kharabi mili", "dna", "DNA check", tone="teal")
X("Is gene ka naam hai SCN9A", 2.2, "glossary", img="scn9a", title="SCN9A", sub="Dard ka gene", side="L")
full("Hamari nerves mein chhote", "khulte hain", "doorion", "Nerve ke darwaze", tone="amber")
full("Bijli jaisa charge", "dimagh tak jata hai", "sodiumch", "Charge andar, signal aage", tone="teal", s="L")
X("Is khaas darwaze ka naam", 2.4, "glossary", title="Nav1.7", sub="Dard ka darwaza", side="R")
card("SCN9A woh gene", "ghalat tha", "Naqsha ghalat", "SCN9A + NAV1.7", "Gene = naqsha", "Darwaza = Nav1.7", tone="red", icon="brain")
slam("Darwaza bana hi nahi", "nahi pata tha", ["DARWAZA BANA HI NAHI", "SIGNAL RUK GAYA"], "nahi", "SCN9A", "2006")
split("Unhein chhuna", "nahi hota tha", ["hand", "pain"], ["HAAN", "NAHI"], ["CHHUNA, THANDA, GARAM", "DARD"], ["mehsoos", "mehsoos"], "BAAQI SAB NORMAL")
q("Lekin is darwaze ke", "socha bhi nahi tha", "EK AUR RAAZ")
# ---------- 05 ----------
ch("Kuch saal baad", "05", "Khushbu bhi gayab")
full("un mein se kai log khushbu", "kar sakte the", "olfaction", "Khushbu bhi nahi", tone="amber")
card("Pata chala ke yahi", "kaam karta hai", "Ek hi darwaza", "NAAK + DARD", "Dard ka signal", "Khushbu ka signal", s="L", tone="teal", icon="brain")
fact("Chabi gum", "taale band", "EK CHABI", "Chabi gum,", "DONO TAALE BAND")
full("Woh bacha jo garam chulhe", "pata chalta hai", "stove", "Garam chulha", tone="red")
full("To woh ghar mein lagi", "soongh sakta hai", "smoke", "Na dard, na boo", tone="red", s="L")
q("Yeh log ek aisi", "na boo ka", "KHATRE KA KOI SIGNAL NAHI")
# ---------- 06 ----------
ch("Scotland mein ek khatoon", "06", "Jo Cameron")
card("Un ka naam hai Jo Cameron", "jaisi nahi hain", "Jo Cameron", "SCOTLAND", "65 saal ki umar mein pata chala", "Dard ka ehsaas nahi", tone="amber", icon="question")
full("Un ke haath ki ek bari", "dard hoga", "surgery", "Haath ki surgery", tone="teal")
full("Lekin unhone dard ki goli", "nahi maangi", "pill", "Goli tak nahi maangi", tone="amber", s="L")
card("Doctor Devjit Srivastava", "hairan reh gaye", "Dr Devjit Srivastava", "DOCTOR", "Mareez ne goli nahi maangi", "Hairan reh gaye", tone="teal", icon="question")
q("kya aap ko kabhi", "dard hota hai", "DOCTOR KA SAWAL")
full("Kai baar haath jal", "boo aayi", "burn", "Pata chala boo se", tone="red")
paper("Aur 2019 mein ek aur gene", "FAAH-OUT", "Microdeletion in a FAAH pseudogene identified in a patient with high anandamide concentrations and pain insensitivity", "British Journal of Anaesthesia · 2019", "A. M. Habib aur saathi · J. J. Cox", "10.1016/j.bja.2019.02.019", "FAAH-OUT ki kharabi: dard ka ehsaas nahi", "FAAH-OUT", "amber")
X("Mazay ki baat yeh", "kaam nahi", "glossary", img="junk", title="Junk DNA", sub="Jise bekaar samjha gaya", side="L")
slam("Jo Cameron ko sirf", "mehsoos nahi hoti", ["NA DARD", "NA DARR"], "darr", "ASAL TWIST", "FAAH-OUT")
card("Woh kehti hain ke unhein ghussa", "kam aati hai", "Ghussa kam", "JO CAMERON", "Ghabrahat bohat kam", "Darr takreeban nahi", tone="teal", icon="brain")
fact("Aur kaha jata hai", "bhar jaate hain", "KAHA JATA HAI", "Un ke zakham", "JALDI BHAR JAATE HAIN")
q("Kya yeh waqai ek superpower", "superpower hai", "SAWAL")
# ---------- 07 ----------
ch("Is sawal ka jawab dene", "07", "Dard ka tohfa")
card("Un ka naam tha Paul Brand", "saath guzara", "Dr Paul Brand", "SURGEON · INDIA", "Koorh ke mareez", "Zindagi ka bara hissa", tone="amber", icon="brain")
full("log samajhte the ke koorh", "jhar jata hai", "ward", "Purana khayal", "Ungliyan kha jati hai?", tone="red", s="L")
fact("Koorh asal mein nerves", "khatam karta hai", "SACH", "Koorh nerves ko", "KHATAM KARTA HAI")
card("Mareez ke haath paon", "karte rehte hain", "Roz ke zakham", "KOORH KE MAREEZ", "Dard ka ehsaas nahi", "Kaam karte hue zakhmi", tone="amber", icon="question")
full("Raat ko choohe", "soya rehta hai", "rat", "Raat ko choohe", tone="red", s="L")
slam("Ungliyan bimari se", "jaati thin", ["BIMARI SE NAHI", "DARD NA HONE SE"], "dard", "PAUL BRAND", "KOORH")
X("Us ka naam rakha The Gift", "Pain", "glossary", title="The Gift of Pain", sub="Paul Brand ki kitab", side="L")
q("Un ka kehna tha ke dard", "reh sakta", "PAUL BRAND")
# ---------- 08 ----------
ch("Jin logon ko dard nahi hota unhone", "08", "Naya tohfa")
full("Duniya mein karoron log", "jeete hain", "pain", "Karoron log, roz dard", tone="teal")
full("Aur bohat se log dard ki", "pad jati hai", "opioid", "Aadat wali dawaiyan", tone="red", s="L")
card("Agar ek kharab darwaze", "band kar dein", "Darwaza band karo", "SCIENTISTS KA KHAYAL", "Kharab darwaza = dard nahi", "Dawa se thori der band", tone="amber", icon="brain")
date("30 January 2025", "2025", "30 JANUARY 2025 · FDA")
full("America ke FDA", "manzoori di", "fda", "FDA ki manzoori", tone="teal")
X("Is ka naam hai Journavx", 2.2, "glossary", title="Journavx", sub="Suzetrigine · Nav1.8 blocker", side="L")
card("Yeh dawa isi khandan", "nahi hai", "Nav1.8 block", "JOURNAVX", "Nashe wali dawa nahi", "Signal pehle hi ruk jata hai", tone="teal", icon="brain")
full("Yani Pakistan ke us bazaar", "pohanch chuki hai", "hospital", "Bazaar se hospital tak", tone="amber")
# ---------- 09 ----------
ch("Ab wapas chalte hain", "09", "Pehredaar")
full("Jo bazaar mein chaaqu", "dikhata tha", "pakbazaar", "Wohi bazaar", tone="teal", s="L")
slam("Lekin asal mein woh", "kamzor insaan tha", ["SAB SE KAMZOR", "INSAAN"], "kamzor", "TAQATWAR NAHI", "09")
full("Woh chhat se kooda kyun", "kya hota hai", "roofs", "Girne ka matlab", tone="red")
fact("Dard khatam ho jaye", "superhuman nahi bante", "JAWAB", "Superhuman nahi,", "HUM ANDHE HO JAATE HAIN")
full("Dard hamara mohafiz", "jaagta hai", "nightwatch", "Dard = pehredaar", "Rembrandt · The Night Watch", tone="amber")
full("Agli dafa jab aap ki ungli", "dard ho", "headache", "Ungli jale, sar dukhe", tone="teal", s="L")
fact("Kyun ke us dard ne abhi", "bachaya hai", "SHUKAR", "Is dard ne", "ABHI BACHAYA")
q("Jo dard mehsoos nahi karta", "nahi dekhta", "AAKHRI BAAT")
X("channel ko subscribe", 3.0, "sub")
END_AT = 1e5
SILENCE_HITS = []
import json as _j
_N = [f.split("_")[0] for f in _j.load(open("cloudprep/v1220.order.json"))]
def pos(n): return _N.index(str(n)) * 8.0
DROPS = list(_D) + [(34.92, 35.62), (36.5, 37.17), (155.43, 155.9), (447.78, 448.1), (33.36, 33.58), (153.58, 154.0)]  # check ki khamoshi
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("01", "documentary-discover.mp3", .075), ("03", "sad-fallen.mp3", .075), ("04", "curiosity-staring-at-night-sky.mp3", .07), ("05", "mystery-fragments-of-bangkok.mp3", .07), ("07", "dark-unforgiven.mp3", .07), ("08", "documentary-discover.mp3", .07), ("09", "sad-fallen.mp3", .08)]
MUSIC = [{"at": _at[n], "dur": (_at[_M[i + 1][0]] - _at[n] if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (n, f, v) in enumerate(_M)]
INSERTS = []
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
            if i and not i.startswith("mx_") and not os.path.exists(f"public/v1220img/{i}.jpg"): print("NO IMG", i)
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
