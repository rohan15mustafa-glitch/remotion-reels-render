# OUR STYLE — v3 "Side-Frame Doc" (2026-12-10)

Base: `EDIT_STYLE.md` (v2) ka grammar, captions rule, audio rule aur realistic/cinematic look waise hi rehte hain.
Yeh file uske UPAR hamara apna taste hai: kya badla, kya naya add hua. Jahan dono takrayen, yeh file jeetti hai.
2D/cartoon ab bhi CANCELLED.

---

## 0. Hamari pehchaan (3 signature cheezein)
Har video mein yeh teen cheezein zaroor hon, taake viewer 2 second mein pehchan le:
1. **Side-Frame B-roll** — speaker ko hatane ki bajaye uske SAATH b-roll (sec 1).
2. **Amber + Teal palette** — reference ka yellow/red sirf danger ke liye; baqi hamara apna rang (sec 7).
3. **"Fact Chip" sting** — har bade fact par ek chhota chip + ek hi signature sound (sec 5).

---

## 1. Side-Frame B-roll (main naya idea)
Reference mein b-roll aata hai to speaker GHAYAB ho jata hai. Hum aksar speaker ko screen par rakhte hain aur b-roll uske BAGAL mein lagate hain. Connection nahi tootta, aur b-roll ki zaroorat bhi kam.

### 16:9 (long video) — 4 layouts
| Layout | Kab | Kaise |
|---|---|---|
| **A. Slide-Aside** | normal explanation | Speaker frame 100% → 42% width, screen ke LEFT ya RIGHT par slide (0.4s, ease-out). Khali side par b-roll window (rounded 24px, 3° tilt, soft shadow). Speaker side par halka blur NAHI — dono sharp. |
| **B. Floating Card** | chhota reference (logo, photo, article line) | Speaker full-screen rehta hai. Sir ke bagal (face ke opposite side) ek card pop (scale 0.85→1 + 6px bounce), 2.5D parallax drift. Max 2 cards ek waqt. |
| **C. Window Over B-roll** | dramatic / location beat | Speaker ka background REMOVE NAHI karna. Speaker apne asli background ke saath ek rounded window (left/right third) mein, peeche full b-roll chalta hai. Window par amber rim-light glow. |
| **D. Full Cutaway** | recon, map, article highlight | Reference wala normal full-screen cutaway. |

- **Side rule:** speaker jis taraf dekh raha hai, b-roll USI taraf aaye (eye-line follow). Agar seedha camera mein dekh raha hai to alternate: L, R, L…
- **Mix ratio:** A 35% · B 20% · C 10% · D 35%. Lagatar 2 baar same layout nahi.
- **Exit:** b-roll window wapas side mein slide out + speaker 100% par wapas (0.35s) — flash ki zaroorat nahi. Yeh hamara "soft cut" hai.
- Side window ke andar bhi Ken Burns (slow push 3%) chalta rahe, still mat chhodo.

### 9:16 (Shorts) — vertical versions
- **Top-Split:** b-roll upar 55%, speaker neeche 45%, beech mein 4px amber line jo left→right draw hoti hai.
- **Corner Bubble:** b-roll full-screen, speaker gol (circle) bubble neeche-left/right mein, amber ring. Bubble mein speaker bolte waqt halka pulse (audio level se).
- **Peek Card:** speaker full, b-roll card upar-third mein (face ke upar, chehre par kabhi nahi).
- Captions hamesha in sab ke neeche safe-zone mein (YouTube UI ke upar, ~68-72% height).

---

## 2. Rhythm (retention engine)
- **Pattern interrupt har 5-7 second:** layout change, zoom punch, card pop, ya cutaway — kuch na kuch hile. Shorts mein har 2-3 second.
- **Zoom Punch:** key word par speaker frame 100→108% in 3 frames, phir 0.5s mein wapas 104%. Har 15-20s mein ek, zyada nahi.
- **Hook (pehle 3 second):** pehla jumla + uska sab se strong visual + bada keyword caption. Logo / intro kabhi nahi.
- **Open loop:** 20-30s par ek sawal on-screen ("lekin asal raaz abhi baaqi hai…") — jawab video ke aakhri 25% mein.
- **Shorts loop:** aakhri line aise cut karo ke pehli line se jud jaye (seamless rewatch).

---

