"""v1218 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1218_lines import LINES, DROPS as _D
AMBER = "100 105 1972 1990 1992 2022 2002 2012 1930 1914 2011 2006 1932 0.12 4 27 23 328 900 55 17 4500 4,500 xx xy sry mid sox9 y x plus minus chlamydomonas volvox tetrahymena bangiomorpha mitochondria dna karachi canada baffin amami tokudaia parker baker smith hamilton hurst sinclair goodfellow kuroiwa graves hughes page fisher cobb un switch anda ande sperm do 0.12 size taala".split()
RED = "jang bimari khatam mit mitta maut ghalti jhagda tabah kadwa chor lut haar marte badqismat dark ghadar".split()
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
CHAPTERS = [{"at": 0, "name": "00 · SIRF DO JAWAB"}]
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
# ---------- HOOK ----------
date("Raat ke teen", "teen baje hain", "RAAT 3:00 · KARACHI"); full("Karachi ke ek hospital", "darwaza khulta hai", "labour_door", "Raat ke 3 baje", "Karachi · labour room", tone="teal")
full("aur nurse bahar", "hua hai", "nurse_father", "Beta hua hai", tone="amber", s="L"); full("Usi lamhe duniya", "hui hai", "newborn_girl", "Beti hui hai", tone="teal")
X("Teesra koi jawab", 1.2, "freeze", title="TEESRA NAHI")
X("poori duniya mein har 100", "paida hote hain", "ledger", label="HAR 100 BETIYON KE SAATH", value=105, hi="BETE", sub="poori duniya mein, taqreeban", **{"from": 0})
full("Qudrat ne ek khumbi", "milan ki", "r_mush2", "Hazaron qisme", "Ek mushroom", tone="amber"); full("Paani ke ek nanhe", "saat qisme hain", "tetra", "7 qisme", tone="teal", s="L")
slam("sirf do hi kyun", "Na ek na teen", ["SIRF DO HI", "MARD AUR AURAT", "NA EK, NA TEEN"], "do", "KYUN?", "INSAAN")
full("Ek arab saal purani ek", "mit gaye", "mx_war", "Ek arab saal ki jang", "Beech wale mit gaye", tone="red"); full("Ek chooha jis ne", "zinda hain", "spinyrat", "Y chromosome ghayab", "Phir bhi nar zinda", tone="amber", s="L")
full("jis mein jis nasl ne", "khatam ho gayi", "celegans", "Poori nasl khatam", tone="red")
fact("Toh asal sawal", "kyun hain", "ASAL SAWAL", "Insaan mein", "DO HI JINS KYUN?")
# ---------- 01 ----------
ch("Sab se pehla jawab", "01", "Asli farq kahan?"); split("aurat ke paas XX", "paas XY", ["xchr", "ychr"], ["XX", "XY"], ["AURAT", "MARD"], ["do X", "ek X, ek Y"], "KITAABI JAWAB")
fact("Jawab sahi hai", "chhupa hai", "LEKIN", "Jawab sahi hai,", "MAGAR ADHOORA"); full("Ek bachcha do khaliyon", "se banta hai", "mx_egg", "Do cells ka milna", tone="teal")
split("Maa ka anda", "baap ka sperm", ["ovum", "sperm"], ["ANDA", "SPERM"], ["MAA", "BAAP"], ["bara cell", "chhota cell"], "DO CELLS")
num("Insaan ka anda", "hota hai", 0.12, "MILLIMETER", "insaan ka anda"); full("itna bara ke tez", "dekh sakta hai", "ovum", "Bina microscope ke", "Ek nuqte jitna", tone="teal", s="L")
X("Ande ki chaurai", "qataar mein aa jayenge", "eggscale", cells=["27 sperm"], title="ANDE KI CHAURAI MEIN", sub="SPERM KE SAR", value=27)
X("usmein takreeban chalees", "sama jayen", "ledger", label="ANDE KE ANDAR JAGAH", value=40000, hi="SPERM KE SAR", sub="takreeban", **{"from": 0})
full("agar sperm ek", "jitna hoga", "mx_kancha", "Kancha aur gaind", "Sperm vs anda", tone="amber")
fact("Biology mein mard", "se hoti hai", "ASLI TAREEF", "Chromosome nahi,", "CELL KA SIZE")
split("Jo jism chhote", "woh mada", ["sperm", "ovum"], ["NAR", "MADA"], ["CHHOTE, ZYADA", "BARE, KAM"], ["chhote cells", "bare cells"], "BIOLOGY KI TAREEF")
q("Ye do size bane", "kyun nahi", "AGLA SAWAL")
# ---------- 02 ----------
ch("Kyunke shuru mein", "02", "Jab ek hi size tha"); full("Ek arab saal se bhi", "karti thi", "ancient_sea", "1 arab saal pehle", tone="amber"); full("uske dono cells barabar", "koi sperm", "mx_equal", "Dono barabar", "Na anda, na sperm", tone="teal", s="L")
X("Canada ke Baffin", 3.2, "minimap", lon=-72, lat=68, place="BAFFIN ISLAND, CANADA", speed=160); full("ek laal kaai ka", "crore saal purana hai", "redalgae", "Bangiomorpha", "1 arab 5 crore saal · tasveer: aaj ki laal kaai", tone="red")
fact("Ye milan karne wali", "saboot hai", "SABOOT", "Milan ka sab se purana", "PAKKA FOSSIL")
full("Aaj bhi talaab", "tareeqe par chalti hai", "chlamy", "Chlamydomonas", "Talaab ki hari kaai", tone="teal", s="L"); split("Uske do group hain", "aur minus", ["chlamy2", "chlamy"], ["PLUS", "MINUS"], ["GROUP 1", "GROUP 2"], ["ek jaisa cell", "ek jaisa cell"], "CHLAMYDOMONAS")
slam("pehla jhatka lagta", "do group nahi", ["PEHLA JHATKA", "HAR JAGAH DO NAHI"], "jhatka", "KHEL PALTA", "02")
full("Tetrahymena naam ke", "saat group hain", "tetra", "Tetrahymena", "7 group", tone="amber"); full("Lakdi par ugne wali", "Schizophyllum commune", "schizo", "Schizophyllum commune", "Lakdi ki khumbi", tone="teal", s="L")
X("ke takreeban 23 hazaar", "group hain", "ledger", label="EK KHUMBI KE GROUP", value=23328, hi="GROUP", sub="Schizophyllum commune", **{"from": 0})
X("Scientists inhein jins nahi", "na chhota", "glossary", img="schizo", title="Mating types", sub="Na bara cell, na chhota", side="L")
q("Toh qudrat ke paas", "kyun ruke", "SAWAL")
# ---------- 03 ----------
ch("Iska jawab 1972", "03", "Darmiyani maut"); face("Geoff Parker", 2.2, "f_parker", "Geoff Parker", "Biologist · tasveer 2018"); face("Robin Baker aur", 2.6, "f_baker", "Robin Baker", "saath: Vic Smith", s="L")
date("ne Journal of Theoretical", "aaj bhi", "1972 · JOURNAL OF THEORETICAL BIOLOGY")
full("Ek tandoor wale", "utna hi aata", "tandoorwala", "Aata utna hi", "Roti kaisi banaye?", tone="amber")
full("kisi na kisi se takra", "takra jayenge", "mx_egg", "Zyada ginti, zyada mauqa", tone="teal", s="L"); full("Woh jo darmiyani roti", "muqabla jeete", "mx_roti", "Beech wali roti", "Na bari, na zyada", tone="red")
slam("Hum ise", "keh lete hain", ["DARMIYANI", "MAUT"], "maut", "NA BARA, NA ZYADA", "PARKER 1972")
war("jab jism bara aur", "bohat bara", "SIZE KI JANG", "MIT GAYE", ["toh beech wala", "aur sirf do"])
fact("Wahi hari kaai", "ki biradari", "SABOOT", "Hari kaai ki", "BIRADARI"); split("Choti kaai Chlamydomonas ke", "Volvox mein", ["chlamy", "volvox"], ["BARABAR", "BARA JISM"], ["CHLAMYDOMONAS", "VOLVOX"], ["ek jaise cells", "hazaaron cells"], "EK HI KHANDAN")
full("jo hazaaron cells", "chhote sperm", "volvox", "Volvox", "Bare ande + chhote sperm", tone="teal", s="L")
fact("kam az kam do teen", "khud bana", "GENE KE NAQSHE", "Alag alag,", "2-3 DAFA BANA")
# ---------- 04 ----------
ch("Har cell mein chhote", "04", "Power house ki jang"); X("mitochondria jinka", "DNA hota hai", "glossary", img="mito", title="Mitochondria", sub="Cell ka power house, apna DNA", side="L")
full("Agar dono maa baap", "phail sakti hai", "mx_mito", "Do taraf ka saman", "Jhagda aur bimari", tone="red")
face("aur Laurence Hurst", 2.6, "f_hurst", "Laurence Hurst", "1992 · saath: William Hamilton"); fact("do group wala nizaam", "rokta hai", "1992", "Do group =", "JHAGDA BAND")
full("Chlamydomonas mein milan ke", "kar diya jata hai", "chlamy2", "Minus ka saman tabah", tone="red", s="L")
full("Aap ke power house", "se aaye hain", "mother_child", "Sirf maa se", "Aap ke power house", tone="amber")
# ---------- 05 ----------
ch("Aur ab woh raaz", "05", "Minus ka raaz"); X("Volvox mein ek gene", "MID", "glossary", img="volvox2", title="MID gene", sub="Volvox aur Chlamydomonas mein", side="R")
fact("Yahi gene choti kaai", "minus banata hai", "MID", "Kaai ka cell banaye", "MINUS")
split("Scientists ne jab ye gene", "guchhe banne lage", ["volvox2", "volvox"], ["ANDE", "SPERM"], ["PEHLE", "MID KE BAAD"], ["mada Volvox", "ande ki jagah"], "GENE LAGAYA")
split("Aur jab nar mein", "ande ban gaye", ["volvox", "volvox2"], ["SPERM", "ANDE"], ["PEHLE", "MID DABAYA"], ["nar Volvox", "sperm ki jagah"], "GENE DABAYA")
slam("Matlab nar asal mein", "minus hai", ["NAR ASAL MEIN", "PURANA MINUS HAI"], "minus", "EK ARAB SAAL PURANA", "RAAZ"); full("Mard aur aurat ki jad", "jode mein hai", "mx_equal", "Ek hi purana joda", tone="teal", s="L")
# ---------- 06 ----------
ch("Insaan mein ye switch", "06", "Insaan ka switch"); date("19 July 1990", "Nature mein", "19 JULY 1990 · NATURE")
card("Andrew Sinclair", "Peter Goodfellow", "Sinclair + Goodfellow", "GENE KI TALAASH", "Andrew Sinclair", "Peter Goodfellow", tone="teal"); face("aur Robin Lovell-Badge", 2.0, "f_lovell", "Robin Lovell-Badge", "SRY ki team")
full("ne Y chromosome par", "SRY", "sry", "SRY", "Y chromosome ka gene", tone="amber")
full("Usi saal ek XY", "aurat ka bana", "lab_1990", "XY, magar aurat", "SRY mein nayi ghalti", tone="red", s="L")
full("scientists ne XX choohe", "nar ban gaya", "mouse", "XX + SRY = nar", tone="amber"); full("Toh Y chromosome dar", "dikhata hai", "switch_house", "Y = ek switch", tone="teal", s="L")
fact("Lekin switch aur ghar", "cheez nahi", "YAAD RAHE", "Switch aur ghar", "EK CHEEZ NAHI")
X("Japan ke Amami", 3.0, "minimap", lon=129.4, lat=28.3, place="AMAMI, JAPAN"); full("rehta hai Tokudaia", "sperm banate hain", "spinyrat", "Y nahi. SRY nahi.", "Phir bhi nar hain", tone="red")
date("November 2022 mein", "University ki", "NOVEMBER 2022 · HOKKAIDO"); fact("Asato Kuroiwa ki", "mein bataya", "PNAS", "Tehqeeq:", "ASATO KUROIWA KI TEAM")
X("DNA mein sirf 17", "do baar likha hai", "ledger", label="DNA KA CHHOTA TUKDA", value=17000, hi="HAROOF", sub="3 arab mein se · nar mein do baar", **{"from": 0}); full("SOX9 naam ke", "jaga deta hai", "sox9", "SOX9", "Mard banao gene", tone="teal", s="L")
slam("Switch badal gaya", "wahi rahe", ["SWITCH BADAL GAYA", "DO JINS WAHI"], "wahi", "PEHCHAAN = CELL KA SIZE", "06")
# ---------- 07 ----------
ch("Aur yahin se ek dark", "07", "Kya Y mar raha hai?"); full("Kya insaan ka Y", "raha hai", "mx_chr", "Y ja raha hai?", tone="red")
fact("Professor Jenny Graves", "ke mutabiq", "PROFESSOR", "Hisaab:", "JENNY GRAVES")
X("X par takreeban 900", "bache hain", "bars", cells=["X par", "Y par"], title="GENE KI GINTI", vals=["900", "55"], tags=["X", "Y"], lines=["GENE", "BACHE"])
X("ek crore saal mein", "ho jayega", "ledger", label="Y KHATAM HONE MEIN", value=1, hi="CRORE SAAL", sub="2002 ka hisaab, taqreeban", tone="red", **{"from": 0})
card("Jennifer Hughes aur", "David Page", "Hughes + Page", "NATURE · 2012", "Jennifer Hughes", "David Page", tone="amber", icon="eye"); full("ne bandar ke Y", "muqabla kiya", "macaque", "Bandar ka Y", tone="teal", s="L")
fact("ek bhi gene nahi", "nahi gaya", "2.5 CRORE SAAL", "Purane hisson se gaye:", "0 GENE"); full("Ek conference mein", "bant gaya", "conference", "Hall aadha aadha", "Vote", tone="amber")
# ---------- 08 ----------
face("1930 ki apni", "samjhaya", "f_fisher", "Ronald Fisher", "Kitaab · 1930"); fact("halanke ye soch", "likhi thi", "1914", "Pehle likhne wala:", "JOHN COBB")
ch("Mandi ka usool", "08", "105 ka raaz"); full("Jo cheez kam ho", "barh jaati hai", "mandi_pk", "Kam cheez, zyada qeemat", tone="amber", s="L")
X("Agar kisi nasl mein", "phailenge", "loop", title="MANDI", lines=["LARKIYAN KAM", "QEEMAT ZYADA"]); full("Tarazu khud wapas", "ho jata hai", "scale", "Tarazu barabar", tone="teal")
slam("Aur 105 kyun", "kyun nahi", ["105 KYUN?", "100 KYUN NAHI?"], "105", "SAWAL", "08"); full("Fisher ne khud likha", "barabar ho jaye", "school_kids", "Jawani tak barabar", tone="amber", s="L")
full("UN ke data", "bhar mein", "un", "UN ka data", tone="teal"); num("105 ka hindsa", 1.6, 105, "BETE", "har 100 betiyon par")
# ---------- 09 ----------
ch("Lekin ab sab se kadwa", "09", "Nar ki qeemat"); fact("Nar khud bachcha", "nahi karta", "KADWA SACH", "Nar khud bachcha", "PAIDA NAHI KARTA")
full("isay nar ki", "qeemat kaha", "en_maynard", "Nar ki do guna qeemat", tone="amber"); full("Aur aisi nasl", "New Mexico mein", "whiptail2", "Sach mein maujood", "New Mexico, USA", tone="teal")
full("whiptail chhipkali ki", "maadayein hain", "whiptail", "13 mein se 9", "Sirf maadayein", tone="red", s="L"); q("Toh qudrat ne nar", "bimari hai", "SAWAL AUR JAWAB")
date("2011 mein Science", "tajurbe mein", "2011 · SCIENCE"); full("scientists ne ek nanhe", "nanhe keede ko", "celegans", "Nanha keeda", tone="teal"); full("ek aisi bacteria", "badalti thi", "serratia", "Badalti bacteria", "Har nasl ke saath", tone="red", s="L")
split("Jo keede khud se", "bach gaye", ["serratia", "celegans"], ["KHATAM", "BACH GAYE"], ["APNI NAKAL", "DO MAA BAAP"], ["ek jaise", "naye mix"], "TAJURBE KA NATEEJA")
full("Ek jaise jism", "jaise taale", "same_locks", "Ek jaise taale", tone="amber"); full("aur jab chor ko", "lut jata hai", "thief_key", "Ek chaabi, poora mohalla", tone="red", s="L"); full("Milan har bachche mein", "lagata hai", "r_lovelock", "Har dafa naya taala", tone="teal")
full("Kuch bachche aise jism", "nahi hoti", "tiny_feet", "Ek zaroori baat", tone="amber", s="L"); full("Duniya bhar ke doctors", "report ke mutabiq", "doctors", "Doctors ki report", "2006", tone="teal")
X("takreeban har 4,500", "nazar nahi", "ledger", label="HAR ITNE BACHCHON MEIN", value=4500, hi="MEIN SE 1", sub="banawat saaf nazar nahi aati", **{"from": 0})
q("Ye asli insaan hain", "haqdaar hain", "IZZAT SAB KI"); slam("teesri qism ka cell", "ya bara", ["TEESRI QISM NAHI", "YA CHHOTA YA BARA"], "teesri", "AAJ TAK NAHI MILI", "09")
# ---------- 10 ----------
ch("Toh do hi kyun", "10", "Aakhri jawab"); war("jab zindagi badi hui", "haar gaya", "EK ARAB SAAL PEHLE", "HAAR GAYA", ["cell ke size", "Beech wala"])
full("Ek kinara bohat", "kar daura", "mx_war", "Chhote, bohat saare", tone="amber"); full("doosra kinara thore", "ruka", "mx_egg", "Bara, khana bhara", tone="teal", s="L")
fact("Chromosome gene switch", "baad mein aaye", "TARTEEB", "Chromosome, gene, switch:", "BAAD MEIN"); X("Do ka hindsa", 1.4, "freeze", title="DO PEHLE")
full("Wapas usi Karachi", "chalo", "r_empress", "Wapas Karachi", tone="teal"); full("Nurse ne kaha", "minus bol raha hai", "newborn_boy", "Purana minus", "Ek arab saal", tone="amber", s="L")
full("Bagal wale kamre", "khana diya tha", "newborn_girl", "Wohi bara cell", tone="teal"); full("Aur dono milkar", "taala banate hain", "two_cribs", "Dono mil kar", "Har dafa naya taala", tone="amber", s="L")
END_AT = 1e5
SILENCE_HITS = []
DROPS = list(_D) + [(83.62, 84.0), (98.46, 98.88)]  # khamoshi
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "mystery-echoes.mp3", .08), ("01", "documentary-discover.mp3", .075), ("03", "mystery-fragments-of-bangkok.mp3", .07), ("05", "tech-cyberpunk-city-2.mp3", .06), ("07", "dark-unforgiven.mp3", .07), ("08", "documentary-discover.mp3", .075), ("09", "mystery-echoes.mp3", .075), ("10", "curiosity-staring-at-night-sky.mp3", .08)]
_M = [(_at[n], f, v) for n, f, v in _M if n in _at]
MUSIC = [{"at": a, "dur": (_M[i + 1][0] - a if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (a, f, v) in enumerate(_M)]
def I(n, key, text, kind="full", **k): return {"at": n * 8.0, "vs": n * 8.0, "key": key, "text": text, "kind": kind, **k}
INSERTS = [
 I(28, "a1", "hai. Ya woh thori si bari roti bana le, ya bohat saari chhoti.", img="mx_roti", title="Bari ya chhoti?", tone="amber"),
 I(28, "a2", "Bari roti se bhook mitegi, matlab bara cell naye bachche ko zyada khana dega, aur woh zinda rahega.", img="ovum", title="Bara cell = khana", sub="Bachcha zinda rahega", tone="teal"),
 I(28, "a3", "Chhoti rotiyan zyada hain, matlab chhote cells zyada ginti mein milan ke liye nikleinge, aur", img="mx_war", title="Chhote cells = ginti", sub="Zyada mauqe", tone="amber"),
 I(34, "b1", "kahani do size par aakar ruki.", img="volvox", title="Phir do size", tone="teal"),
 I(34, "b2", "Ab ek line socho jis par size naapa jata hai. Line ke sirf do sire hote hain. Teesra sira hota hi nahi.", kind="sizewar", title="SIZE KI LINE", hi="3RA SIRA NAHI", lines=["PEHLA SIRA", "TEESRA?", "DOOSRA SIRA"]),
 I(34, "b3", "Isi liye bara-chhota wala nizaam teesri qism nahi bana sakta. Ek aur wajah bhi hai jo log nahi", img="r_fork", title="Teesri qism namumkin", sub="Ek aur wajah bhi hai", tone="red"),
 I(54, "c1", "Y chala bhi jaye, do jins phir bhi rahenge.", img="spinyrat", title="Do jins phir bhi", tone="amber"),
 I(54, "c2", "Ek aur sawal. Bete aur betiyan takreeban barabar kyun paida hote hain?", img="two_cribs", title="Barabar kyun?", sub="Bete aur betiyan", tone="teal"),
 I(54, "c3", "Ronald Fisher ne", img="en_fisher", title="Ronald Fisher", tone="amber"),
 I(59, "d1", "nasl jis mein sirf maadayein hon aur har mada khud apni nakal paida kare, woh hisaab mein do guna tez phailegi.", img="whiptail2", title="Do guna tez", sub="Sirf maadayein", tone="red"),
 I(59, "d2", "John Maynard Smith ne", img="en_maynard", title="John Maynard Smith", tone="amber"),
 {**I(72, "e1", "insaan ko bimariyon se bacha raha hai.", img="r_lovelock", title="Har bachcha, naya taala", tone="teal"), "at": 575.99, "vs": 560.0},
 {**I(72, "e2", "Qudrat ke paas hazaar raaste the.", img="r_mush", title="Hazaar raaste", tone="amber"), "at": 575.99, "vs": 560.0},
 {**I(72, "e3", "Usne do chune, kyunke beech ka raasta kabhi kahin nahi pahunchta.", img="r_fork", title="Usne do chune", tone="amber"), "at": 575.99, "vs": 560.0},
]
BG = {"brain", "side", "full", "stageC", "chapter", "freeze", "cnslam", "cnsplit", "cd", "depth", "sizewar", "eggscale", "bars", "loop"}
EVENTS.sort(key=lambda e: e["at"])
for a, b in zip(EVENTS, EVENTS[1:]):
    if a["at"] + a["dur"] > b["at"]: a["dur"] = round(b["at"] - a["at"], 3)
# in do clips mein source hi mein alag aadmi hai -> speaker poora chhupa, tasveer se tasveer
for h0, h1 in ((472.0, 480.0), (488.0, 496.0)):
    hs = [i for i, e in enumerate(EVENTS) if e["at"] + e["dur"] > h0 + 0.01 and e["at"] < h1]
    hs = [i for i in hs if EVENTS[i]["at"] >= h0 - 0.01]
    e0 = EVENTS[hs[0]]; e0["dur"] = round(e0["dur"] + e0["at"] - h0, 3); e0["at"] = h0
    for i in hs:
        assert EVENTS[i]["kind"] in BG, EVENTS[i]
        EVENTS[i]["nobub"] = True
        if EVENTS[i + 1]["at"] < h1: EVENTS[i]["dur"] = round(EVENTS[i + 1]["at"] - EVENTS[i]["at"], 3)
    assert EVENTS[hs[-1]]["at"] + EVENTS[hs[-1]]["dur"] >= h1, EVENTS[hs[-1]]
if __name__ == "__main__":
    import os
    print("NAHI MILE:", MISS)
    for e in EVENTS:
        if e["dur"] < .8: print("chhota", e["kind"], e["at"], e["dur"], e.get("title"))
        for i in [e.get("img")] + e.get("imgs", []):
            if i and not i.startswith("mx_") and not os.path.exists(f"public/v1218img/{i}.jpg"): print("NO IMG", i)
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
