"""v1226: LINES + EVENTS (RAW timeline) -> cut timeline par remap -> src/v1226Caps.json + src/v1226Plan.json"""
import json, math
from pathlib import Path
from v1226_lines import LINES
from v1226_events import EVENTS, AMBER, RED, CHAPTERS, MUSIC, SILENCE_HITS, END_AT, DROPS, INSERTS
import wave
def _o2n(t):
    return t
DROPS = [(_o2n(a), _o2n(b)) for a, b in DROPS]
# (v1219 ke purane drops hata diye)

keep = []
for a, b in json.loads(Path("analysis/v1226.silkeep.json").read_text()):
    segs = [(a, b)]
    for da, db in DROPS:
        nxt = []
        for x, y in segs:
            if db <= x or da >= y:
                nxt.append((x, y))
                continue
            if x < da:
                nxt.append((x, da))
            if db < y:
                nxt.append((db, y))
        segs = nxt
    keep += [s for s in segs if s[1] - s[0] > 0.12]
keep = [(a, b) for a, b in keep if any(min(b, l[1]) - max(a, l[0]) > 0.05 for l in LINES)]
# har cut 24fps frame par: video aur aawaz ka tukra bilkul barabar -> concat mein drift 0
keep = [(round(a * 24) / 24, round(b * 24) / 24) for a, b in keep]
Path("analysis/v1226.keep.json").write_text(json.dumps(keep))
DUR = round(sum(b - a for a, b in keep), 3)  # inserts baad mein jode jaate hain


def old2new(t):
    return t
PAD = 0.05
INS = []
for it in INSERTS:
    w = Path(f"public/v1226vo/{it['key']}.wav")
    if not w.exists():
        continue
    with wave.open(str(w)) as f:
        vd = f.getnframes() / f.getframerate()
    INS.append({**it, "pn": it["at"], "vd": round(vd, 3), "D": math.ceil((vd + 2 * PAD) * 24) / 24})
def shift_new(tn, start=False):  # start=True: jo cheez theek insert ki jagah SHURU ho woh insert ke BAAD aati hai
    return sum(i["D"] for i in INS if i["pn"] < tn + (1e-6 if start else -1e-6))
def remap(t, start=False):
    tn = old2new(t)
    return round(remap_new(tn) + shift_new(tn, start), 3)
def remapj(tn):
    return round(remap_new(tn) + shift_new(tn), 3)
def remap_new(t):
    off = 0.0
    for a, b in keep:
        if t < a:
            return round(off, 4)
        if t <= b:
            return round(off + t - a, 3)
        off += b - a
    return round(off, 4)


# ---- captions: har line ke words, lambai ke hisaab se time ----
caps = []
for a, b, text, _c in LINES:
    s, e = remap(a, True), remap(b)
    if e - s < 0.15:
        continue
    words = text.split()
    tot = sum(len(w) + 2 for w in words)
    t = s
    for w in words:
        d = (e - s) * (len(w) + 2) / tot
        caps.append({"text": w, "s": round(t, 3), "e": round(t + d, 3)})
        t += d
for n, i in enumerate(INS):
    # ek hi jagah par kai inserts -> ek ke baad ek (vcut jaisi tarteeb)
    i["cut"] = round(remapj(i["pn"]) + sum(x["D"] for x in INS[:n] if x["pn"] == i["pn"]), 3)
    s0 = i["cut"] + PAD
    words = i["text"].split(); tot = sum(len(w) + 2 for w in words); t = s0
    for w in words:
        d = i["vd"] * (len(w) + 2) / tot
        caps.append({"text": w, "s": round(t, 3), "e": round(t + d, 3)}); t += d
caps.sort(key=lambda c: c["s"])
DUR = round(DUR + sum(i["D"] for i in INS), 3)
Path("analysis/v1226.inserts.json").write_text(json.dumps([{"pn": i["pn"], "vs": i.get("vs", i["pn"]), "D": i["D"], "pad": PAD, "wav": f"public/v1226vo/{i['key']}.wav"} for i in INS]))
Path("src/v1226Caps.json").write_text(json.dumps(caps, ensure_ascii=False), encoding="utf-8")

# ---- events ----
evs = []
for ev in EVENTS:
    ev = dict(ev)
    raw = ev["at"]
    a = remap(raw, True)
    b = remap(raw + ev["dur"])
    ev["at"], ev["dur"] = a, round(max(0.4, b - a), 3)
    if "cellsAt" in ev:
        ev["cellsAt"] = [remap(c) for c in ev["cellsAt"]]
    if "states" in ev:
        ev["states"] = [[remap(x), p, y] for x, p, y in ev["states"]]
    if ev["kind"] == "cd" and "from" in ev:
        ev["from"] = round(remap(raw + ev["from"]) - a, 3)
    evs.append(ev)
