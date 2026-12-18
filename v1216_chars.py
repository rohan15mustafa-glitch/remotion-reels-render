"""Kirdar (AI, asli insaan nahi): be-naam guard + ameer aadmi. Pollinations, same look + seed."""
import urllib.parse, subprocess, sys, time
GU = "a muscular private security guard, about 40, shaved head, short black beard, black tactical jacket, earpiece"
BO = "a fictional wealthy businessman, about 60, silver swept back hair, navy blazer, open white collar"
ST = "photorealistic cinematic documentary photo, 35mm, moody teal and amber light, high detail, no text, no watermark"
P = {
 "five": (f"five wealthy old men in suits seated side by side at one long table, all five seen from behind as dark silhouettes, large window with desert dunes at sunset, {ST}", 1280, 720),
 "resort_ai": (f"a modern luxury desert resort villa with a glowing turquoise swimming pool among sand dunes at dusk, {ST}", 1280, 720),
 "gu_face": (f"close portrait of {GU}, intense stare, {ST}", 768, 768),
 "bo_face": (f"close portrait of {BO}, worried look, {ST}", 768, 768),
 "gu_door": (f"{GU} standing guard in front of a massive steel vault door inside a concrete bunker, {ST}", 1280, 720),
 "gu_turn": (f"{GU}, completely bald, arms crossed, standing over a seated older silver haired businessman in a navy blazer, concrete bunker room, two people, {ST}", 1280, 720),
 "bo_bunker": (f"{BO} sitting alone in a luxurious underground bunker living room, {ST}", 1280, 720),
 "bo_guard_ok": (f"two friends laughing and eating dinner together at a wooden table in a warm cozy home, one is {BO}, the other is {GU}, golden light, {ST}", 1280, 720),
 "gu_interview": (f"{GU} sitting in an interview chair facing a woman reporter seen from behind, {ST}", 1280, 720),
 "tunnel_ai": (f"a long concrete underground tunnel leading to a thick round steel blast door, {ST}", 1280, 720),
 "pantry": (f"underground storage room with long shelves full of canned food and water barrels, {ST}", 1280, 720),
 "collar": (f"a black electronic shock collar with a red led light on a steel table, close up, {ST}", 1280, 720),
 "robots": (f"a row of white and black humanoid robots standing guard in a concrete corridor, {ST}", 1280, 720),
 "crowd": (f"a hungry desperate crowd seen from far at night outside a huge concrete wall, {ST}", 1280, 720),
 "masks": (f"three people in dark hoodies whose whole faces are covered by smooth blank white porcelain theatre masks with eye holes, night street, {ST}", 1280, 720),
 "agi": (f"a glowing artificial mind made of light inside a dark server hall, {ST}", 1280, 720),
 "condo": (f"luxury apartment living room inside a round underground concrete silo, curved concrete walls, modern sofa, {ST}", 1280, 720),
 "shelter_all": (f"many families, adults, elderly and children, sitting on bunk beds in a bright clean public underground shelter, {ST}", 1280, 720),
 "hands_ai": (f"close up of diverse people holding hands together in a circle, warm sunrise light, {ST}", 1280, 720),
 "cashfloor": (f"useless scattered banknotes on the dusty floor of an abandoned bunker, {ST}", 1280, 720),
}
LAST = 0.0
def get(k, p, w, h):
    global LAST
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(p) + f"?width={w}&height={h}&seed=8217&nologo=true&model=flux"
    r = None
    for _ in range(4):
        time.sleep(max(0, LAST + 46 - time.time())); LAST = time.time()  # limit: 45s mein 1 request
        r = subprocess.run(["curl", "-s", "--max-time", "240", "-o", f"public/v1216img/{k}.jpg", "-w", "%{http_code} %{size_download}", url], capture_output=True, text=True)
        if r.stdout.startswith("200") and int(r.stdout.split()[1]) > 20000:
            from PIL import Image
            f = f"public/v1216img/{k}.jpg"; im = Image.open(f).convert("RGB"); W, H = im.size
            im.crop((int(W * .04), 0, int(W * .96), int(H * .92))).save(f, quality=93)  # watermark neeche daayen
            return r.stdout
    return "FAIL " + (r.stdout if r else "")
only = sys.argv[1:]
for k, (p, w, h) in P.items():
    if only and k not in only: continue
    print(k, get(k, p, w, h), flush=True)
print("CHARSDONE")
