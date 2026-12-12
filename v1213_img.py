"""Wikipedia articles ki lead images (sirf free license: PD/CC0/CC-BY/CC-BY-SA) -> public/v1213img/<key>.jpg + credits.json"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
OUT = Path("public/v1213img"); OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "video-edit-helper/1.0 (personal project)"}
A = {
 "pripyat": "Pripyat", "london": "London", "newyork": "New York City", "tokyo": "Tokyo", "traffic": "Traffic congestion",
 "plane": "Airliner", "cockpit": "Cockpit", "factory": "Factory", "powerst": "Power station", "supermarket": "Supermarket",
 "cat": "Cat", "zoo": "Zoo", "lion": "Lion", "elephant": "Elephant", "deer": "Deer", "fox": "Red fox",
 "pollution": "Air pollution", "weed": "Weed", "vine": "Vine", "nest": "Bird nest",
 "ocean": "Ocean", "whale": "Humpback whale", "fishing": "Commercial fishing", "subway": "Rapid transit", "chernobyl": "Chernobyl Exclusion Zone",
 "wolf": "Wolf", "rust": "Rust", "bridge": "Bridge", "tree_temple": "Ta Prohm", "concrete": "Concrete degradation", "eiffel": "Eiffel Tower",
 "burj": "Burj Khalifa", "liberty": "Statue of Liberty", "airport": "Ellinikon International Airport", "station": "Canfranc International railway station",
 "tacoma": "Tacoma Narrows Bridge (1940)", "storm": "Storm surge", "plastic": "Microplastics", "ruins": "Ruins", "stonehenge": "Stonehenge",
 "pyramids": "Giza pyramid complex", "angkor": "Angkor Wat",
 "strata": "Stratigraphy", "apollo": "Apollo 11", "moon": "Moon", "earthrise": "Earthrise", "bluemarble": "The Blue Marble",
 "darkcity": "Power outage", "nightcity": "Light pollution", "wetland": "Everglades", "river": "Amazon River", "sunken": "Baiae", "flood": "Effects of Hurricane Katrina in New Orleans", "dog": "Free-ranging dog", "overgrown": "Hashima Island", "kolman": "Kolmanskop", "nightsat": "Earth at night",
 "rainforest": "Amazon rainforest", "tv": "Television set", "phone": "Smartphone", "highway": "Highway", "glacier": "Climate change",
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
