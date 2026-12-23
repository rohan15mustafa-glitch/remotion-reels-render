"""v1218: Wikipedia articles ki lead images (sirf free license: PD/CC0/CC-BY/CC-BY-SA) -> public/v1218img/<key>.jpg + credits.json"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
OUT = Path("public/v1218img"); OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "video-edit-helper/1.0 (personal project)"}
A = {
 "parker": "Geoff Parker", "baker": "Robin Baker (biologist)", "hamilton": "W. D. Hamilton", "hurst": "Laurence Hurst", "sinclair": "Andrew Sinclair (geneticist)", "goodfellow": "Peter Goodfellow (geneticist)",
 "lovell": "Robin Lovell-Badge", "kuroiwa": "Asato Kuroiwa", "graves": "Jenny Graves", "hughes": "Jennifer F. Hughes", "page": "David C. Page", "fisher": "Ronald Fisher", "maynard": "John Maynard Smith",
 "bangio": "Bangiomorpha", "baffin": "Baffin Island", "chlamy": "Chlamydomonas reinhardtii", "chlamy2": "Chlamydomonas", "volvox": "Volvox", "volvox2": "Volvox carteri", "tetra": "Tetrahymena", "schizo": "Schizophyllum commune",
 "amami": "Amami Ōshima", "spinyrat": "Ryukyu spiny rat", "spinyrat2": "Tokudaia", "whiptail": "New Mexico whiptail", "whiptail2": "Cnemidophorus", "celegans": "Caenorhabditis elegans", "serratia": "Serratia marcescens",
 "ychr": "Y chromosome", "xchr": "X chromosome", "xy": "XY sex-determination system", "sry": "Sex-determining region Y protein", "sox9": "SOX9", "mito": "Mitochondrion", "ovum": "Egg cell", "sperm": "Spermatozoon", "fert": "Fertilisation", "fert2": "Human fertilization",
 "macaque": "Rhesus macaque", "karachi": "Karachi", "tandoor": "Tandoor", "dna": "DNA", "hokkaido": "Hokkaido University", "newmexico": "New Mexico", "redalgae": "Red algae", "karyo": "Karyotype", "un": "Headquarters of the United Nations", "mandi": "Marketplace", "mouse": "House mouse",
 "r_lock": "Padlock", "r_lovelock": "Love lock", "r_fork": "Road junction", "r_hall": "Lecture hall", "r_mush": "Mushroom", "r_mush2": "Armillaria", "r_naan": "Naan", "r_market": "Bazaar", "r_infant": "Infant", "r_empress": "Empress Market",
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
