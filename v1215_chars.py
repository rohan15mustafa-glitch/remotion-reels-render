"""Kahani ka character (AI, asli insaan nahi): 87 saal ke buzurg (EEG wala mareez). Pollinations free, same look + seed."""
import urllib.parse, subprocess, sys, time
EN = "an 80 year old English retired engineer man, neat white hair, grey moustache, brown tweed jacket, kind wrinkled face"
DZ = "a Victorian era doctor in his thirties, dark beard, black frock coat, 1870s London"
YM = "a 23 year old British young man, short brown hair, light stubble, grey hoodie, tired anxious face"
GD = "a South Asian night watchman guard, about 50, thick moustache, khaki uniform and cap"
OF = "a stern South Asian senior officer, about 45, clean shaven, dark navy uniform"
ST = "photorealistic cinematic documentary photo, 35mm, moody light, high detail, no text, no watermark"
P = {
 "en_face": (f"close portrait of {EN}, looking confidently at camera, {ST}", 768, 768),
 "en_clinic": (f"{EN} sitting across a desk from a female doctor in a bright clinic, he gestures with certainty, {ST}", 1280, 720),
 "dz_face": (f"close portrait of {DZ}, gas lamp light, distant puzzled look, {ST}", 768, 768),
 "dz_exam": (f"{DZ} examining a patient's chest with a wooden stethoscope in a dim Victorian room, dreamlike blur at edges, {ST}", 1280, 720),
 "dz_notes": (f"old handwritten medical notes and a fountain pen on a Victorian desk, gas lamp, {ST}", 1280, 720),
 "ym_face": (f"close portrait of {YM}, {ST}", 768, 768),
 "ym_loop": (f"{YM} standing in an endless corridor of mirrors repeating his reflection, {ST}", 1280, 720),
 "ym_tv": (f"{YM} sitting on a sofa in a dark room staring at a glowing television, {ST}", 1280, 720),
 "gd_gate": (f"{GD} saluting warmly at an old house gate in a narrow street at night, lantern light, {ST}", 1280, 720),
 "gd_stranger": (f"{GD} at a gate greeting a shadowy stranger whose face is hidden, foggy night street, {ST}", 1280, 720),
 "of_stop": (f"{OF} raising his palm in a firm stop gesture inside a dim control room, {ST}", 1280, 720),
 "gd_alone": (f"{GD} alone saluting at a gate, behind him an empty dark office chair, foggy night, {ST}", 1280, 720),
 "deja": (f"a person seen from behind standing in an unfamiliar old street, a faint ghostly double exposure of the same person in the same place, {ST}", 1280, 720),
 "vrtown": ("a simple 3D rendered virtual village with houses and a garden, 2000s life simulation video game look, isometric view, no text", 1280, 720),
 "vaultmem": (f"a vast dark warehouse archive with endless shelves of glowing memory boxes, {ST}", 1280, 720),
 "roomA": (f"a South Asian living room seen from the doorway, sofa on the left, window straight ahead, floor lamp in the corner, warm modern style, {ST}", 1280, 720),
 "roomB": (f"an old South Asian living room seen from the doorway, sofa on the left, window straight ahead, floor lamp in the corner, faded 1990s style, {ST}", 1280, 720),
}
def get(k, p, w, h):
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(p) + f"?width={w}&height={h}&seed=8015&nologo=true&model=flux"
    r = None
    for _ in range(4):
        time.sleep(48)
        r = subprocess.run(["curl", "-s", "--max-time", "240", "-o", f"public/v1215img/{k}.jpg", "-w", "%{http_code} %{size_download}", url], capture_output=True, text=True)
        if r.stdout.startswith("200") and int(r.stdout.split()[1]) > 20000:
            return r.stdout
    return "FAIL " + (r.stdout if r else "")
only = sys.argv[1:]
for k, (p, w, h) in P.items():
    if only and k not in only: continue
    print(k, get(k, p, w, h), flush=True)
print("CHARSDONE")
