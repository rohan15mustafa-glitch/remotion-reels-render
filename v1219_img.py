"""v1219: Wikipedia articles ki lead images (sirf free license: PD/CC0/CC-BY/CC-BY-SA) -> public/v1219img/<key>.jpg + credits.json"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
OUT = Path("public/v1219img"); OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "video-edit-helper/1.0 (personal project)"}
A = {
 "freud": "Sigmund Freud", "freudbook": "The Interpretation of Dreams", "aserinsky": "Eugene Aserinsky", "kleitman": "Nathaniel Kleitman", "revonsuo": "Antti Revonsuo", "hoel": "Erik Hoel", "jouvet": "Michel Jouvet",
 "lincoln": "Abraham Lincoln", "lamon": "Ward Hill Lamon", "kerr": "Christopher Kerr", "whitehouse": "White House", "assass": "Assassination of Abraham Lincoln", "ford": "Ford's Theatre", "lincolnfun": "State funeral of Abraham Lincoln",
 "chicago": "University of Chicago", "chicagocity": "Chicago", "buffalo": "Buffalo, New York", "nightmare": "The Nightmare", "paralysis": "Sleep paralysis", "cairo": "Cairo", "turkey": "Istanbul", "italy": "Italy", "eeg": "Electroencephalography", "remhyp": "Rapid eye movement sleep", "psg": "Polysomnography",
 "neuron": "Neuron", "hypo": "Hypothalamus", "hippo": "Hippocampus", "mouse": "Laboratory mouse", "cat": "Cat", "catsleep": "Cat behavior", "parkinson": "Parkinson's disease", "brainstem": "Brainstem", "sleep": "Sleep", "dream": "Dream", "lucid": "Lucid dream", "saber": "Smilodon", "cave": "Lascaux", "lyon": "Lyon", "copenhagen": "Copenhagen", "northwestern": "Northwestern University", "moon": "Moon", "braille": "Braille", "faisal": "Faisal Mosque", "crowd": "Crowd", "medina": "Al-Masjid an-Nabawi", "tea": "Masala chai", "cinema": "Movie theater", "finland": "University of Turku", "hospice": "Hospice", "potato": "Potato", "nightsky": "Milky Way", "mouse2": "House mouse", "cat2": "Kitten", "rome": "Rome", "northw2": "Evanston, Illinois", "buffalo2": "Buffalo City Hall", "badshahi": "Badshahi Mosque", "clock": "Clock", "eye": "Human eye", "istanbul2": "Hagia Sophia",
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
