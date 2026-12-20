"""v1217 AI images (koi asli insaan nahi): mahol, misaalein, be-naam log. Pollinations, same seed."""
import urllib.parse, subprocess, sys, time
ST = "photorealistic cinematic documentary photo, 35mm, moody teal and amber light, high detail, no text, no watermark"
P = {
 "desk_scans": (f"a neuroscientist seen from behind as a dark silhouette at a cluttered wooden desk covered with stacks of colorful brain scan printouts, university office at night, desk lamp, {ST}", 1280, 720),
 "scan_dark": (f"a medical PET brain scan image on a lightbox, most of the brain glowing orange and yellow but the front part completely dark blue and black, {ST}", 1280, 720),
 "scan_normal": (f"a row of normal colorful medical PET brain scan images clipped on a glowing lightbox, {ST}", 1280, 720),
 "wedding_crowd": (f"a huge crowded south asian wedding hall with hundreds of guests seated at round tables, fairy lights, seen from high above, {ST}", 1280, 720),
 "prison_yard": (f"inmates in a high security prison yard seen from far above behind razor wire, overcast, {ST}", 1280, 720),
 "amyg_glow": (f"a translucent human brain in side view with one small almond shaped glowing red spot deep inside near the ear, dark background, scientific 3d render, {ST}", 1280, 720),
 "dark_street": (f"a lonely narrow street at night with one person walking and a long shadow of someone following behind, single street light, {ST}", 1280, 720),
 "scared_eyes": (f"extreme close up of frightened wide open eyes, tear, dark, {ST}", 1280, 720),
 "boys_70s": (f"vintage 1970s faded color group photo of a school class of young children in a small town, {ST}", 1280, 720),
 "garbage_lane": (f"overflowing garbage bags piled up in a narrow residential street, {ST}", 1280, 720),
 "powder_spark": (f"a small pile of black gunpowder on a wooden table with a single burning match approaching it, close up, {ST}", 1280, 720),
 "shadow_hand": (f"on a bare wall the shadow of a big adult raising a hand above the shadow of a small child, dim room, no people visible, only shadows, {ST}", 1280, 720),
 "child_alone": (f"a small boy sitting alone on the floor of a dark empty room hugging his knees, seen from behind, window light, {ST}", 1280, 720),
 "comfort": (f"an adult gently comforting a sad teenager on a park bench, seen from behind, warm light, {ST}", 1280, 720),
 "letter_desk": (f"a handwritten letter in urdu script lying on a newspaper office desk with old 1990s typewriter and urdu newspapers, {ST}", 1280, 720),
 "evidence": (f"a police evidence table with piles of small childrens shoes and old photographs in plastic bags, dim light, no people, {ST}", 1280, 720),
 "mothers": (f"silhouettes of grieving south asian mothers in dupattas holding small framed photos, candle light vigil, faces not visible, {ST}", 1280, 720),
 "jail_cell": (f"an empty dark old prison cell with iron bars and a single small high window, {ST}", 1280, 720),
 "mri_man": (f"a person lying inside a large white MRI brain scanner machine, hospital room, seen from feet side, {ST}", 1280, 720),
 "hands_soft": (f"close up of two hands gently touching each other, soft warm light, black background, {ST}", 1280, 720),
 "hands_pain": (f"close up of one hand painfully pinching and twisting another hand, black background, {ST}", 1280, 720),
 "bulb_off": (f"a single unlit light bulb hanging in a dark room next to a wall light switch in off position, {ST}", 1280, 720),
 "bulb_on": (f"a single brightly glowing warm light bulb hanging in a dark room, a hand pressing a wall switch on, {ST}", 1280, 720),
 "treatment": (f"a counselor and a teenage boy in grey uniform talking at a table inside a juvenile treatment center, seen from the side, faces soft, {ST}", 1280, 720),
 "reward": (f"close up of a hand placing a small gold star sticker on a progress chart on a wall, {ST}", 1280, 720),
 "old_tree": (f"an antique family tree drawn on aged parchment with many small oval portrait frames, some darkened, candle light, {ST}", 1280, 720),
 "dad_kid": (f"a father lifting his laughing little child in the air in a sunny backyard, seen from behind, golden hour, {ST}", 1280, 720),
 "gun_load": (f"close up of hands loading bullets into a revolver cylinder on a dark table, no faces, {ST}", 1280, 720),
 "hug_home": (f"a parent tightly hugging a small child in a warm cozy home living room, faces hidden, golden light, {ST}", 1280, 720),
 "cases_drop": (f"an old police corkboard with many case files and photos, half of the papers faded, dark office, {ST}", 1280, 720),
}
LAST = 0.0
def get(k, p, w, h):
    global LAST
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(p) + f"?width={w}&height={h}&seed=1217&nologo=true&model=flux"
    r = None
    for _ in range(4):
        time.sleep(max(0, LAST + 46 - time.time())); LAST = time.time()  # limit: 45s mein 1 request
        r = subprocess.run(["curl", "-s", "--max-time", "240", "-o", f"public/v1217img/{k}.jpg", "-w", "%{http_code} %{size_download}", url], capture_output=True, text=True)
        if r.stdout.startswith("200") and int(r.stdout.split()[1]) > 20000:
            from PIL import Image
            f = f"public/v1217img/{k}.jpg"; im = Image.open(f).convert("RGB"); W, H = im.size
            im.crop((int(W * .04), 0, int(W * .96), int(H * .92))).save(f, quality=93)  # watermark neeche daayen
            return r.stdout
    return "FAIL " + (r.stdout if r else "")
only = sys.argv[1:]
for k, (p, w, h) in P.items():
    if only and k not in only: continue
    print(k, get(k, p, w, h), flush=True)
print("CHARSDONE")
