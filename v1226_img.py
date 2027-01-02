"""v1226: Wikipedia articles ki lead images (sirf free license: PD/CC0/CC-BY/CC-BY-SA) -> public/v1226img/<key>.jpg + credits.json"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
OUT = Path("public/v1226img"); OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) EditHelper/1.0"}
A = {
 "kokotajlo": "Daniel Kokotajlo", "kapoor": "Sayash Kapoor", "hf": "Hugging Face", "huang": "AI 2027", "hf": "Hugging Face", "openai": "OpenAI", "anthropic": "Anthropic", "gemini": "Google Gemini",
 "narayanan": "Arvind Narayanan", "princeton": "Princeton University", "philly": "Philadelphia Police Department", "phillycity": "Philadelphia City Hall",
 "datacenter": "Data center", "server": "Server (computing)", "rack": "19-inch rack", "hacker": "Security hacker", "password": "Password",
 "chip": "Integrated circuit", "gpu": "Graphics processing unit", "sandbox": "Sandbox (computer security)", "internet": "Internet",
 "robot": "Robot", "terminator": "Terminator (franchise)", "nyc": "Manhattan", "ussr": "Cold War", "china": "Shanghai", "usa": "Washington, D.C.",
 "poetry": "Poetry", "wedding": "Wedding", "sutskever": "Ilya Sutskever", "altman": "Sam Altman", "amodei": "Dario Amodei",
 "chatgpt": "ChatGPT", "claude": "Claude (language model)", "network": "Computer network", "code": "Source code", "matrix": "Binary code",
 "office": "Office", "vote": "Voting", "committee": "Committee", "earth": "Earth", "handshake": "Handshake", "courtroom": "Courtroom",
 "phone911": "9-1-1", "hostel": "Dormitory", "whatsapp": "WhatsApp", "ai": "Artificial intelligence", "neural": "Neural network (machine learning)",
 "superint": "Superintelligence", "alignment": "AI alignment", "xrisk": "Existential risk from artificial intelligence", "lab": "Laboratory",
 "moneybag": "Equity (finance)", "sf": "San Francisco", "ladder": "Ladder", "fork": "Fork in the road", "lock": "Padlock", "cctv": "Closed-circuit television",
}
def get(url):
    for i in range(6):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(8 * (i + 1))
    raise RuntimeError("429 baar baar")
def api(params):
    return json.loads(get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({**params, "format": "json"})))
credits = {}
have = {f.stem for f in OUT.glob("*.jpg")}
for k in (sys.argv[1:] or [k for k in A if k not in have]):
    time.sleep(3)
    try:
        d = api({"action": "query", "titles": A[k], "prop": "pageimages", "piprop": "name", "redirects": 1})
        pg = next(iter(d["query"]["pages"].values()))
        name = pg.get("pageimage")
        if not name: print(k, "NO IMAGE"); continue
        d = api({"action": "query", "titles": "File:" + name, "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": 2560})
        ii = next(iter(d["query"]["pages"].values()))["imageinfo"][0]
        m = ii.get("extmetadata", {})
        lic = m.get("LicenseShortName", {}).get("value", "")
        nonfree = m.get("NonFree", {}).get("value", "")
        if nonfree or not re.search(r"public domain|pd|cc0|cc by|cc-by|fal|attribution|gfdl", lic, re.I) or re.search(r"\bnc\b|-nc|\bnd\b|-nd", lic, re.I):
            print(k, "SKIP license:", lic or "?", nonfree); continue
        if name.lower().endswith((".svg",)):
            pass
        url = ii.get("thumburl") or ii["url"]
        data = get(url)
        (OUT / f"{k}.jpg").write_bytes(data)
        artist = re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip()[:50]
        credits[k] = {"file": name, "license": lic, "artist": artist}
        print(k, "OK", name, "|", lic)
    except Exception as e:
        print(k, "ERR", str(e)[:80])
cp = OUT / "credits.json"
old = json.loads(cp.read_text(encoding="utf-8")) if cp.exists() else {}
old.update(credits); cp.write_text(json.dumps(old, ensure_ascii=False, indent=1), encoding="utf-8")
