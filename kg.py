"""Kaggle runner (GitHub Actions ruk jaye to): bash script ko Kaggle kernel mein chalao, intezar, output lao.
Use: py -3.12 kg.py <naam> <script.sh> [--src owner/kernel ...] [--get REGEX] [--out DIR] [--gpu]
Script mein: /kaggle/working = output (agle kernel mein --src se /kaggle/input/<naam>/ par milta hai).
REPO = public GitHub repo (git clone / release download bina token)."""
import json, subprocess, sys, time, re, shutil, argparse
from pathlib import Path
ROOT = Path(__file__).parent
USER = "rohanmustafa2026"
KG = [sys.executable, "-m", "kaggle"]
ap = argparse.ArgumentParser()
ap.add_argument("name"); ap.add_argument("script")
ap.add_argument("--src", nargs="*", default=[]); ap.add_argument("--get", default=None)
ap.add_argument("--out", default="."); ap.add_argument("--gpu", action="store_true")
ap.add_argument("--nowait", action="store_true")
a = ap.parse_args()
d = ROOT.parent / "workspace" / "_kg" / a.name
shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
sh = Path(a.script).read_text(encoding="utf-8")
(d / "run.py").write_text(
    "import subprocess, sys\n"
    f"S = {sh!r}\n"
    "open('/tmp/run.sh','w').write(S)\n"
    "r = subprocess.run(['bash','-eo','pipefail','/tmp/run.sh'])\n"
    "sys.exit(r.returncode)\n", encoding="utf-8")
meta = {"id": f"{USER}/{a.name}", "title": a.name, "code_file": "run.py", "language": "python", "kernel_type": "script",
        "is_private": True, "enable_gpu": a.gpu, "enable_internet": True, "dataset_sources": [], "competition_sources": [],
        "kernel_sources": [s if "/" in s else f"{USER}/{s}" for s in a.src]}
(d / "kernel-metadata.json").write_text(json.dumps(meta, indent=1))
def run(*c):
    for i in range(6):
        r = subprocess.run([*KG, *c], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode == 0: return r.stdout
        if not re.search(r"timed out|Connection|429|503|502", r.stdout + r.stderr): break
        time.sleep(15 * (i + 1))
    sys.exit(f"kaggle {' '.join(c)} FAIL: {(r.stdout + r.stderr)[-800:]}")
print(run("kernels", "push", "-p", str(d)).strip().splitlines()[-1], flush=True)
if a.nowait: sys.exit()
t0 = time.time(); time.sleep(30)
while True:
    s = run("kernels", "status", f"{USER}/{a.name}")
    m = re.search(r'status "?(\w+)', s, re.I) or re.search(r"(complete|error|running|queued|cancel\w*)", s, re.I)
    st = (m.group(1) if m else s).lower()
    if "complete" in st: break
    if "error" in st or "cancel" in st:
        lg = d / "log"; lg.mkdir(exist_ok=True)
        run("kernels", "output", f"{USER}/{a.name}", "-p", str(lg), "--file-pattern", r".*\.log$")
        txt = "".join(p.read_text(encoding="utf-8", errors="replace") for p in lg.glob("*.log"))
        try: txt = "\n".join(x.get("data", "") for x in json.loads(txt))
        except Exception: pass
        sys.exit(f"{a.name} FAIL ({st}):\n{txt[-2500:]}")
    time.sleep(60)
print(f"{a.name}: OK, {round((time.time() - t0) / 60, 1)} min", flush=True)
if a.get:
    Path(a.out).mkdir(parents=True, exist_ok=True)
    run("kernels", "output", f"{USER}/{a.name}", "-p", a.out, "--file-pattern", a.get, "-o", "-q")
    print("mila:", [p.name for p in Path(a.out).iterdir() if re.search(a.get, p.name)])