evs.sort(key=lambda e: e["at"])

# ---- speaker box keys from bg events ----
keys = [{"at": 0, "box": "FULL", "morph": 0}]
for ev in evs:
    k = ev["kind"]
    if k == "side":
        keys.append({"at": ev["at"], "box": "LEFT" if ev.get("side", "R") == "R" else "RIGHT", "morph": 0.45})
        keys.append({"at": ev["at"] + ev["dur"] - 0.4, "box": "FULL", "morph": 0.4})
    elif k in ("full", "brain"):
        keys.append({"at": ev["at"], "box": "HIDE", "morph": 0})
        if not ev.get("nobub"):
            keys.append({"at": ev["at"] + 0.25, "box": "BUBBLE_L" if ev.get("side") == "L" else "BUBBLE", "morph": 0})
        keys.append({"at": ev["at"] + ev["dur"], "box": "FULL", "morph": 0})
    elif k in ("stageC", "chapter", "cnslam", "cnsplit", "cd", "blueprint", "satiate", "agecurve", "loop", "route", "tug", "trace", "cycle", "swarm", "term", "gauge", "fork", "depth", "sizewar", "eggscale", "paper", "pct", "dots", "eog", "bars"):
        keys.append({"at": ev["at"], "box": "HIDE", "morph": 0})
        keys.append({"at": ev["at"] + ev["dur"], "box": "FULL", "morph": 0})
    elif k == "end":
        keys.append({"at": ev["at"], "box": "LEFT", "morph": 0.5})
_BG = ("brain", "side", "full", "stageC", "chapter", "cnslam", "cnsplit", "cd", "blueprint", "satiate", "agecurve", "loop", "route", "tug", "trace", "cycle", "swarm", "term", "gauge", "fork", "depth", "sizewar", "eggscale", "paper", "pct", "dots", "eog", "bars", "brain")
# pichle scene ka "FULL wapas" agle scene ke andar na gire (warna speaker us ke upar aa jata hai)
keys = [k for k in keys if not (k["box"] == "FULL" and any(e["kind"] in _BG and e["at"] - 0.01 <= k["at"] < e["at"] + e["dur"] - 0.45 for e in evs))]
keys.sort(key=lambda k: k["at"])
for i in INS:
    a, b = i["cut"], i["cut"] + i["D"]
    prev = [k for k in keys if k["at"] <= a]
    box = prev[-1]["box"] if prev else "FULL"
    after = [k for k in keys if a < k["at"] <= b]
    keys = [k for k in keys if not (a < k["at"] <= b)]
    keys += [{"at": a, "box": "HIDE", "morph": 0}, {"at": b, "box": after[-1]["box"] if after else box, "morph": 0}]
    keys.sort(key=lambda k: k["at"])
    vis = i.get("vis") or [(0, i)]  # vis = [(insert ka hissa 0-1, scene)...]
    for n, (fr, v) in enumerate(vis):
        x0, x1 = round(a + fr * i["D"], 3), round(a + (vis[n + 1][0] if n + 1 < len(vis) else 1) * i["D"], 3)
        e = {"at": x0, "dur": round(x1 - x0, 3), "nobub": True, **{k: w for k, w in v.items() if k not in ("key", "text", "vis", "pn", "vs", "vd", "D", "cut", "at", "cells")}}
        if "cells" in v: e["cellsAt"] = [round(x0 + c, 3) for c in v["cells"]]
        evs.append(e)
evs.sort(key=lambda e: e["at"])

# ---- punch-ins: har line ke shuru par jo speaker FULL ho (min 4s gap) ----
def busy(t):
    return any(e["kind"] in ("tug", "trace", "cycle", "swarm", "term", "route", "gauge", "side", "full", "stageC", "chapter", "end", "cnslam", "cnsplit", "cd", "blueprint", "satiate", "agecurve", "loop", "fork", "depth", "sizewar", "eggscale", "paper", "pct", "dots", "eog", "bars", "brain") and e["at"] - 0.5 <= t <= e["at"] + e["dur"] + 0.5 for e in evs)

punch, last = [], -10
for a, b, *_ in LINES:
    t = remap(a)
    if t - last >= 4.5 and not busy(t):
        punch.append(t)
        last = t

