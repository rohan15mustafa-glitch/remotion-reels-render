"""Kahani ke characters (AI, asli insaan nahi): Akram bhai + Bilal. Pollinations (free) - same look + seed."""
import urllib.parse, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
AK = "a 42 year old Pakistani man, Karachi street vegetable vendor, short black beard with grey strands, tanned skin, kind tired eyes, faded light blue shalwar kameez, white scarf around neck, bare head no turban, black hair"
BI = "his 8 year old Pakistani son, short black hair, big brown eyes, small cream shalwar kameez"
ST = "photorealistic cinematic documentary photo, 35mm, natural light, high detail, no text"
P = {
 "akram_face": (f"close portrait of {AK}, sweaty forehead, Karachi sabzi mandi background, bright midday sun, {ST}", 768, 768),
 "bilal_face": (f"close portrait of {BI}, curious face, Karachi vegetable market background, bright midday sun, {ST}", 768, 768),
 "ch_rehri": (f"{AK} weighing red tomatoes on a scale at his wooden push cart in crowded Karachi vegetable market, {BI} standing beside him, harsh midday sun, {ST}", 1280, 720),
 "ch_sun": (f"{AK} gently pushing down the head of {BI} who squints up at the bright sun, Karachi vegetable market, {ST}", 1280, 720),
 "ch_dark": (f"Karachi vegetable market suddenly in total darkness at noon, stars in black sky, {BI} frightened hugging his father's leg, {AK} staring straight up at the sky, dim phone lights, {ST}", 1280, 720),
 "ch_kitchen": (f"{AK} in a small dim Karachi home kitchen by candle light looking worried at a 10 kg flour sack, {ST}", 1280, 720),
 "ch_door": (f"{AK} sitting awake at night beside a locked wooden door holding an iron rod, candle light, frost on walls, breath visible in cold, {ST}", 1280, 720),
 "ch_blanket": (f"{BI} hiding under a thick blanket in a freezing dark room, only scared eyes visible, candle light, frost, {ST}", 1280, 720),
 "ch_locked": (f"{AK} wrapped in shawl stepping out of his house into a dark frozen Karachi street at night, locking the door behind him, {ST}", 1280, 720),
}
def get(item):
    k, (p, w, h) = item
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(p) + f"?width={w}&height={h}&seed=4242&nologo=true&model=flux"
    for _ in range(4):
        time.sleep(48)
        r = subprocess.run(["curl", "-s", "--max-time", "240", "-o", f"public/v1212img/{k}.jpg", "-w", "%{http_code} %{size_download}", url], capture_output=True, text=True)
        if r.stdout.startswith("200") and int(r.stdout.split()[1]) > 20000:
            return k, r.stdout
    return k, "FAIL " + r.stdout
P2 = {
 "ch_rehri": (f"wide shot, busy Karachi vegetable market street at harsh noon, wooden push cart full of red tomatoes, {AK} weighing tomatoes on a hand scale, small boy beside cart, {ST}", 1280, 720),
 "ch_sun": (f"father's hand on small boy's head pushing it down, boy squinting up toward blinding sun in sky, Karachi market, sun flare, {ST}", 1280, 720),
 "ch_dark": (f"pitch black city market at noon under starry night sky, frightened small boy clinging to father's leg, silhouettes lit only by phone flashlights, {ST}", 1280, 720),
 "ch_door": (f"night, dark room lit by one candle, {AK} sitting on floor against a locked wooden door gripping an iron rod, frost, {ST}", 1280, 720),
 "ch_locked": (f"night, frozen dark Karachi street, snow, {AK} wrapped in grey shawl locking his house door from outside, {ST}", 1280, 720),
}
P.update(P2)
only = sys.argv[1:]
with ThreadPoolExecutor(1) as ex:
    for k, s in ex.map(get, [i for i in P.items() if not only or i[0] in only]):
        print(k, s, flush=True)
