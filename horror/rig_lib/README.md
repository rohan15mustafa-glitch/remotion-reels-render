# rig_lib — har horror video mein LAZMI (user ka hukm 2026-12-28)

Kirdar = **kathputli**: hisse (sar, dhar, bazu, kohni, haath, taang, pair) + jor. Har hissa **RIGID** ghoomta hai.
**Koi warp / laher / khinchaav nahi.** Khara banda 1% bhi nahi hilta; sirf woh harkat jo code mein likhi (palak, nazar, baat, ishara, girna...).
Pehli misaal: `horror/rigdemo/` (anim.py + shots.py), aawaz `horror/rigdemo_vo/` (vo.py + mix.py, audio_lib se).

## Folder
| Hissa | Kya |
|---|---|
| `core/puppet.py` | Kathputli: ek poori tasveer + `rig.json` se hisse kaat'ta hai, bazu ke peeche ki jagah SIRF dhar ki kinara line ke andar bharta hai (jism kabhi nahi phailta), palak / putli / munh / jazba (mood) upar ki layer |
| `core/ease.py` | easing, anticipation, overshoot, Spring (follow-through), noise |
| `core/pose.py` | pose jodna (mix/add/mirror) |
| `core/ik.py` | 2-haddi IK (pair farsh par, haath kisi cheez par) |
| `core/timeline.py` | shot ke andar harkaton ki list |
| `motions/` | **54 harkat files** (`motions.catalog()` sab ka kaam batata hai; naya: run_front, walk_front) |
| `camera/` | push_in, pull_back, drift, pan_reveal, zoom_face, dutch, handheld, shake, whip, vertigo, apply/to_screen |
| `light/` | tube_flicker, candle, lightning, pool, torch, under_light, rim, window_light, grade(night/sepia/blood/sick/cold) |
| `fx/` | grain(static), vignette, chroma, motes, rain, fog_layer, breath_vapor, blood_drip, vhs, cctv_stamp, glitch, speed_lines, iris, dip_black, flash, finish |
| `bg/` | Plate (layers + parallax + manzar ki zindagi: sway/pankha/darwaza/roshni), floor_y, scale_at, contact_shadow, match_light, depth_fade, auto_floor, **depth_point + travel_check (raasta usool)** |
| `edit/` | scare_seq (build→release→khamoshi→hit→nikal jao), shot_lengths (median 2.5s), vary |
| `qa.py` | LAZMI jaanch: `py -3.12 -m rig_lib.qa sheets video.mp4 out/` (3 frame/sec) + still check (bila wajah harkat) |
| `chars/<naam>/rig.json` | kirdaron ki kathputli (nargis, tara, tej) |

## Nayi kathputli (5 minute)
1. Kirdar ki **saamne wali khari** tasveer (pink background) `chars/<naam>/` mein.
2. `rig.json`: jor (neck, pelvis, sh/el/wr/tip, hip/kn/an/toe, `_l` = screen ka baayan), motai `r`, `hem` (kurta ka kinara), `eyes`, `mouth`, `lid` (khaal ka rang).
3. Test sheet: 3 pose (seedha, bazu upar, kohni mod) → khud zoom kar ke dekho: kinara, rang, naap, jism phaila to nahi.
4. Saari/chaadar mein bazu chhupe hon to `"lock_arms": true` (sirf chehra hilega).

## Pakke usool (user ne pakde)
- Saamne wale rukh mein **ghutna nahi murta** (bura lagta hai). Chalna/daurna = side wali **4 tasveeron ka cycle** (walk 0.15s, run 0.1s). Ek tasveer ko sarkana MANA.
- Bazu uthane par kamar/koolha bahar phaile = ghalti (theek ho chuki). Har nayi kathputli ka sheet check.
- Muskurahat wali tasveer darr ki line par: `mood` = fear / neutral / sad / angry (munh ki nayi layer, khaal warp nahi).
- Har manzar mein koi banda ho aur kuch hil raha ho. Khaali manzar sirf tab jab cheez khud harkat kare (chadar, nishan).
- Hawa mein bhoot: saya farsh par, pairon se door (`lift`).
- Haath darwaze ki daraar se: `clip` mask, jism darwaze ke peeche.
- Har video ke baad: nayi harkat yahan nayi file, `motions/__init__.py` ki LIST mein naam. Kabhi delete nahi.

