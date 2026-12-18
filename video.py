"""Ek command = poora cloud kaam (upload -> workflow -> intezar -> check -> download). Chhota output, taake token bachein.
  python video.py new v1216 v1215 <clips folder>   pichli video ka code copy + Root.tsx
  python video.py prep v1216 <clips folder>        clips zip -> cloud concat + ASR -> workspace/v1216/
  python video.py tts v1216                        cloudprep/v1216_tts.json -> public/v1216vo/*.wav
  python video.py cut v1216                        plan + preflight -> cloud vcut
  python video.py stills v1216 30 900 4500         frames -> ek sheet: workspace/v1216/stills.jpg
  python video.py final v1216                      cut (zaroorat ho to) + render + check + download
  python video.py clips v1216 [2,5]                clips/v1216.json -> outputs/clips_v1216/
  python video.py horror teesri Teesri.mp4         horror/<vid>/ -> outputs/
  python video.py check v1216                      sirf cloud check dobara
Beech mein laptop/net band ho jaye to wahi command dobara: chalta hua ya poora cloud kaam dobara shuru nahi hota."""
import hashlib, json, re, shutil, subprocess, sys, time, zipfile
from pathlib import Path

import net

ROOT = Path(__file__).resolve().parent
PROJ = ROOT.parent
OUT = PROJ / "outputs"
GH, REPO = net.GH, net.REPO


def say(*a):
    print(*a, flush=True)


def sh(*a, check=True):
    r = subprocess.run([str(x) for x in a], cwd=ROOT, text=True, encoding="utf-8", errors="replace", capture_output=True)
    if check and r.returncode:
        sys.exit(f"FAIL: {' '.join(map(str, a))[:200]}\n" + (r.stdout + r.stderr)[-1500:])
    return r.stdout.strip()


def work(vid):
    p = PROJ / "workspace" / vid
    p.mkdir(parents=True, exist_ok=True)
    return p


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def digest(*parts):
    h = hashlib.sha256()
    for p in parts:
        h.update(p.read_bytes() if isinstance(p, Path) else str(p).encode())
    return h.hexdigest()[:16]


# ---------- cloud ----------
def release(tag):
    if not subprocess.run([GH, "release", "view", tag, "-R", REPO], capture_output=True).returncode == 0:
        if tag not in net.retry([GH, "release", "list", "-R", REPO, "--limit", "100", "--json", "tagName", "-q", ".[].tagName"]).split():
            sh(GH, "release", "create", tag, "-R", REPO, "--title", tag, "--notes", "video.py")


def runs(wf):
    return json.loads(net.retry([GH, "run", "list", "-R", REPO, "--workflow", wf, "--event", "workflow_dispatch",
                                 "--limit", "10", "--json", "databaseId"]))


def dispatch(wf, inputs):
    before = {r["databaseId"] for r in runs(wf)}
    cmd = [GH, "workflow", "run", wf, "-R", REPO, "--ref", "main"]
    for k, v in inputs.items():
        cmd += ["-f", f"{k}={v}"]
    for n in range(1, 6):
        r = subprocess.run(cmd, text=True, encoding="utf-8", errors="replace", capture_output=True)
        for _ in range(8):  # net toote tab bhi pehle dekho ke shuru to nahi ho gaya
            time.sleep(3)
            new = [x["databaseId"] for x in runs(wf) if x["databaseId"] not in before]
            if new:
                return new[0]
        if r.returncode == 0 or "HTTP 4" in r.stderr:
            sys.exit(f"{wf} shuru hone ka pata nahi chala: {r.stderr[-400:]}")
        time.sleep(10 * n)
    sys.exit(f"{wf} shuru nahi hua")


def job(vid, step, wf, inputs, key):
    """Same key wala kaam chal raha / ho chuka ho to dobara nahi chalta."""
    f = work(vid) / "runs.json"
    st = load(f) if f.exists() else {}
    old, rid = st.get(step), None
    if old and old["key"] == key:
        r = json.loads(net.retry([GH, "run", "view", old["id"], "-R", REPO, "--json", "status,conclusion"]))
        if r["conclusion"] == "success":
            say(f"{step}: pehle se ho chuka")
            return
        if r["status"] != "completed":
            rid = old["id"]
    if rid is None:
        rid = dispatch(wf, inputs)
        st = load(f) if f.exists() else {}  # beech mein doosra kaam bhi likh sakta hai
        st[step] = {"key": key, "id": rid}
        f.write_text(json.dumps(st))
    t = time.time()
    say(f"{step}: cloud par shuru (run {rid})")
    if not net.wait(rid, quiet=True):
        log = subprocess.run([GH, "run", "view", str(rid), "-R", REPO, "--log-failed"], text=True, encoding="utf-8", errors="replace", capture_output=True).stdout
        lines = [re.sub(r"^.*?\dZ ", "", x) for x in log.splitlines() if x.strip()]
        sys.exit(f"{step} FAIL (run {rid}):\n" + "\n".join(lines[-25:])[-2500:])
    say(f"{step}: OK, {round((time.time() - t) / 60, 1)} min")


