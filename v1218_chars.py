"""v1218 AI images (koi asli insaan nahi): mahol, misaalein, be-naam log. Pollinations, same seed."""
import urllib.parse, subprocess, sys, time
ST = "photorealistic cinematic documentary photo, 35mm, moody teal and amber light, high detail, no text, no watermark"
P = {k: (f"{v}, {ST}", 1280, 720) for k, v in {
 "labour_door": "an empty Pakistani hospital corridor at 3 am, closed double door of a delivery ward with warm light spilling out under it, wall clock showing three",
 "nurse_father": "a nurse in white uniform and headscarf seen from the side telling good news to an anxious young Pakistani father in shalwar kameez in a dim hospital corridor at night",
 "newborn_boy": "a sleeping newborn baby fully wrapped in a soft blue blanket in a hospital bassinet, warm lamp",
 "newborn_girl": "a sleeping newborn baby fully wrapped in a soft pink blanket in a hospital bassinet, warm lamp",
 "two_cribs": "two hospital bassinets side by side in a dark nursery, one with a blue blanket and one with a pink blanket, seen from above",
 "nursery": "a long row of many hospital bassinets with wrapped newborn babies in blue and pink blankets, nursery ward, wide shot",
 "mushrooms": "thousands of small white fan shaped mushrooms covering a huge fallen log in a misty forest, macro",
 "egg_sperm": "scientific 3d render of one giant glowing round human egg cell with many tiny sperm cells approaching it, dark background, microscope look",
 "marble_ball": "one tiny glass marble lying on the ground next to a very large colorful plastic beach ball, low angle, dusk",
 "ancient_sea": "primordial earth one billion years ago, shallow sea with dark red algae on wet rocks, volcanic sky, no people, no animals",
 "equal_cells": "scientific 3d render of two identical small green round algae cells touching each other in dark water",
 "tandoorwala": "a Pakistani tandoor baker seen from behind slapping bread into a glowing clay oven at night, sparks, steam",
 "roti_sizes": "top view of a wooden table with one very large round flatbread on the left, one medium flatbread in the middle and a pile of many tiny flatbreads on the right",
 "mito_fight": "scientific 3d render inside a cell, a cluster of red glowing mitochondria clashing with a cluster of teal glowing mitochondria",
 "mother_child": "a Pakistani mother holding the hand of her small child walking on a village path at sunset, seen from behind, silhouettes",
 "lab_1990": "a 1990 genetics laboratory at night, researcher silhouette from behind looking at a glowing gel film on a light box",
 "switch_house": "a finger pressing an old wall light switch in a dark house, warm light just turning on in the next room",
 "spiny_ai": "a small brown spiny haired wild rat on a mossy forest floor on a subtropical Japanese island at night, macro",
 "conference": "a big scientific conference hall seen from the back, half of the audience raising hands and half not",
 "fading_chr": "scientific 3d render of a large X shaped chromosome next to a very small crumbling Y shaped chromosome turning to dust, dark background",
 "mandi_pk": "a crowded Pakistani vegetable market auction at dawn, crates of tomatoes, traders seen from behind",
 "scale": "an antique brass balance scale perfectly level on a wooden table, dark background",
 "old_book": "an old 1930 scientific book lying open on a wooden desk beside a fountain pen and a candle",
 "school_kids": "a group of Pakistani schoolboys and schoolgirls in uniform walking to school in the morning, seen from behind",
 "worm_attack": "scientific 3d render of a tiny transparent worm surrounded by glowing red bacteria, dark background",
 "same_locks": "a narrow old street at night with a long row of identical doors, every door having the same identical brass padlock",
 "thief_key": "a gloved hand holding one old key in front of a brass padlock on a wooden door at night, dramatic light",
 "many_locks": "a wall covered with dozens of completely different padlocks of many shapes and colors",
 "doctors": "doctors in white coats around a hospital meeting table reading a report, seen from behind",
 "tiny_feet": "gentle hands of a doctor holding the tiny feet of a newborn baby wrapped in white cloth, close up",
 "cell_war": "epic scientific 3d render, a swarm of thousands of tiny glowing amber cells rushing toward a few giant calm teal round cells, dark ocean",
 "two_roads": "an aerial view of a road splitting into two bright roads left and right with a dead overgrown broken path in the middle that ends in fog",
}.items()}
P2 = {'nurse_father': 'photo of a bearded Pakistani man in white shalwar kameez smiling with relief while a female nurse in white uniform holds a wrapped newborn baby, hospital corridor at night, warm light, realistic photograph', 'two_cribs': 'photo of two newborn babies side by side, one wrapped in a blue blanket and one wrapped in a pink blanket, sleeping, top view, hospital, realistic photograph', 'nursery': 'photo of a row of newborn babies in clear plastic hospital cots, blue and pink blankets, maternity ward, realistic photograph', 'mandi_pk': 'photo of a busy vegetable market in Pakistan, men in shalwar kameez selling tomatoes and onions in crates, crowd, morning light, realistic photograph', 'same_locks': 'photo of a long row of identical old wooden doors each closed with an identical brass padlock, narrow street, evening, realistic photograph', 'many_locks': 'photo of hundreds of colorful different padlocks hanging on a fence, close up, realistic photograph', 'conference': 'photo of a crowded scientific conference audience from behind, many people raising their hands to vote, stage with screen, realistic photograph', 'two_roads': 'aerial photo of a road that splits into two roads, left and right, forest between them, sunrise, realistic photograph'}
P.update({k: (v, 1280, 720) for k, v in P2.items()})
LAST = 0.0
def get(k, p, w, h):
    global LAST
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(p) + f"?width={w}&height={h}&seed=77&nologo=true&model=flux"
    r = None
    for _ in range(4):
        time.sleep(max(0, LAST + 46 - time.time())); LAST = time.time()  # limit: 45s mein 1 request
        r = subprocess.run(["curl", "-s", "--max-time", "240", "-o", f"public/v1218img/{k}.jpg", "-w", "%{http_code} %{size_download}", url], capture_output=True, text=True)
        if r.stdout.startswith("200") and int(r.stdout.split()[1]) > 20000:
            from PIL import Image
            f = f"public/v1218img/{k}.jpg"; im = Image.open(f).convert("RGB"); W, H = im.size
            im.crop((int(W * .04), 0, int(W * .96), int(H * .92))).save(f, quality=93)  # watermark neeche daayen
            return r.stdout
    return "FAIL " + (r.stdout if r else "")
only = sys.argv[1:]
for k, (p, w, h) in P.items():
    if only and k not in only: continue
    print(k, get(k, p, w, h), flush=True)
print("CHARSDONE")
