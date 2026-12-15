"""v1214c: user ki apni (khamoshi-kati) file ke cuts -> FINAL_EDIT timeline par clip tukre. Use: python clips/build_v1214c.py <segs.json>"""
import json, sys, importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
argv, sys.argv = sys.argv, ["x", "none"]
sp = importlib.util.spec_from_file_location("bs", ROOT / "clips/build_spec.py"); bs = importlib.util.module_from_spec(sp); sp.loader.exec_module(bs)
P = bs.PLANS["v1214"]
words = json.loads((ROOT / "src/v1214cCaps.json").read_text(encoding="utf-8"))
KEEP = [(a + o, b + o) for a, b, o in json.loads(Path(argv[1]).read_text())]
EXT = json.loads(Path(argv[2]).read_text(encoding="utf-8")) if len(argv) > 2 else {}
clips = []
for n, (slug, l1, l2, segs) in enumerate(P["clips"], 1):
    segs = EXT.get(slug, segs)
    out, text = [], []
    for a, b, near in segs:
        s, e, t = bs.snap(words, a, b, near); text.append(t)
        out += [[round(max(s, x), 3), round(min(e, y), 3)] for x, y in KEEP if min(e, y) - max(s, x) > 0.1]
    dur = sum(round((e - s) * 30) for s, e in out) / 30
    clips.append({"n": n, "slug": slug, "hook": [l1, l2], "segs": out, "dur": round(dur, 1), "text": text})
    print(f"#{n:02d} {dur:5.1f}s {len(out)} tukre {slug}")
(ROOT / "clips/v1214c.json").write_text(json.dumps({"mode": "aroll", "src": P["src"], "aroll": P["aroll"], "tag": P["tag"], "vid": "v1214", "caps": "v1214cCaps.json", "clips": clips}, ensure_ascii=False, indent=1), encoding="utf-8")