# ---- transitions + sfx ----
leaks, flashes, dips, sfx = [], [], [], []
side_n = 0
for ev in evs:
    k, a = ev["kind"], ev["at"]
    if k == "side":
        side_n += 1
        if side_n % 2:
            sfx.append([a, "slide/tech-transition-slide.mp3", 0.15])
        sfx.append([a + 0.6, "pop/dry-pop-up.mp3", 0.22])
    elif k == "full":
        leaks.append(a)
        sfx.append([a - 0.25, "whoosh/air-woosh.mp3", 0.3])
    elif k == "stageC":
        sfx.append([a - 0.2, "whoosh/fast-small-sweep.mp3", 0.28])
        leaks.append(a + ev["dur"])
    elif k == "chapter":
        sfx.append([a, "impact/whoosh-deep-impact.mp3", 0.32])
    elif k == "echo":
        sfx.append([a - 0.05, "glitch/glitch-rewind-transition.mp3", 0.22])
    elif k == "meter":
        sfx.append([a + 0.1, "pop/dry-pop-up.mp3", 0.25])
        for x in ev["states"][1:]:
            sfx.append([x[0], "click/interface-device-click.mp3", 0.35])
    elif k == "blueprint":
        sfx += [[a, "whoosh/air-woosh.mp3", 0.28], [ev["cellsAt"][0], "slide/tech-transition-slide.mp3", 0.2], [ev["cellsAt"][1] + 0.2, "impact/short-bass-hit.mp3", 0.4]]
    elif k == "satiate":
        sfx.append([a, "typing/soft-digital-typing.mp3", 0.3])
    elif k in ("agecurve", "loop", "route", "tug", "trace", "cycle", "swarm", "term"):
        sfx.append([a - 0.1, "whoosh/fast-small-sweep.mp3", 0.28])
    elif k == "trace":
        sfx += [[c, "impact/short-bass-hit.mp3", 0.4] for c in ev.get("cellsAt", [])]
    elif k == "jolt":
        sfx.append([a, "impact/short-bass-hit.mp3", 0.45])
    elif k == "gauge":
        sfx.append([a, "whoosh/air-woosh.mp3", 0.28])
        sfx += [[c, "impact/short-bass-hit.mp3", 0.3] for c in ev.get("cellsAt", [])[1:]]
    elif False:
        sfx.append([a - 0.1, "whoosh/fast-small-sweep.mp3", 0.28])
    elif k == "fork":
        sfx += [[a, "whoosh/air-woosh.mp3", 0.28], [ev["cellsAt"][0], "camera/camera-shutter.mp3", 0.3], [ev["cellsAt"][1], "impact/short-bass-hit.mp3", 0.4]]
    elif k in ("sizewar", "eggscale", "bars"):
        sfx.append([a, "whoosh/air-woosh.mp3", 0.28])
        sfx += [[c, "impact/short-bass-hit.mp3", 0.28] for c in ev.get("cellsAt", [])]
    elif k == "paper":
        sfx += [[a, "whoosh/air-woosh.mp3", 0.28], [(ev.get("cellsAt") or [a + 0.9])[0], "slide/tech-transition-slide.mp3", 0.22]]
    elif k in ("pct", "dots", "eog"):
        sfx.append([a, "whoosh/fast-small-sweep.mp3", 0.28])
        sfx += [[c, "click/interface-device-click.mp3", 0.3] for c in ev.get("cellsAt", [])]
    elif k == "depth":
        sfx.append([a, "whoosh/air-woosh.mp3", 0.28])
        sfx += [[c, "impact/short-bass-hit.mp3", 0.28] for c in ev["cellsAt"]]
    elif k == "fact":  # signature sting, sirf FACT par
        sfx.append([a, "whoosh/fast-small-sweep.mp3", 0.3])
        sfx.append([a + 0.08, "click/select-click.mp3", 0.4])
    elif k in ("float", "counter", "glossary"):
        sfx.append([a + 0.1, "pop/dry-pop-up.mp3", 0.25])
    elif k == "date":
        sfx.append([a + 0.12, "typing/soft-digital-typing.mp3", 0.22])
    elif k == "quote":
        sfx.append([a, "impact/whoosh-deep-impact.mp3", 0.28])
    elif k == "cnslam":  # freeze/flash/shutter KHATAM
        sfx.append([a - 0.1, "whoosh/fast-small-sweep.mp3", 0.28])
        sfx.append([a + 0.15, "impact/whoosh-deep-impact.mp3", 0.26])
    elif k == "cnsplit":
        sfx.append([a, "impact/whoosh-deep-impact.mp3", 0.3])
        sfx.append([a + 0.5, "glitch/small-electric-glitch.mp3", 0.25])
    elif k == "ledger":
        sfx.append([a, "whoosh/fast-small-sweep.mp3", 0.3])
        sfx.append([a + 1.1, "click/select-click.mp3", 0.35])
    elif k == "cd":
        sfx.append([a, "impact/single-heart-beat.mp3", 0.4])
        for c in ev.get("cellsAt", []):
            sfx.append([c, "click/interface-device-click.mp3", 0.3])
    elif k == "face":
        sfx.append([a + 0.1, "pop/dry-pop-up.mp3", 0.25])
    elif k == "sub":
        sfx.append([a + 0.55, "click/classic-click.mp3", 0.4])
    elif k == "dip":
        dips.append([a, a + ev["dur"]])
    elif k == "flash":
        flashes.append(a)
        sfx.append([a - 0.03, "impact/short-bass-hit.mp3", 0.4])
    elif k == "end":
        leaks.append(a)
        sfx += [[a - 0.2, "whoosh/air-woosh.mp3", 0.3], [a + 0.05, "pop/dry-pop-up.mp3", 0.25], [a + 0.28, "pop/dry-pop-up.mp3", 0.25], [a + 0.52, "pop/dry-pop-up.mp3", 0.25], [a + 1.4, "pop/hard-pop-click.mp3", 0.3], [a + 2.45, "click/classic-click.mp3", 0.4]]