def push(paths, msg):
    """Sirf diye hue raste commit; purani files ki deletion kabhi nahi jaati."""
    files = []
    for p in paths:
        hits = [ROOT / p] if (ROOT / p).exists() else ROOT.glob(p)
        for h in hits:
            for x in (h.rglob("*") if h.is_dir() else [h]):
                if x.is_file() and "__pycache__" not in x.parts and x.suffix not in (".part", ".aria2"):
                    files.append(x.relative_to(ROOT).as_posix())
    big = [f for f in files if (ROOT / f).stat().st_size > 60e6]
    if big:
        sys.exit(f"60 MB se bari files git mein nahi: {big}")
    lst = work("_git") / "paths.txt"
    lst.write_text("\n".join(sorted(set(files))), encoding="utf-8")
    sh("git", "add", f"--pathspec-from-file={lst}")
    if sh("git", "diff", "--cached", "--name-only"):
        sh("git", "commit", "-m", msg, f"--pathspec-from-file={lst}", check=False)
    net.retry(["git", "push", "origin", "HEAD:main"])


# ---------- kaam ----------
def new(vid, old, clips):
    n, o = vid[1:], old[1:]
    made = []
    for src in [*ROOT.glob(f"v{o}_*.py"), ROOT / f"src/V{o}.tsx"]:
        if src.stem.split("_")[-1] in ("lines", "events", "img", "chars"):
            continue  # yeh har video ka apna mawad hai
        dst = src.with_name(src.name.replace(o, n))
        if dst.exists():
            say("pehle se hai, chhora:", dst.name)
            continue
        t = src.read_text(encoding="utf-8").replace(f"v{o}", f"v{n}").replace(f"V{o}", f"V{n}")
        if src.name.endswith("_sil.py"):
            t = re.sub(r"^D = .*$", lambda m: f"D = {str(Path(clips).resolve()) + chr(92)!r}", t, flags=re.M)
        dst.write_text(t, encoding="utf-8")
        made.append(dst.name)
    root = ROOT / "src/Root.tsx"
    t = root.read_text(encoding="utf-8")
    if f'"./V{n}"' not in t:
        for pat in (rf'^import .*"\./V{o}";$', rf'^ *<Composition id="V{o}" .*$'):
            t = re.sub(pat, lambda m: m[0] + "\n" + m[0].replace(o, n), t, count=1, flags=re.M)
        root.write_text(t, encoding="utf-8")
    say("bana:", *made, "| Root.tsx OK | khud likho:", f"v{n}_lines.py v{n}_events.py v{n}_img.py v{n}_chars.py")


def prep(vid, folder):
    clips = sorted(p for p in Path(folder).iterdir() if p.suffix.lower() == ".mp4" and re.match(r"\d", p.name))
    if not clips:
        sys.exit("folder mein number wali .mp4 clips nahi milin")
    tag, W = f"render-{vid}", work(vid)
    key = digest(*[f"{p.name}:{p.stat().st_size}" for p in clips])
    order = ROOT / f"cloudprep/{vid}.order.json"
    z, stamp = W / "clips.zip", W / "clips.key"
    if not z.exists() or not stamp.exists() or stamp.read_text() != key:
        with zipfile.ZipFile(z, "w", zipfile.ZIP_STORED) as f:
            for p in clips:
                f.write(p, p.name)
        stamp.write_text(key)
    release(tag)
    net.upload(tag, z)
    push([f"cloudprep/{vid}.order.json", "cloudprep/prep.py"], f"{vid} prep")
    job(vid, "prep", "prep.yml", {"vid": vid}, digest(key, order if order.exists() else "-"))
    for n in ("joins", "sil"):
        net.download(tag, f"{vid}.{n}.json", W)
        shutil.copy(W / f"{vid}.{n}.json", ROOT / "analysis")
    net.download(tag, f"{vid}.segs.json", W)
    segs = load(W / f"{vid}.segs.json")
    txt = W / "asr.txt"
    by = {}
    for a, b, t, *c in segs:
        by.setdefault(c[0] if c else "?", []).append(t)
    txt.write_text("\n".join(f"{c.split('_')[0]}: {' | '.join(t)}" for c, t in by.items()), encoding="utf-8")
    say(f"PREP OK: {len(clips)} clips, {len(segs)} jumle. Sirf yeh parho: {txt}")


