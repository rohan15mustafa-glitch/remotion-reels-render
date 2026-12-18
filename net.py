"""Slow / tootne wale net ke liye GitHub release download, upload aur run ka intezar.
python net.py down <tag> <file ya pattern> [folder]   net toote to wahin se dobara (aria2)
python net.py up   <tag> <file>                       retry; same file pehle se ho to skip
python net.py wait <run_id>                           net tootne ko render fail nahi samajhta
"""
import fnmatch, glob, hashlib, json, os, shutil, subprocess, sys, time
import urllib.error, urllib.request
from pathlib import Path

GH = r"C:\Program Files\GitHub CLI\gh.exe"
REPO = "rohan15mustafa-glitch/remotion-reels-render"
TRIES = 40


def _pause(n, why):
    s = min(60, 5 * n)
    print(f"net masla ({str(why).strip()[:160]}) - {s}s baad dobara, koshish {n}/{TRIES}", flush=True)
    time.sleep(s)


def retry(cmd):
    """Command chalao; fail ho to ruk kar dobara. Sirf un commands ke liye jo dobara chalana safe ho."""
    for n in range(1, TRIES + 1):
        r = subprocess.run([str(c) for c in cmd], text=True, encoding="utf-8", errors="replace", capture_output=True)
        if r.returncode == 0:
            return r.stdout.strip()
        err = r.stderr or r.stdout
        low = err.lower()
        if any(k in low for k in ("http 401", "http 403", "http 404", "http 422", "not found", "rejected", "auth login")):
            sys.exit(f"Ye net ka masla nahi: {err.strip()}")
        if n < TRIES:
            _pause(n, err)
    sys.exit(f"{TRIES} koshish ke baad bhi nahi hua: {' '.join(map(str, cmd))}")


def assets(tag):
    return json.loads(retry([GH, "api", f"repos/{REPO}/releases/tags/{tag}"]))["assets"]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while b := f.read(1 << 20):
            h.update(b)
    return "sha256:" + h.hexdigest()


def same(path, a):
    p = Path(path)
    if not p.exists() or p.stat().st_size != a["size"]:
        return False
    return not a.get("digest") or sha(p) == a["digest"]


def _aria2():
    hit = shutil.which("aria2c") or next(iter(glob.glob(
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\aria2.aria2*\*\aria2c.exe"))), None)
    return hit or sys.exit("aria2 nahi mila: winget install aria2.aria2")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


def _signed_url(asset_id):
    """Private file ka waqti link. Token sirf api.github.com ko jata hai."""
    token = retry([GH, "auth", "token"])
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/releases/assets/{asset_id}",
                                 headers={"Authorization": f"Bearer {token}", "Accept": "application/octet-stream"})
    try:
        urllib.request.build_opener(_NoRedirect).open(req, timeout=30)
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 307) and e.headers.get("Location"):
            return e.headers["Location"]
        raise
    raise OSError("download link nahi mila")


def download(tag, pattern, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    todo = [a for a in assets(tag) if fnmatch.fnmatch(a["name"], pattern)]
    if not todo:
        sys.exit(f"{tag} par '{pattern}' nahi mila")
    for a in todo:
        dest = folder / a["name"]
        if same(dest, a):
            print("pehle se hai:", dest, flush=True)
            continue
        part = folder / f".{a['id']}.part"   # id alag = purane version ka adhoora hissa mix nahi hota
        ctrl = Path(str(part) + ".aria2")
        for n in range(1, TRIES + 1):
            try:
                url = _signed_url(a["id"])   # link thori der mein expire hota hai, har koshish par naya
                # URL stdin se, taake process list mein na dikhe (-i ke saath naam bhi yahin dena parta hai)
                r = subprocess.run([_aria2(), "-i", "-", "-c", "-x8", "-s8", "-k1M", "--max-tries=5", "--retry-wait=5",
                                    "--timeout=30", "--connect-timeout=20", "--file-allocation=none",
                                    "--auto-file-renaming=false", "--console-log-level=error", "--summary-interval=30",
                                    "--download-result=hide", "-d", str(folder)],
                                   input=f"{url}\n  out={part.name}\n", text=True, capture_output=True)
                if r.returncode == 0 and not ctrl.exists():
                    if same(part, a):
                        os.replace(part, dest)
                        print("OK", dest, flush=True)
                        break
                    part.unlink(missing_ok=True)
                why = f"aria2 code {r.returncode} {(r.stdout + r.stderr)[-120:]}".replace(url, "")
            except OSError as e:
                why = e
            if n == TRIES:
                sys.exit(f"download nahi hua: {a['name']} (dobara chalao, wahin se shuru hoga)")
            _pause(n, why)


def upload(tag, path):
    path = Path(path)
    if any(a["name"] == path.name and a["state"] == "uploaded" and same(path, a) for a in assets(tag)):
        print("cloud par pehle se hai, upload skip:", path.name, flush=True)
        return
    retry([GH, "release", "upload", tag, path, "--clobber", "-R", REPO])
    print("OK upload", path.name, flush=True)


def wait(run_id, every=30, quiet=False):
    """True = cloud kaam kamyab. Net toote to sirf intezar lamba hota hai."""
    last = None
    while True:
        s = json.loads(retry([GH, "run", "view", run_id, "-R", REPO, "--json", "status,conclusion"]))
        if s["status"] != last and not quiet:  # sirf haal badalne par likho
            print(time.strftime("%H:%M:%S"), s["status"], s["conclusion"] or "", flush=True)
        last = s["status"]
        if s["status"] == "completed":
            return s["conclusion"] == "success"
        time.sleep(every)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) in (3, 4) and a[0] == "down":
        download(a[1], a[2], a[3] if len(a) == 4 else ".")
    elif len(a) == 3 and a[0] == "up":
        upload(a[1], a[2])
    elif len(a) == 2 and a[0] == "wait":
        sys.exit(0 if wait(a[1]) else "CLOUD KAAM FAIL")
    else:
        sys.exit(__doc__)