for p in punch[2::3]:
    sfx.append([p, "impact/quick-zoom-impact.mp3", 0.16])

# SFX RULE (user 2027-01-01): kam aur halki. Sirf bade moment (impact/heart/shutter/glitch) ya acchi transition par; baaqi whoosh/pop/click sirf jab 4s tak koi aur aawaz na ho; sab 55% volume.
_BIG = ("impact/", "camera/", "glitch/")
_s2, _last = [], -99
for t, fn, v in sorted(sfx):
    if fn.startswith(_BIG) or t - _last >= 4.0:
        _s2.append([t, fn, round(v * 0.55, 3)]); _last = t
sfx = _s2
evs = [e for e in evs if e["kind"] not in ("dip", "flash")]
flashes = flashes[::max(1, math.ceil(len(flashes) / 4))][:4]  # style: white flash max 4

# ---- clip jor (har 8s) par transitions: 9 qisam, block mein shuffle, lagatar do same nahi ----
import random
rng = random.Random(1224)
TYPES = ["zoom", "blink", "whip", "dream", "sweep", "push", "iris", "spin", "strips", "leak", "defocus", "blink", "dream", "sweep"]  # v1226 naye: blink (palkein), dream (narm dhundla), sweep (rose patti)
raw_joins = json.loads(Path("analysis/v1226.joins.json").read_text())["joins"]
BGK = ("side", "full", "stageC", "chapter", "end", "cnslam", "cnsplit", "cd", "blueprint", "satiate", "agecurve", "loop", "route", "tug", "trace", "cycle", "swarm", "term", "gauge", "fork", "depth", "sizewar", "eggscale", "paper", "pct", "dots", "eog", "bars", "brain")
starts = [e["at"] for e in evs if e["kind"] in BGK] + [e["at"] + e["dur"] for e in evs if e["kind"] in BGK]
joins, seq, last = [], [], None
for rj in raw_joins:
    t = remapj(rj)
    if any(abs(t - x) < 0.45 for x in starts + leaks + flashes):
        continue
    if not seq:
        seq = TYPES[:]
        rng.shuffle(seq)
        if seq[0] == last:
            seq.append(seq.pop(0))
    k = seq.pop(0)
    if k in ("echo", "strips", "dream") and any(e["kind"] in BGK and e["at"] - 0.5 <= t <= e["at"] + e["dur"] + 0.5 for e in evs):
        k = "zoom" if last != "zoom" else "defocus"  # ghost/pattiyan sirf jab speaker poori screen par ho
    if k == last:
        k = "fade" if last != "fade" else "zoom"
    joins.append([round(t, 3), k])
    last = k
music = []
for m in MUSIC:
    a = remap(m["at"])
    b = remap(m["at"] + m["dur"]) if m["at"] + m["dur"] < 10000 else DUR
    music.append({**m, "at": a, "dur": round(min(DUR, b) - a, 3)})

for e in evs:
    if e["kind"] in _BG:
        for q in (0.3, 0.5, 0.65):
            if e["dur"] > 1 or q == 0.5:
                b = [k for k in keys if k["at"] <= e["at"] + e["dur"] * q][-1]["box"]
                assert b != "FULL", ("speaker scene ke upar", e["kind"], e["at"], e.get("title") or e.get("label"))
plan = {
    "dur": DUR,
    "endAt": remap(END_AT),
    "chapters": [{"at": remap(c["at"]), "name": c["name"]} for c in CHAPTERS],
    "keys": keys,
    "events": evs,
    "punch": punch,
    "leaks": leaks,
    "flashes": flashes,
    "dips": dips,
    "sfx": sorted(sfx),
    "amber": AMBER,
    "red": RED,
    "music": music,
    "silenceHits": [remap(h) for h in SILENCE_HITS],
    "joins": joins,
}
Path("src/v1226Plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("dur", DUR, "events", len(evs), "words", len(caps), "punch", len(punch))
