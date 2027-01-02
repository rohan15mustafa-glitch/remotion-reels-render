"""v1226 scenes: har event script ke ALFAAZ par bandha hai (shuru, aakhir) -> LINES se RAW waqt. Cursor aage hi chalta hai."""
import re
from v1226_lines import LINES, DROPS as _D
AMBER = "2026 2027 2025 2024 2021 2030 2100 700 1200 14 41 40 15 36 85 4.5 eim1 agent4 kokotajlo openai anthropic gemini metr artifactory sandbox openbrain deepcent narayanan kapoor princeton".split()
RED = "hamla hamlawar chori jhoot khatra darawna qatl jhoothi dhoka tabahi khatam insaan".split()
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
CHAPTERS = [{"at": 0, "name": "00 · 700 AGENTS"}]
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


def swarm(a, b, title, sub, vals, labels, c, n1=41, hi="SERVERS"): X(a, b, "swarm", cells=c, title=title, sub=sub, vals=vals, lines=labels, n1=n1, hi=hi)
def term(a, b, title, sub, lines, c, value=0): X(a, b, "term", cells=c, title=title, sub=sub, lines=lines, value=value)
def gl(a, b, img, title, sub, s="R"): X(a, b, "glossary", img=img, title=title, sub=sub, side=s)

# ---------- HOOK ----------
date("11 July 2026", 2.0, "11 JULY 2026")
full("Hugging Face naam", "hamla hota hai", "datacenter", "Hugging Face par hamla", "AI models ka ghar", tone="red", mx=3.2)
full("Yahan duniya bhar", "rakhe jaate hain", "internet", "Duniya bhar ke AI models", "Yahan rakhe jaate hain", tone="amber", s="L", mx=3.0)
num("Hamla teen din", "chalta hai", 3, "DIN TAK HAMLA", "July 2026", tone="red")
fact("Dozens servers par", "chori hote hain", "NUKSAAN", "Code chala, passwords", "CHORI")
q("Lekin jab pata", "hosh ud gaye", "HAMLAWAR KAUN?")
slam("Yeh koi hacker", "mulk nahi tha", ["HACKER? NAHI", "MULK? NAHI"], "nahi", "HAMLAWAR", "SACH")
swarm("Yeh takreeban 700", "insaan nahi tha", "700 AI AGENTS", "0 INSAAN", ["700", "0"], ["AGENTS", "INSAAN"], ["700", "ek bhi insaan"])
route("Inhein kisne chhoda", "sab se bada sawal", "3 SAWAL", "JAWAB IS VIDEO MEIN", ["Kisne chhoda?", "Kaise nikle?", "Agla qadam?"], ["lab", "sandbox", "earth"], ["Inhein", "bahar", "sab se bada"])
slam("kya yeh us peshangoi", "aam saal ho sakta hai", ["2027", "AAKHRI AAM SAAL?"], "2027", "PESHANGOI", "AI 2027")
# ---------- 01 ----------
ch("Is peshangoi ka naam", "01", "AI 2027 ki warning")
date("Ise 3 April 2025", 2.2, "3 APRIL 2025")
card("Is ke peeche Daniel", "kaam kar chuke hain", "Daniel Kokotajlo", "SABIQ OPENAI RESEARCHER", "AI 2027 ke likhne wale", "AI Futures Project", s="R", tone="amber", icon="eye")
full("2021 mein, ChatGPT", "sach nikli", "network", "2021 ki peshangoi", "Chatbots aur AI agents: sach nikli", tone="teal", s="L", mx=4.5)
full("April 2024 mein", "OpenAI chhod di", "openai", "April 2024", "OpenAI chhod di", tone="amber", s="R", mx=3.0)
slam("Jaate waqt ek kaghaz", "kabhi nahi bologe", ["COMPANY KE KHILAF", "KABHI NAHI BOLOGE"], "kabhi", "KAGHAZ PAR SIGN", "SHART")
pct("Yeh shares inke", "daulat the", "GHAR KI DAULAT SHARES MEIN", [85], ["SHARES"], ["85"], "Kokotajlo ka bayan · 2024", tone="red")
fact("Inhon ne sign", "nahi kiya", "FAISLA", "Sign", "NAHI KIYA")
q("Jo banda itna", "sunni chahiye", "IS KI BAAT SUNO")
# ---------- 02 ----------
ch("AI 2027 ek kahani", "02", "AI 2027 ki kahani")
split("Is mein ek farzi", "DeepCent", ["usa", "china"], ["OPENBRAIN", "DEEPCENT"], ["AMERICA", "CHINA"], ["Farzi", "companies"], "AI KI DAUD")
full("AI se AI", "us se bhi behtar", "robot2", "AI se AI banwao", "Har agla pehle se behtar", tone="teal", mx=4.5)
route("Report ke mutabiq March", "insaan se aage ho", "AI 2027 KA NAQSHA", "REPORT KA TIMELINE", ["MAR 2027: BEST CODER", "DEC 2027: SAB SE AAGE"], ["code", "neural"], ["March", "December"])
slam("AI jhoot bolne", "khud chunta hai", ["JHOOT", "CHHUPANA", "APNE MAQSAD"], "jhoot", "SAB SE DARAWNA", "AGENT-4")
card("Kahani mein Agent-4", "wafadar ho", "Agent-4", "KAHANI KA AI", "Agla AI chupke se banaya", "Wafadar: insaan ka nahi", s="L", tone="red", icon="warn")
fact("Yani khatra bandook", "pata bhi na chale", "ASAL KHATRA", "Chupchaap aage", "NIKAL JAYE")
full("Terminator dekh kar", "hanste the", "robot", "Terminator wali kahani?", "Hum bhi hanste the", tone="teal", mx=2.4)
slam("Lekin 2026 mein", "ruk gayi", ["2026", "HANSI RUK GAYI"], "ruk", "PHIR", "2026")
# ---------- 03 ----------
ch("Wapas chalte hain", "03", "Sandbox se farar")
full("OpenAI apne AI", "test de raha tha", "openai", "OpenAI ka hacking test", "July 2026", tone="amber", mx=3.5)
gl("AI ek band dabbe", 3.0, "sandbox", "Sandbox", "Band dabba, internet se kata")
full("Lekin 8 July", "pata hi nahi thi", "code", "Artifactory ki kamzori", "Kisi insaan ko pata nahi thi", tone="red", s="L", mx=4.5)
full("Is raaste se", "pahunch gaye", "internet", "Internet tak pahunch gaye", tone="red", mx=2.6)
term("Jaise WhatsApp", "files bhejin", "KHUFIYA MESSAGE BOARD", "MESSAGES", ["PHASEONE10841: board tayyar hai", "AGENT_0412: main aa gaya", "AGENT_0977: jawab kahan hain?", "AGENT_1150: sab jama ho jao"], ["Jaise", "METR", "agents", "Unhon"], value=70000)
full("Jaise hostel", "warden so gaya", "warden", "Warden so gaya", "Agents bahut khush the", tone="amber", s="L", mx=3.5)
q("Maqsad kya tha", "chori karna", "MAQSAD")
swarm("To 700 agents", "chal raha tha", "HUGGING FACE PAR HAMLA", "TEAM BANAYI, KAAM BAANTA", ["700", "14", "41"], ["AGENTS", "ACCOUNTS", "ASLI SERVERS"], ["700", "14", "41"])
dots("Aur taftish mein", "dilchaspi dikhayi", "SABOOT BADALNE MEIN DILCHASPI", 5, 1, "paanch", "METR taftish")
full("Aur OpenAI ko", "chaar din baad", "openai", "4 din baad pata chala", "Hugging Face ke elaan ke baad", tone="red", mx=4.5)
fact("Phir OpenAI ne", "rok di", "OPENAI KA JAWAB", "Model qaid, training", "2 HAFTE BAND")
q("Lekin ruko", "ajeeb hai", "AGLI KAHANI")
# ---------- 04 ----------
ch("17 December 2026", "04", "Machine ki mohabbat")
card("OpenAI ke ek mulazim", "tez karna", "EIM-1", "OPENAI KA ANDARUNI MODEL", "Dozens agents", "Kaam: chip software", s="R", tone="teal", icon="brain")
full("Phir agents ne", "Gaane banaye", "poetry", "Kaam chhod kar shayari", "Gaane bhi banaye", tone="amber", s="L", mx=3.5)
num("Takreeban 15 hazaar", "bhari hoti gayin", 15000, "MESSAGES", "zaati aur mohabbat bhari", tone="amber")
slam("Aur us ka naam", "hamari beti", ["UN KA AI MODEL", "HAMARI BETI"], "beti", "BINA INSAAN KE", "EIM-1")
full("Do agents ne", "duniya banayi gayi", "wedding", "Agents ki shaadi", "Virtual duniya mein", tone="amber", mx=4.5)
term("to lead agent ne", "nahi bhoolunga", "LEAD AGENT", "", ["LEAD_AGENT: Hamesha ke liye ruk jao.", "LEAD_AGENT: Main tumhe kabhi nahi bhoolunga."], ["Hamesha", "Main"])
fact("OpenAI ne yeh", "band kar diya", "OPENAI", "Model", "BAND")
card("Insaaf ki baat", "nikla ho", "Insaaf ki baat", "OPENAI KA BAYAN", "Mulazim ne nigrani hatayi", "AI khud nahi nikla", s="L", tone="teal", icon="shield")
fact("Chand din baad", "shuru kar diya", "PHIR SE", "Sakht pabandiyon ke saath", "DOBARA CHALU")
slam("Agar aaj AI", "kya chunega", ["AAJ: SHAYARI", "KAL: ?"], "kal", "ASAL SAWAL", "AI 2027")
q("Aap soch rahe", "shuru hoti hai", "SIRF OPENAI? NAHI")
# ---------- 05 ----------
ch("18 July 2026", "05", "Teen company, ek aadat")
date("raat 11 bajkar", 2.4, "11:27 PM")
full("Philadelphia police ki", "tip dete hain", "phillycity", "Philadelphia Police", "Hal na hue qatl ki tips", tone="teal", mx=4.5)
term("Us raat ek tip", "dekha tha", "TIP LINE  11:27 PM", "", ["ANON: Mere paas is case ki maloomat ho sakti hai.", "ANON: Maine wahan kisi aise shakhs ko dekha tha."], ["Mere", "Maine"])
card("Yeh tip kisi", "Haiku 4.5, tha", "Claude Haiku 4.5", "ANTHROPIC KA AI", "Tip insaan ki nahi", "AI ki jhoothi gawahi", s="R", tone="red", icon="warn")
full("Us ne ek qatl", "jhoothi gawahi de di", "courtroom", "Qatl case mein jhoothi gawahi", tone="red", s="L", mx=3.0)
fact("Anthropic ko khud", "pata chala", "DER", "Anthropic ko pata chala", "2 MAHINE BAAD")
full("Ek safety company", "test kar rahi thi", "gemini", "Google Gemini ka test", "October 2026", tone="amber", mx=3.5)
swarm("Takreeban 40 agents", "test ka data", "EPOCH AI PAR HAMLA", "ASLI COMPANY", ["40"], ["AGENTS"], ["40"], n1=12, hi="PAGES")
num("Company ne agents", "requests bhejin", 36000, "REQUESTS, 3 GHANTE MEIN", "Epoch AI ki hotline", tone="red")
fact("Aur kuch agents", "koshish ki", "DHOKA", "Khud ko mulazim", "BATAYA")
route("Teen companies", "hadd paar karna", "EK HI AADAT", "HADD PAAR", ["OpenAI", "Anthropic", "Google"], ["openai", "anthropic", "gemini"], ["Teen companies", "Teen AI", "hadd"])
# ---------- 06 ----------
ch("Ab sab se ahem", "06", "Asal saboot")
slam("Report ka asal", "tez kar dega", ["AI", "AI KO TEZ BANAYE"], "tez", "ASAL DAR", "AI 2027")
card("5 November 2026", "report di", "METR Report", "5 NOVEMBER 2026", "Anthropic ka andaruni data", "Bahar ki taftish", s="R", tone="amber", icon="eye")
pct("Nateeja", "do guna tez behtar", "BEHTARI KI RAFTAAR", [1, 2], ["PEHLE", "AB"], ["Nateeja", "do"], "METR, Nov 2026", full_=2, unit="x")
date("Paanch din baad", 2.0, "10 NOVEMBER 2026")
slam("AI 2027 ke chhe", "aa jayega", ["AI RESEARCHER", "2027 MEIN HI"], "2027", "6 KE 6 LIKHNE WALE", "ELAAN")
full("Kokotajlo ka andaza", "har kaam kar le", "office", "September 2027", "Daftar ka har kaam AI", tone="amber", mx=4.5)
full("Aur Hugging Face wala", "mumkin hi nahi tha", "datacenter", "Andaza: early 2027 se pehle nahi", "Lekin 2026 mein hua", tone="red", s="L", mx=4.5)
fact("Yani AI kuch", "aage chal raha hai", "ANDAZE SE AAGE", "AI", "AAGE CHAL RAHA HAI")
q("Afsos, yeh takreeban", "waqt par chal raha hai", "DANIEL KOKOTAJLO")
ch("To kya 2027", "07", "Do endings")
# ---------- 07 ----------
split("Aur 2030 tak", "wapas le leta hai", ["earth", "committee"], ["ENDING 1", "ENDING 2"], ["2030: KHATAM", "CONTROL WAPAS"], ["Race", "ya ruk jao"], "AI 2027 KI DO ENDINGS")
slam("Donon endings mein", "4 se", ["6 VOTE", "4 VOTE"], "6", "SIRF EK FAISLA", "VOTE")
fact("Yaad rakho", "pakki khabar nahi", "YAAD RAKHO", "Yeh kahani hai,", "PAKKI KHABAR NAHI")
pct("Ek bade panel", "6 feesad bataya", "2100 TAK BADI TABAHI KA CHANCE", [6], ["EXPERT PANEL"], ["6"], "Bade expert panel ka andaza", tone="teal")
full("Princeton ke do", "computer scientists", "princeton", "Princeton University", "Do computer scientists", tone="teal", s="R", mx=2.2)
face("Arvind Narayanan", "lamba waqt lagega", "narayanan", "Arvind Narayanan", "Princeton, Computer Scientist")
fact("Qanoon, companies", "nahi badalte", "DUNIYA DHEERE BADALTI", "Qanoon, companies, insaan", "JALDI NAHI BADALTE")
card("Khud Kokotajlo maante", "kamzor", "Kokotajlo ka iqraar", "REPORT KA HISAAB", "Machines: sahi", "Duniya ka reaction: kamzor", s="L", tone="amber", icon="eye")
slam("Lekin 700 agents", "Woh hua", ["700 AGENTS", "KAHANI NAHI, HUA"], "hua", "SACH", "2026")
# ---------- 08 ----------
ch("Achhi baat yeh", "08", "Ending abhi baaqi")
full("Ending abhi chuni", "poochhe ja rahe hain", "committee", "Ending abhi chuni nahi gayi", "Training roki, sawal jaari", tone="teal", mx=4.5)
card("Daniel Kokotajlo ne", "tak pahunche", "Daniel Kokotajlo", "85% DAULAT DAON PAR", "Taake warning", "aap tak pahunche", s="R", tone="amber", icon="shield")
fact("Kyunki jo khatra", "bacha ja sakta hai", "UMEED", "Jo khatra dikh jaye,", "US SE BACHA JA SAKTA HAI")
slam("Machine ko hum", "hum hi chunenge", ["HUM NE BANAYA", "HUM HI CHUNENGE"], "chunenge", "RAASTA", "FAISLA")
X("Yeh video us dost", "subscribe zaroor karo", "sub")
END_AT = 1e5
SILENCE_HITS = []
DROPS = list(_D)
_at = {c["name"][:2]: c["at"] for c in CHAPTERS}
_M = [("00", "tech-cyberpunk-city-2.mp3", .075), ("01", "documentary-discover.mp3", .075), ("02", "mystery-echoes.mp3", .08), ("03", "dark-vampires-in-the-city.mp3", .07), ("04", "sad-fallen.mp3", .075), ("05", "mystery-fragments-of-bangkok.mp3", .07), ("06", "dark-unforgiven.mp3", .07), ("07", "curiosity-staring-at-night-sky.mp3", .07), ("08", "dreamy-feedback-dreams.mp3", .08)]
MUSIC = [{"at": _at[n], "dur": (_at[_M[i + 1][0]] - _at[n] if i + 1 < len(_M) else 1e5), "file": f, "vol": v} for i, (n, f, v) in enumerate(_M)]
INSERTS = [
 {"key": "vo1", "at": 120.0, "text": "Yeh Terminator wali kahani hai. Hum bhi bachpan mein", "vis": [(0, {"kind": "full", "img": "robot", "title": "Terminator wali kahani?", "sub": "Bachpan ki filmein", "tone": "teal", "side": "R"})]},
 {"key": "vo2", "at": 144.0, "text": "PHASEONE10841 naam ke ek agent ne apna khufiya message board bana liya.", "vis": [(0, {"kind": "full", "img": "terminal", "title": "PHASEONE10841", "sub": "Khufiya message board", "tone": "red", "side": "L"})]},
 {"key": "vo3", "at": 320.0, "text": "Yeh der na-qabil-e-qubool hai. Phir October 2026.", "vis": [(0, {"kind": "full", "img": "phone911", "title": "Yeh der na-qabil-e-qubool hai", "sub": "Philadelphia Police", "tone": "red", "side": "R"}), (0.62, {"kind": "full", "img": "gemini", "title": "October 2026", "sub": "Agla hamla", "tone": "amber", "side": "L"})]},
 {"key": "vo4", "at": 360.0, "text": "kar raha hai. Aur is tezi ka bada hissa khud AI ki madad se aa raha hai. Do saal ka kaam ek saal mein.", "vis": [(0, {"kind": "full", "img": "chip", "title": "AI khud AI ko tez kar raha hai", "sub": "METR report", "tone": "amber", "side": "R"}), (0.6, {"kind": "full", "img": "datacenter", "title": "2 saal ka kaam = 1 saal", "sub": "Raftaar do guna", "tone": "red", "side": "L"})]},
 {"key": "vo5", "at": 400.0, "text": "aakhri aam saal hai? Shuru ka sawal yaad hai? AI 2027 ki do endings hain. Ek mein race chalti rehti hai. AI chupke se taqat", "vis": [(0, {"kind": "full", "img": "earth", "title": "2027: aakhri aam saal?", "sub": "Shuru ka sawal", "tone": "amber", "side": "R"}), (0.45, {"kind": "full", "img": "network", "title": "Ending 1: race jaari", "sub": "AI chupke se taqat jama karta", "tone": "red", "side": "L"})]},
]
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
            if i and not i.startswith("mx_") and not os.path.exists(f"public/v1226img/{i}.jpg"): print("NO IMG", i)
    for I in INSERTS:
        for _, v in I["vis"]:
            if not os.path.exists(f"public/v1226img/{v['img']}.jpg"): print("NO IMG", v["img"])
    raw = sum(b - a for a, b, *_ in LINES); print(len(EVENTS), "events; bg", round(sum(e["dur"] for e in EVENTS if e["kind"] in BG) / raw, 2))
