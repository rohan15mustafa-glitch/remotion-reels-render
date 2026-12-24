"""v1219 AI images (koi asli insaan nahi): mahol, misaalein, be-naam log. Pollinations, same seed."""
import urllib.parse, subprocess, sys, time
ST = "photorealistic cinematic documentary photo, 35mm, moody teal and amber light, high detail, no text, no watermark"
P = {k: (f"{v}, {ST}", 1280, 720) for k, v in {
 "lab_boy": "a 19 year old young man in deep sleep on a sleep laboratory bed, EEG electrode wires attached to his head, eyes closed, blue dark room",
 "lab_wide": "wide shot of a dark sleep laboratory, a young man asleep on a bed with many EEG wires, a scientist with a clipboard sitting beside the bed, monitors with brain waves",
 "lab_eyes": "extreme close up of closed eyelids of a sleeping young man with small round electrodes beside the eyes, blue light",
 "lab_scientist": "a scientist in white coat seen from behind leaning to a microphone, looking through a glass window at a sleeping person in a dark sleep lab",
 "flying": "surreal dream, a man in shalwar kameez flying above clouds over a sleeping city at night, moonlight, seen from behind",
 "running": "surreal nightmare, a man trying to run in a long dark corridor, his feet sinking in thick black mud, seen from behind",
 "sleeper": "a Pakistani man sleeping peacefully in his bed at night, moonlight through window, ceiling fan",
 "eeg_1951": "a 1951 vintage EEG machine with many ink pens drawing wild waves on moving paper, dark laboratory, close up",
 "boy_1951": "a 1950s laboratory room at night, a small child sleeping under a blanket on a bed seen from far away, wires going to a machine, one lamp",
 "caveman": "a prehistoric hunter with a spear running from a huge sabre toothed cat at night, campfire light, seen from behind",
 "shopkeeper": "a Pakistani shopkeeper inside a small dark grocery shop at night, shutter half closed, sorting boxes on shelves with a lamp",
 "school_house": "surreal dream, a school classroom with desks and blackboard merged inside an old Pakistani grandmother house courtyard, foggy",
 "rote": "a tired student at a desk at night with a huge pile of books, reading, table lamp",
 "chai_morning": "a cup of steaming milk chai on a bedside table in the morning sun, unmade bed in background, smoke like fading dream",
 "delete": "scientific 3d render of glowing brain memories turning into dust particles and flying away, dark background",
 "blind_dream": "hands of a blind person touching a rose flower, sound waves and smoke around in a completely dark background",
 "shadow_room": "a dark bedroom at 3 am, a tall black shadow figure standing in the corner, ceiling fan, view from the bed",
 "paralysed": "a man lying on his back in bed with wide open scared eyes, dark bedroom at night, blue moonlight, cannot move",
 "lock_body": "a heavy old iron padlock with chain glowing amber in a dark room, blurred bed in background",
 "cat_night": "a cat standing up at night in an old 1959 laboratory with an arched back and attacking pose, dramatic light",
 "punch": "a man asleep in bed swinging his fist in the air at night, motion blur, blanket flying, his eyes closed",
 "shaking_hand": "close up of an old man's trembling hand holding a cup of tea, motion blur, dim light",
 "door_knock": "a fist knocking on an old wooden door at night, light under the door",
 "doctor": "a Pakistani doctor in white coat talking kindly with a patient in a clinic, seen from the side",
 "wh_night": "the empty dark east room of an 1865 mansion, a coffin with candles far away, people in black mourning seen from behind",
 "sky_dreams": "aerial night view of a huge city with thousands of small glowing thought bubbles of light rising from houses",
 "hospice_bed": "an old patient in a hospice bed near a window at sunset, holding a hand, peaceful, seen from behind",
 "reunion": "an old man walking to the glowing silhouettes of his parents and friends in a bright misty field, seen from behind",
 "pillow": "a white pillow on a bed at night with tiny stars and galaxies glowing out of it, magical",
 "dream_world": "surreal dream landscape, a person asleep on a floating bed above an ocean of stars, doors and staircases floating",
 "forecast": "an old crystal clock and a calendar with pages flying in a dark room, mysterious light",
 "phone_night": "a worried Pakistani woman sitting on the edge of bed at night after a bad dream, lamp light, seen from the side",
}.items()}
P2 = {'lab_boy': 'photo of a young man with short black hair and light stubble sleeping in a hospital bed, eyes closed, many colorful EEG electrode wires glued on his head, sleep study, realistic photograph', 'lab_eyes': 'close up photo of a sleeping man face, both eyes closed, small white electrode stickers next to his eyes, realistic photograph', 'lab_wide': 'photo of a sleep study room, male patient sleeping in bed with EEG wires on his head, computer monitors showing brain waves next to the bed, realistic photograph', 'sleeper': 'photo of a man sleeping in his bed at night, head on pillow, eyes closed, blue moonlight, realistic photograph', 'paralysed': 'photo of a scared man lying on his back in bed at night, eyes wide open, blue light, close up, realistic photograph', 'shadow_room': 'photo of a dark bedroom at night with a tall black human shadow standing in the corner next to the bed, scary, realistic photograph', 'lab_scientist': 'photo of a scientist in white coat sitting at a desk with many monitors showing brain waves at night, seen from behind, realistic photograph', 'flying': 'photo of a man in white shalwar kameez flying in the sky above a city at night, arms open like a bird, clouds, surreal, realistic photograph', 'running': 'photo of a scared man running in a dark forest at night chased by a shadow, motion blur, realistic photograph', 'eeg_1951': 'photo of a vintage 1950s polygraph machine with ink needles drawing waves on paper, close up, realistic photograph', 'blind_dream': 'photo of a hand gently touching a red rose flower, black background, realistic photograph', 'lock_body': 'photo of an old iron padlock with a heavy chain, close up, amber light, black background, realistic photograph', 'cat_night': 'photo of an angry cat with arched back jumping to attack in a dark room, realistic photograph', 'punch': 'photo of a man in bed at night with eyes closed throwing a punch in the air with his fist, blanket, realistic photograph', 'shaking_hand': 'photo of an elderly man hand holding a tea cup, trembling, close up, realistic photograph', 'door_knock': 'photo of a hand knocking on an old wooden door at night, realistic photograph', 'doctor': 'photo of a Pakistani doctor in white coat talking to a patient in a clinic, realistic photograph', 'wh_night': 'photo of a wooden coffin in a dark hall with many candles, 19th century funeral, people in black clothes from behind, realistic photograph', 'sky_dreams': 'photo of thousands of glowing paper lanterns rising over a big city at night, realistic photograph', 'hospice_bed': 'photo of an old man lying in a hospital bed by the window at sunset, someone holding his hand, warm light, realistic photograph', 'reunion': 'photo of an old man from behind walking toward two glowing silhouettes in a misty field at sunrise, realistic photograph', 'pillow': 'photo of a white pillow on a bed at night with glowing stars and galaxy floating above it, magical, realistic photograph', 'dream_world': 'surreal photo of a bed floating in a sky full of stars and clouds, a person sleeping on it, realistic photograph', 'phone_night': 'photo of a worried woman sitting on the edge of her bed at night, lamp light, realistic photograph', 'delete': 'photo of old family photographs burning and turning into ash and sparks, black background, realistic photograph', 'chai_morning': 'photo of a hot cup of milk tea on a bedside table in morning sunlight, steam, bed in background, realistic photograph', 'rote': 'photo of a tired student studying at night with a big pile of books, table lamp, realistic photograph', 'forecast': 'photo of a calendar and an antique clock on a dark table, mysterious light, realistic photograph'}
P = {**{k: (v, 1280, 720) for k, v in P2.items()}, **{k: v for k, v in P.items() if k not in P2}}
LAST = 0.0
def get(k, p, w, h):
    global LAST
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(p) + f"?width={w}&height={h}&seed=77&nologo=true&model=flux"
    r = None
    for _ in range(4):
        time.sleep(max(0, LAST + 46 - time.time())); LAST = time.time()  # limit: 45s mein 1 request
        r = subprocess.run(["curl", "-s", "--max-time", "240", "-o", f"public/v1219img/{k}.jpg", "-w", "%{http_code} %{size_download}", url], capture_output=True, text=True)
        if r.stdout.startswith("200") and int(r.stdout.split()[1]) > 20000:
            from PIL import Image
            f = f"public/v1219img/{k}.jpg"; im = Image.open(f).convert("RGB"); W, H = im.size
            im.crop((int(W * .04), 0, int(W * .96), int(H * .92))).save(f, quality=93)  # watermark neeche daayen
            return r.stdout
    return "FAIL " + (r.stdout if r else "")
only = sys.argv[1:]
for k, (p, w, h) in P.items():
    if only and k not in only: continue
    if k in ('boy_1951','caveman','shopkeeper','school_house'): continue
    print(k, get(k, p, w, h), flush=True)
print("CHARSDONE")
