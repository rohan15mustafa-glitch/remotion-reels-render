"""Kahani ka character (AI, asli insaan nahi): 87 saal ke buzurg (EEG wala mareez). Pollinations free, same look + seed."""
import urllib.parse, subprocess, sys, time
BZ = "an 87 year old frail elderly man, thin white hair, white stubble, deep wrinkles, pale skin, closed tired eyes, light blue hospital gown"
ST = "photorealistic cinematic documentary photo, 35mm, soft cold hospital light, high detail, no text, no watermark"
P = {
 "bz_face": (f"close portrait of {BZ}, lying on hospital pillow, many thin EEG electrode wires on his head, {ST}", 768, 768),
 "ch_room": (f"wide shot of a quiet dim hospital room at night, {BZ} lying in bed with a cap of EEG electrode wires on head, EEG machine screen with brain waves beside the bed, {ST}", 1280, 720),
 "ch_beep": (f"hospital bedside heart monitor screen with red alarm and erratic ECG line, blurred elderly patient in bed behind it, tense red light, {ST}", 1280, 720),
 "ch_flat": (f"close-up of a medical monitor showing a flat green line, dark hospital room, elderly patient silhouette, {ST}", 1280, 720),
 "ch_doctors": (f"two doctors in a hospital room looking intently at an EEG brain wave recording screen, {BZ} in bed in background, {ST}", 1280, 720),
 "ch_hand": (f"close-up of a younger hand gently holding the wrinkled hand of {BZ} on a hospital bed sheet, warm soft light, {ST}", 1280, 720),
 "ch_memories": (f"dreamlike double exposure: {BZ} in hospital bed, faded warm memories of his youth, wedding, children playing, floating above him like light, {ST}", 1280, 720),
}
def get(k, p, w, h):
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(p) + f"?width={w}&height={h}&seed=8787&nologo=true&model=flux"
    r = None
    for _ in range(4):
        time.sleep(48)
        r = subprocess.run(["curl", "-s", "--max-time", "240", "-o", f"public/v1214img/{k}.jpg", "-w", "%{http_code} %{size_download}", url], capture_output=True, text=True)
        if r.stdout.startswith("200") and int(r.stdout.split()[1]) > 20000:
            return r.stdout
    return "FAIL " + (r.stdout if r else "")
only = sys.argv[1:]
for k, (p, w, h) in P.items():
    if only and k not in only: continue
    print(k, get(k, p, w, h), flush=True)
print("CHARSDONE")