def tts(vid):
    tag, spec = f"render-{vid}", ROOT / f"cloudprep/{vid}_tts.json"
    ref = PROJ / "tools/voice_ref.wav"
    release(tag)
    net.upload(tag, ref)
    push([spec.relative_to(ROOT).as_posix()], f"{vid} tts")
    job(vid, "tts", "tts.yml", {"vid": vid}, digest(spec, ref))
    net.download(tag, f"{vid}vo.zip", work(vid))
    vo = ROOT / f"public/{vid}vo"
    vo.mkdir(exist_ok=True)
    with zipfile.ZipFile(work(vid) / f"{vid}vo.zip") as z:
        z.extractall(vo)
    lack = [x["key"] for x in load(spec) if not (vo / f"{x['key']}.wav").exists()]
    say("TTS OK", len(load(spec)), "lines", f"| GHAYAB: {lack}" if lack else "")


def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "img" and isinstance(v, str):
                yield v
            elif k == "imgs" and isinstance(v, list):
                yield from (x for x in v if isinstance(x, str))
            else:
                yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


def preflight(vid):
    """Woh ghaltiyan jo cloud par 20 min baad fail hoti hain, yahan seconds mein."""
    plan, caps, bad = load(ROOT / f"src/{vid}Plan.json"), load(ROOT / f"src/{vid}Caps.json"), []
    imgs = {i for i in walk(plan["events"]) if i}
    bad += [f"image nahi: {i}.jpg" for i in sorted(imgs) if not (ROOT / f"public/{vid}img/{i}.jpg").exists()]
    assets = [f"public/music/mixkit/{m['file']}" for m in plan.get("music", [])] + [f"public/sfx-library/{s[1]}" for s in plan.get("sfx", [])]
    bad += [f"aawaz file nahi: {a}" for a in sorted(set(assets)) if not (ROOT / a).exists()]
    if caps and caps[-1]["e"] > plan["dur"] + 0.3:
        bad.append("captions video se lambi")
    bad += [f"caption gap {a['e']:.1f}-{b['s']:.1f}s" for a, b in zip(caps, caps[1:]) if b["s"] - a["e"] > 3]
    bad += [f"event video ke baad: {e['kind']} {e['at']}" for e in plan["events"] if e["at"] > plan["dur"]]
    r = subprocess.run("npx tsc --noEmit -p .", cwd=ROOT, shell=True, text=True, encoding="utf-8", errors="replace", capture_output=True)
    bad += [x for x in r.stdout.splitlines() if f"V{vid[1:]}" in x or "Root.tsx" in x][:10]
    if bad:
        sys.exit("PREFLIGHT, pehle yeh theek karo:\n" + "\n".join(bad[:25]))
    say(f"preflight OK: {plan['dur']:.0f}s, {len(plan['events'])} events, {len(imgs)} images")
    return sorted(set(assets))


def cut(vid):
    sh(sys.executable, f"{vid}_plan.py")
    for n in ("keep", "inserts"):
        shutil.copy(ROOT / f"analysis/{vid}.{n}.json", ROOT / "cloudprep")
    assets = preflight(vid)
    push([f"{vid}_*.py", f"src/V{vid[1:]}*.tsx", f"src/{vid}*.json", "src/Root.tsx", f"cloudprep/{vid}*",
          f"public/{vid}img", *assets], f"{vid} edit")
    ins = load(ROOT / f"cloudprep/{vid}.inserts.json")
    wavs = [ROOT / f"public/{vid}vo/{Path(i['wav']).name}" for i in ins]
    key = digest(ROOT / f"cloudprep/{vid}.keep.json", ROOT / f"cloudprep/{vid}.inserts.json", *wavs)
    job(vid, "vcut", "vcut.yml", {"vid": vid}, key)
    return key


def tree(vid):
    """Render par asar dalne wali committed files ka nishan (git blob hash)."""
    plan = load(ROOT / f"src/{vid}Plan.json")
    used = [f"public/music/mixkit/{m['file']}" for m in plan.get("music", [])] + [f"public/sfx-library/{s[1]}" for s in plan.get("sfx", [])]
    return sh("git", "ls-tree", "-r", "HEAD", "--", "src/Root.tsx", f"src/V{vid[1:]}.tsx", f"src/{vid}Plan.json",
              f"src/{vid}Caps.json", f"public/{vid}img", *sorted(set(used)))


def frames(vid):
    return round(load(ROOT / f"src/{vid}Plan.json")["dur"] * 30)