## 3. Naye graphics (reference mein nahi the)
- **Chapter Progress Bar:** 16:9 mein top par patli (4px) teal bar, chapters par chhote notch. Chapter badle to notch amber blink + chapter naam 1.5s top-left.
- **Source Chip:** har article/claim par chhota translucent pill bottom-left: `📰 Reuters · 2024`. Trust badhata hai, 2.5s.
- **Glossary Pop:** mushkil lafz (e.g. "sanctions") par side mein mini card: lafz bold + 1 line Roman Urdu matlab. 3s.
- **Live Counter Badge:** number bola jaye to side mein bada number count-up (0→1.4B) amber digits, mono font, chhota unit neeche.
- **Mini-Map Tracker:** jis jagah ki baat ho rahi hai, top-right corner mein chhota desaturated map circle + red pulse dot. Location badle to dot glide kare.
- **Compare Split:** "pehle vs ab" / "X vs Y" — screen 2 halves, beech mein teal divider jo hilta hai (wipe reveal), dono taraf label chip.
- **Freeze-Frame Intro:** naya character b-roll mein aaye to frame freeze (B&W + dim), naam outline text frame ke UPAR, 1.2s, phir resume. Koi cutout nahi.
- **Scanner Reveal:** document/photo par ek teal horizontal line upar→neeche chalti hai, jahan se guzre wahan detail sharp/colour ho jaye.
- **Pinned Quote:** kisi ka quote → torn-paper nahi, balke dark glass card (blur backdrop) side-frame mein, quote word-by-word, naam neeche chhota.

---

## 4. Transitions — hamari list
Reference ke burn/leak/flash rakhte hain, magar kam. Hamari priority:
1. **Side-slide soft cut** (sec 1) — sab se zyada.
2. **Amber light-leak** (orange → amber → teal tail) — hamara rang, V1 ka pink/purple nahi.
3. **Whip-pan blur** (horizontal motion blur 6 frames) — b-roll se b-roll.
4. **Match cut** — gol cheez → gol cheez, haath → haath. Har video mein kam az kam 2 try karo.
5. **White flash + bass** — sirf bade reveal par (video mein max 4).
6. **Black dip** — sirf twist se pehle (max 2).
Glitch sirf tech/AI topic mein.

---

## 5. "Fact Chip" sting (signature)
- Video ke har BADE fact (3-6 per video) par: amber chip (rounded, black bold caps, e.g. `FACT · 1947`) speaker ke side mein slide-in + ek hi chhoti signature sound (soft "tick-whoosh" Mixkit se ek fix kar lo, hamesha wahi).
- Viewer ko yeh sound pehchan ban jaye. Kisi aur jagah yeh sound use NAHI hogi.

---

## 6. Captions (v2 rule upgrade)
v2 ki saari rules (hamesha ON, word-sync, 2-4 words) qaim. Sirf look badla:
- Box rang: **dark navy translucent (#0E1A2B @ 85%)** + white bold caps — blue solid nahi.
- Jo lafz bola ja raha hai woh **amber** ho jaye (karaoke highlight), baqi white.
- Number / naam = amber box black text. Danger = red box (v2 jaisa).
- Emoji kabhi nahi (serious doc tone).

---

## 7. Colour palette (hamara)
| Rang | Hex | Kaam |
|---|---|---|
| Charcoal | #101318 | base bg |
| Navy glass | #0E1A2B | caption / card bg |
| **Amber** | #FFB020 | primary accent, highlight, chips, counters |
| **Teal** | #19C3B3 | secondary: progress bar, scanner, divider, routes |
| Red | #E0262F | sirf danger / death / scandal |
| White | #F4F4F2 | text |
- Grade: teal shadows + warm skin (orange-teal), halka film grain (3%) poori video par, vignette 15%.
- Article highlight: facts amber, scandal red (v2 ka yellow → amber).

---

## 8. Audio additions
v2 audio rules qaim (music light, -28 to -32 LUFS, Mixkit only, self-generate nahi). Naya:
- **Side-slide** par bahut halki whoosh (15% vol), har baar nahi — 2 mein se 1 baar.
- **Silence hit:** sab se bade line se pehle music 0.5s band → line → music wapas. Video mein 1-2 baar.
- **Room tone** kabhi zero na ho — cuts par halka ambience bed taake jump-cut kharab na lage.

---

## 9. Ending
- Conclusion speaker par, magar Layout B (floating card) mein pehle chapters ki 3 chhoti recap cards side mein ek-ek kar aayen.
- End screen: speaker Layout A mein left par slide, right side par **next video card** (thumbnail = face rule) + "AGLI VIDEO" amber chip. Subscribe animation chhota, bottom.

---

## 10. Implementation notes (Remotion)
- Naye components banane hain: `SideFrame` (A), `FloatCard` (B), `CutoutStage` (C), `ProgressBar`, `SourceChip`, `GlossaryPop`, `CounterBadge`, `MiniMap`, `CompareSplit`, `FactChip`, `CornerBubble` / `TopSplit` (Shorts).
- **RULE: editing mein background remove NAHI karna** (no rembg / matte / cutout). Speaker hamesha apne asli background ke saath dikhe.
- Plan JSON mein har segment par `layout: "A" | "B" | "C" | "D"` aur `side: "L" | "R"` field add hoga.
