"""Wikipedia articles ki lead images (sirf free license: PD/CC0/CC-BY/CC-BY-SA) -> public/v1214img/<key>.jpg + credits.json"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
OUT = Path("public/v1214img"); OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "video-edit-helper/1.0 (personal project)"}
A = {
 "eeg": "Electroencephalography", "eegwave": "Neural oscillation", "hospital": "Hospital", "icu": "Intensive care unit", "monitor": "Cardiac monitoring",
 "heartattack": "Cardiac arrest", "brain": "Human brain", "neuron": "Neuron", "flatline": "Asystole", "switch": "Circuit breaker",
 "michigan": "University of Michigan", "borjigin": "Jimo Borjigin", "rat": "Laboratory rat", "gamma": "Gamma wave", "orchestra": "Orchestra",
 "ventilator": "Medical ventilator", "cortex": "Posterior cortical hot zone", "parietal": "Parietal lobe",
 "berlin": "Berlin", "charite": "Charité", "dreier": "Jens Dreier", "depol": "Spreading depolarization", "blackout": "2003 Northeast blackout",
 "cpr": "Cardiopulmonary resuscitation", "parnia": "Sam Parnia", "nde": "Near-death experience", "dimmer": "Dimmer",
 "ubc": "University of British Columbia", "hearing": "Hearing", "hospice": "Hospice", "hands": "Palliative care",
 "yale": "Yale University", "pig": "Domestic pig", "brainex": "BrainEx", "dmt": "N,N-Dimethyltryptamine", "tunnel": "Tunnel",
 "zemmar": "Ajmal Zemmar", "memory": "Memory", "dream": "Dream", "hair": "Hair", "nail": "Nail (anatomy)", "skull": "Skull",
 "worldpop": "World population", "rumor": "Rumor", "oxygen": "Oxygen", "blood": "Blood", "candle": "Candle",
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
