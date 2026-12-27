"""v1221: Wikipedia articles ki lead images (sirf free license: PD/CC0/CC-BY/CC-BY-SA) -> public/v1221img/<key>.jpg + credits.json"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
OUT = Path("public/v1221img"); OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) EditHelper/1.0"}
A = {
 "musk": "Elon Musk", "altman": "Sam Altman", "georgieva": "Kristalina Georgieva", "hitler": "Adolf Hitler",
 "goldman": "Goldman Sachs Tower", "imfhq": "International Monetary Fund", "openai": "OpenAI", "chatgpt": "ChatGPT",
 "yap": "Yap", "raistone": "Rai stones", "palau": "Palau", "outrigger": "Outrigger boat", "bamboo": "Bamboo raft",
 "weimar": "Hyperinflation in the Weimar Republic", "papiermark": "German Papiermark", "reichsbank": "Reichsbank",
 "zimbabwe": "Hyperinflation in Zimbabwe", "zimdollar": "Zimbabwean dollar", "harare": "Harare", "bread": "Bread",
 "cotton": "Cotton", "tailor": "Tailor", "farmer": "Farmer", "factory": "Factory", "robotarm": "Industrial robot", "humanoid": "Humanoid robot", "optimus": "Optimus (robot)",
 "datacenter": "Data center", "gpu": "Graphics processing unit", "ubi": "Universal basic income", "kenya": "Kenya", "givedirectly": "GiveDirectly", "mpesa": "M-Pesa",
 "cbdc": "Central bank digital currency", "ecny": "Digital renminbi", "smartphone": "Smartphone", "cheque": "Cheque",
 "margalla": "Margalla Hills", "islamabad": "Islamabad", "beachhouse": "Beach house", "doctor": "Physician", "teacher": "Teacher",
 "coins": "Coin", "banknote": "Banknote", "bank": "Bank", "money": "Money", "barter": "Barter", "suitcase": "Suitcase",
 "newspaper": "Newspaper", "coffee": "Coffee", "car": "Car", "agi": "Artificial general intelligence", "automation": "Automation",
 "unemployment": "Unemployment", "tsunami": "Tsunami", "x": "X (social network)", "fortune": "Fortune (magazine)", "gold": "Gold", "land": "Real estate",
 "worldmap": "World", "pacific": "Pacific Ocean", "painting": "Painting", "travel": "Travel", "family": "Family", "wall": "Separation barrier", "skyscraper": "Skyscraper",
 "migrant": "Migrant worker", "pakistan": "Pakistan", "wealth": "Wealth inequality in the United States", "celebrity": "Celebrity", "hourglass": "Hourglass",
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
        d = api({"action": "query", "titles": "File:" + name, "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": 1600})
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