## Raasta usool (user ki pakdi ghalti 2026-12-28)
Corridor/surang = gehrai wala raasta. Wahan side cycle ko baayen-daayen chalana = kirdar deewar ki taraf. Wahi cycle raaste ki farsh line par chalao:
`x, y, k = bg.depth_point(VP, NEAR, s, spread)` (s .95 paas → .55 door), size `640*k`, mooh raaste ki taraf. Har shot se pehle `bg.travel_check(...)`.

## Jaanch (MOST IMPORTANT)
Render ke baad **2 pass**, har second ke **2-3 frame**. Ghalti = theek karo + dobara render + dobara 2 pass. Phir hi final.

## Aakhri Order (2026-12-29) se naya
- `fx/smoke_seep.py` → `smoke(x, y, w, hgt, t0, a, up)`: jhiri/chhat/munh se rengta kaala dhuan (acts mein). `fx/phone_text.py` → `phone(lines, t0, head=..)`: khaali phone screen par order/missed call likhai.
- `tools/pinkfix.py`: bazu-kamar ke beech band pink tukda saaf (render mein pink dhabba). `tools/sheet_split_grid.py`: chehre ki sheet ko grid se kaatna. `tools/rigtest.py`: kathputli test sheet (vid folder se chalao).
- Moti jacket/shawl wale kirdar (bazu dhar se chipke): `lock_arms: true` rakho, warna bazu uthane par jacket phati lagti hai. Sar ka jhukao 3-4 degree se zyada nahi (collar sar ke saath ghoomta hai).
- Putla (2026-12-29): `fx/thread.py` → `hang_thread`, `needle`, `embers` (latakta dhaaga + jhoolti sui, sui ki lakeer, jalti chingaariyan). `audio_lib/thread_sfx.py` → `srrr()`, `needle_tik()`. Seedhi par chalna: lateral cycle + `y1/h1` dhalaan (putla/shots.py `walk_lat`). Sheet ke 2 pose ek tukde mein jud jayein to kaat kar alag karo (faraz_sheet_5 → 5 + 8). cut.py: pink pehchaan chaaron konon se (upar shehteer wali tasveer bhi kate).
- Ek Zyada (2026-12-29): `fx/water.py` → `drops`, `ripple`, `shimmer`, `tally` (ginti ki lakeerein), `grow` (bhoot ka chehra jhatke se bara). `edit/split_long.py` → `split_long(SH, dur)`: 5s se lamba shot khud tukdon mein, har tukda naya zaviya. `tools/sheet_split_rows.py`: walk/run/pose sheets ko rows se kaatna (row ki unchai ek, taake cycle mein size na uchhle); cut.py mein `_(walk|run|wb)_N` ki poori unchai rakho. Bus/kamra = aisle mein waist-up kathputli (pair frame se neeche, y≈1180 h≈1100). Kaala saya (`*_sil`) par `tint=(.05,.05,.05)` warna pink kinara. Kathputli par `phone_ear`, seedha upar `point ang 160`, `scream` (aankh ulti) close mein MANA.
- Dhund (2026-12-29): `fx/road.py` → `fog_tile` (dhund BINA seam; `fx.fog_layer` tez dhund mein seedhi lakeer deta tha), `car_lights` (laal/safed/peeli gaari ki battiyan dhund mein), `lights_in_box` (side mirror ke andar battiyan + palak), `box_mask`, `water_mask` (paani mein doobna). Kirdar `chars/dh_bilal`, `dh_rehmat`, `dh_gulnaz` (rehmat/gulnaz `lock_arms`). `audio_lib/styles` mein `sad`. Bus ke andar baat = `bus_andar` (camera windscreen par, peeche seaten) ke aage waist-up kathputli + sunne wale ki `_peeth2` kinare par. Lambi mix (17 min) 60MB se bari ho to flac par `lowpass=13000`. Sheet ke doosre pose ka bacha tukda: cut.py mein `ONE` set (sirf sab se bara tukda).
