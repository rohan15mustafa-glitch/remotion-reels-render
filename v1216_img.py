"""Wikipedia articles ki lead images (sirf free license: PD/CC0/CC-BY/CC-BY-SA) -> public/v1216img/<key>.jpg + credits.json"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
OUT = Path("public/v1216img"); OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "video-edit-helper/1.0 (personal project)"}
A = {
 "silo": "Titan Missile Museum", "launch": "Missile launch facility", "blastdoor": "Cheyenne Mountain Complex", "cash": "United States one-hundred-dollar bill", "food": "Canning", "hunger": "Bread line",
 "swissalps": "Matterhorn", "hacker": "Computer keyboard", "contract": "Signature", "soldier": "World War I", "mask": "Mask", "supermarket": "Supermarket", "bodyguard": "Bodyguard",
 "rushkoff": "Douglas Rushkoff", "zuck": "Mark Zuckerberg", "thiel": "Peter Thiel", "hoffman": "Reid Hoffman", "varsavsky": "Martin Varsavsky",
 "ilya": "Ilya Sutskever", "karenhao": "Karen Hao", "trump": "Donald Trump", "kauai": "Kauai", "napali": "Nā Pali Coast State Park", "desert": "Desert", "resort": "Resort",
 "nz": "New Zealand", "nzsouth": "Southern Alps", "queenstown": "Queenstown, New Zealand", "nzpass": "New Zealand passport", "buenos": "Buenos Aires", "argentina": "Pampas", "patagonia": "Patagonia",
 "titan": "LGM-25C Titan II", "atlas": "SM-65 Atlas", "survival": "Survival Condo Project", "vivos": "Vivos (underground shelter)", "igloo": "Black Hills Ordnance Depot", "bunker": "Bunker", "fallout": "Fallout shelter",
 "titanic": "Titanic", "sinking": "Sinking of the Titanic", "lifejacket": "Personal flotation device", "swiss": "Switzerland", "sonnenberg": "Sonnenberg Tunnel", 
 "nuke": "Nuclear weapon", "mushroom": "Mushroom cloud", "storm": "Tropical cyclone", "virus": "Virus", "drought": "Drought", "wildfire": "Wildfire",
 "jet": "Business jet", "island": "Private island", "phone": "Smartphone", "concrete": "Concrete", "excavator": "Excavator", "passport": "Passport", "tunnel": "Tunnel", "carpenter": "Carpentry", "electrician": "Electrician",
 "paypal": "PayPal", "facebook": "Meta Platforms", "openai": "OpenAI", "datacenter": "Data center", "robot": "Humanoid robot", "padlock": "Padlock", "pool": "Swimming pool", "gym": "Gym", "cinema": "Movie theater",
 "earth": "Earth", "kansas": "Kansas", "sdakota": "South Dakota", "hands": "Handshake", "wall": "Stone wall", "losangeles": "Los Angeles", "miami": "Miami", "bbc": "Broadcasting House", 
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
