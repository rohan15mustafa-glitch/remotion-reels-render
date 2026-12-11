"""Cloud render (free GitHub Actions) — laptop par render ka load nahi.
Use:  python cloud_render.py V1213 a-roll/v1213.mp4 FINAL_EDIT_v1213.mp4
1) code + assets push  2) a-roll release par upload  3) workflow chalao  4) final download -> ../outputs/
"""
import json, subprocess, sys, time
from pathlib import Path

GH = r"C:\Program Files\GitHub CLI\gh.exe"
comp, aroll, out = sys.argv[1], sys.argv[2], sys.argv[3]
num = comp.lower().lstrip("v")
tag = f"render-{comp.lower()}"
aroll_path = Path("public") / aroll
plan = json.loads(Path(f"src/v{num}Plan.json").read_text(encoding="utf-8"))
frames = round(plan["dur"] * 30)


def run(*a, check=True, capture=False):
    print(">", " ".join(map(str, a)), flush=True)
    r = subprocess.run(list(a), check=check, text=True, capture_output=capture)
    return r.stdout.strip() if capture else r


# 1) code push (a-roll / reference gitignore mein hain)
run("git", "add", "-A")
run("git", "commit", "-m", f"cloud render {comp}", check=False)
run("git", "push", "-u", "origin", "HEAD")

# 2) a-roll release asset
if subprocess.run([GH, "release", "view", tag], capture_output=True).returncode != 0:
    run(GH, "release", "create", tag, "--title", tag, "--notes", f"{comp} render assets")
run(GH, "release", "upload", tag, str(aroll_path), "--clobber")

# 3) workflow
run(GH, "workflow", "run", "render.yml", "-f", f"comp={comp}", "-f", f"tag={tag}",
    "-f", f"aroll={aroll_path.name}", "-f", f"frames={frames}", "-f", f"out={out}")
time.sleep(8)
rid = run(GH, "run", "list", "--workflow", "render.yml", "--limit", "1", "--json", "databaseId", "-q", ".[0].databaseId", capture=True)
print("run id", rid, flush=True)
r = run(GH, "run", "watch", rid, "--exit-status", "--interval", "30", check=False)
if r.returncode != 0:
    run(GH, "run", "view", rid, "--log-failed", check=False)
    sys.exit("CLOUD RENDER FAIL")

# 4) download
Path("../outputs").mkdir(exist_ok=True)
run(GH, "release", "download", tag, "-p", out, "-D", "../outputs", "--clobber")
print("DONE ../outputs/" + out)