def stills(vid, fr):
    from PIL import Image, ImageDraw
    key = digest(cut(vid), tree(vid), fr)
    job(vid, "stills", "stills.yml", {"comp": vid.upper(), "tag": f"render-{vid}", "aroll": f"{vid}.mp4", "frames": " ".join(fr)}, key)
    rid, d = load(work(vid) / "runs.json")["stills"]["id"], work(vid) / f"stills_{key}"
    if not d.exists():
        net.retry([GH, "run", "download", rid, "-R", REPO, "-n", "stills", "-D", d])
    pics = sorted(d.glob("*.jpg"), key=lambda p: int(p.stem[1:]))
    cols = 3 if len(pics) > 4 else 2
    W, H = 512, 288
    sheet = Image.new("RGB", (cols * W, -(-len(pics) // cols) * H))
    for i, p in enumerate(pics):
        im = Image.open(p).resize((W, H))
        ImageDraw.Draw(im).text((6, 4), f"{int(p.stem[1:]) / 30:.1f}s", fill="yellow", stroke_width=2, stroke_fill="black")
        sheet.paste(im, (i % cols * W, i // cols * H))
    sheet.save(work(vid) / "stills.jpg", quality=80)
    say(f"STILLS {len(pics)}/{len(fr)}: {work(vid) / 'stills.jpg'}")


def check(vid, key=None):
    out = f"FINAL_EDIT_{vid}.mp4"
    push(["cloudprep/check.py", ".github/workflows/check.yml"], "cloud check")
    job(vid, "check", "check.yml", {"vid": vid, "frames": frames(vid), "out": out}, key or str(time.time()))
    net.download(f"render-{vid}", f"check_{vid}.*", work(vid))
    r = load(work(vid) / f"check_{vid}.json")
    say("CHECK", "PASS" if r["ok"] else "MASLA", "|", r["summary"])
    for p in r["problems"][:12]:
        say(" -", p)
    say("sheet:", work(vid) / f"check_{vid}.jpg")
    return r["ok"]


def final(vid):
    ck = cut(vid)
    out = f"FINAL_EDIT_{vid}.mp4"
    key = digest(ck, tree(vid))
    job(vid, "render", "render.yml", {"comp": vid.upper(), "tag": f"render-{vid}", "aroll": f"{vid}.mp4",
                                      "frames": frames(vid), "out": out}, key)
    ok = check(vid, key)
    net.download(f"render-{vid}", out, OUT)
    say("FINAL:", OUT / out, "" if ok else "(check ke masle upar dekho)")


def clips(vid, only=""):
    spec = ROOT / f"clips/{vid}.json"
    push([f"clips/{vid}.json", "clips/render_clip.py"], f"{vid} clips")
    job(vid, "clips" + only, "clips.yml", {"vid": vid, **({"only": f"[{only}]"} if only else {})},
        digest(spec, ROOT / "clips/render_clip.py", only))
    d = OUT / f"clips_{vid}"
    for n in (only.split(",") if only else ["*"]):
        net.download(f"clips-{vid}", f"{vid}_{int(n):02d}_*.mp4" if only else "*.mp4", d)
    say(f"CLIPS OK: {len(list(d.glob('*.mp4')))} files, {d}")


def horror(vid, out):
    d = ROOT / "horror" / vid
    lack = [n for n in ("cut.py", "anim.py", "data.json", "fog.png", "mix.flac", "src9") if not (d / n).exists()]
    if lack:
        sys.exit(f"horror/{vid} mein nahi: {lack}")
    push([f"horror/{vid}", ".github/workflows/horror.yml"], f"horror {vid}")
    job("horror_" + vid, "horror", "horror.yml", {"vid": vid, "out": out}, digest(sh("git", "rev-parse", f"HEAD:horror/{vid}"), out))
    net.download(f"horror-{vid}", out, OUT)
    net.download(f"horror-{vid}", f"check_{vid}.jpg", work("horror_" + vid))
    dur = sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT / out)
    say(f"HORROR OK: {OUT / out}, {float(dur):.1f}s | sheet: {work('horror_' + vid) / f'check_{vid}.jpg'}")


if __name__ == "__main__":
    a = sys.argv[1:]
    need = {"new": 4, "prep": 3, "tts": 2, "cut": 2, "stills": 3, "final": 2, "clips": 2, "horror": 3, "check": 2}
    if not a or a[0] not in need or len(a) < need[a[0]]:
        sys.exit(__doc__)
    if a[0] != "horror" and not all(re.fullmatch(r"v\d+\w*", x) for x in a[1:3 if a[0] == "new" else 2]):
        sys.exit("video ka naam v1216 jaisa do")
    if a[0] == "stills":
        stills(a[1], a[2:])
    else:
        globals()[a[0]](*a[1:])
