# EDIT STYLE — the only editing instruction (v2, 2026-12-08)

Source: frame-by-frame analysis at 2 fps of 3 reference videos in `public/reference/`:
- **V1** `33b44bd5…` = the user's own channel (earth explainer). This sets the base look.
- **V2** `b068a853…` = high-end investigative documentary (Nvidia/spy).
- **V3** `fbda5524…` = true-crime documentary (26/11 Mumbai).

The raw per-second notes and frames (`work/refframes/`) were deleted in the 2026-12-09 cleanup. This file holds everything from them. To re-check a detail, extract frames again from `public/reference/`.
The old 2D/cartoon style is CANCELLED. Everything is realistic and cinematic.

---

## 1. Core grammar (the loop that repeats the whole video)
```
SPEAKER (5-15s)  ->  transition flash  ->  2-4 cutaways (article / recon / map / graphic, 1.5-6s each)
  ->  transition flash  ->  SPEAKER  ...
```
- Speaker is on screen about 40-50% of the time. B-roll and graphics take 50-60%.
- After every 2-3 cutaways, return to the speaker.
- Long pure-speaker holds of 10-30s are OK for explanations, the sponsor, and the conclusion. During those, only small corner graphics are used.
- Cold open: 10-20s of cinematic b-roll before the speaker first appears (V1), or open on the speaker with a date tag typing in (V2/V3).
- Visuals are LITERAL to the narration: each new noun or idea gets a new visual on that word.
- **Callbacks:** reuse earlier clips and graphics when they are mentioned again. The same article is revisited with its highlight progressed further.
- **Recap burst:** before the conclusion, 5-8 earlier visuals at 0.5-1s each.
- **Escalation:** cut faster as tension rises (0.5-1.5s per shot at the climax, with hand, eye and face close-ups).

## 2. Speaker (A-roll)
- Two framings: medium-wide and tighter punch-in. Alternate them on every cut. Add a slow continuous push-in (+3-5%) within long holds.
- User's own look (V1): maroon textured wall with a green chair, warm/dark mood.
- Pro variant (V2/V3): background keyed and replaced with a STORY-MATCHED image (burning hotel, city at night, flag composite, B&W hostage scene, red grunge for dramatic beats). Change it per topic.
- Graphics on the speaker go ONLY in corners or at the sides, never over the face:
  - **Date tag** top-left: black box, white bold condensed caps, digits TYPE IN one by one ("20" → "2005", "DEC 2007"), small red accent bar. It often enters with a red wash.
  - **Person cutout:** B&W waist-up cutout bottom-right, with a name strip (black box, white bold caps, typed letter by letter). Or two cutouts flanking both sides (red outline glow). An unknown person is shown as a black or red silhouette.
  - **Org logo:** circle beside the head, with a caption.
  - **Neon blue question mark:** electric flicker beside the speaker, for mystery beats.
  - **CTA:** yellow box bottom-centre with black bold caps (link/handle). "LINK IN THE DESCRIPTION" white bar wipe → blue-box text.
  - **V1 sponsor graphics:** stat text and a round badge sticker that pops and rotates slightly, in the corners.
  - **Video thumbnail card:** top-right, for a recommendation.

## 3. Transitions (ranked by frequency)
1. **Yellow/orange FILM BURN:** a vertical band sweeps across, or a full-frame warm flash. 0.3-0.5s. The #1 transition between the speaker and cutaways.
2. **Warm LIGHT LEAK:** orange → pink → purple gradient over the outgoing shot, 0.5s. This is the V1 signature.
3. **RED WASH:** diagonal or side wipe of semi-transparent red over the speaker, 0.5s. Used for danger, scandal, and when a date tag enters.
4. **WHITE FLASH:** 1-3 frames of white, then a hard cut. Used for impacts and section punches.
5. **DEFOCUS BLUR:** gaussian blur out/in, 0.3-0.5s. The most common way back into the speaker, and used between b-roll clips.
6. **Hard cut:** on action in recon sequences.
7. **Milky white fade:** for emotional or slow moments.
8. **Purple wash or pink lens-flare burst:** a variant.
9. **Black dip:** 1-1.5s of pure black before violence or a twist. Variant: flash → black → flash stutter.
10. **Special, rare:** glass/prism glitch (sponsor in/out), dust disintegration, zoom-blur punch onto the face, cyan glitch scanlines on CCTV.

## 4. Articles and documents (most-used cutaway)
- Screenshot on its own bg: dark (black or navy, white serif), light (cream or grey paper with vignette), or coloured (royal blue / brown).
- Outlet logo or name at top. A faded related photo underlay is OK.
- **Highlighter sweeps word by word IN SYNC with the VO:**
  - YELLOW for facts.
  - RED box with white text for scandal or negative words.
  - ORANGE for the most important phrase, layered over yellow.
- **Red hand-drawn ellipse** draws on around a key number or word.
- **Motion:**
  - Enters from slightly zoomed out or blurred.
  - Slow push-in and drift up. After the first read, the camera zooms into the key paragraph.
  - Exits with blur, a white flash, or a burn.
  - Holds of 5-17s are fine because the highlight keeps moving.
- **Variants:**
  - Torn-paper strip slides up over footage (bottom third) with a highlighted quote.
  - Article with the person's photo fading in on the right side.
  - Sticky handwritten note pinned on a court document.
  - Icon row: round dark icons pop in one by one under the text, synced to the listed items.
  - Data table: camera scrolls down to a row and the whole row highlights yellow.
  - Macro newspaper word with shallow DOF.

## 5. Maps (micro detail)
Common rules:
- DESATURATED dark satellite: near-B&W land and dark navy/charcoal sea, with a radial vignette.
- Camera always moving: slow drift, zoom, or follows the moving object so it stays near centre.
- Elements pop in in narration order. A red pulse flash on entry. Exit with a burn or blur.

**Map types:**
- **A. City targets** (V3 9:13, 12:21, 15:53):
  - Origin = YELLOW dot with a thin yellow ring and yellow text label (no box).
  - Targets = red dot with white ring and red glow, plus a white sentence-case label. Or a white box with black bold text, a tiny purple corner triangle, and a black pill below ("● 2 terrorists").
  - WHITE DASHED lines draw origin → target one at a time, with a distance pill (white rounded box, "900 m") in the middle.
- **B. Route / travel** (V2 12:34, V3 12:03, 9:25):
  - Vector icon (ship/boat) moves. A white dashed trail grows behind it, a white dotted path shows ahead, or a RED glowing trail with white V-wake.
  - Label = light-grey rounded box with black bold caps ("KUBER").
  - Measurement = yellow line with end ticks plus yellow spaced caps ("~4 NAUTICAL MILES").
  - Line style: past = white dashed, current = solid yellow curved line drawing on.
  - Target = yellow crosshair reticle with pulsing rings.
  - GPS box = dark translucent box, grey small caps title, yellow mono coordinates, leader line to the target.
- **C. People on a map** (V3 13:07, 12:21):
  - HEXAGON portrait markers (white border) with a black pill name label (white caps).
  - Unknown = noise-filled hexagon.
  - A cluster of red silhouette avatars splits and travels along dotted paths, with an info card (light grey box, bold black name + small sublabel).
- **D. World / globe:**
  - 3D globe on dark space with a yellow arc and a plane icon flying repeatedly, plus white pin-avatar labels.
  - Or a tilted satellite earth with chromatic aberration, where a polaroid flies along a glowing RED line and the camera tracks it.
  - Or a flat world map with a white dotted arc and cutout objects travelling along it.
- **E. Region:**
  - Country or region FILLED flat red with a darker outline, labels in small black boxes.
  - Optionally a person cutout placed on the country.
- **F. Stylised vector street map** (V3 2:00):
  - Navy sea, charcoal land, beige roads, green parks. Tilted 3D, slow zoom-out.
  - Cream circle markers with black-box white caps labels. Pulsing red ring on the active place.
- **G. V1 simple:** smooth zoom-out India → world, white pill city labels with a dot, region filled red.
- Polaroids of each location DROP onto the dark map one by one (slight rotation, bounce, shadow) to form a collage.

## 6. People, evidence and collage graphics
- **Corkboard / evidence board:**
  - Cork texture, B&W polaroids with typewriter captions ("SAJID MIR · LeT / handler"), red pins and red string, yellow sticky notes ("$25,000"), red silhouette card for an unknown person, "CASE FILE" tag.
  - Camera pans card to card with blur between, slight 3D tilt, then pulls back to the whole board.
- **Clothes-peg cards** hanging on a string, on a teal wall with a spotlight.
- **Portrait row:**
  - Dark textured bg. Rounded photo cards pop in left → right (blur → focus), with white bold caps name and a tiny role in brackets below.
  - Growing to a big MEMORIAL GRID: many small cards filling rows one by one, with lilies at the bottom edge.
- **Group photo identify:** B&W photo with slow push. Thin yellow circles appear around faces one by one, with white pill labels on a leader line.
- **Magnifier loupe:** small circle on a detail, linked by a line to a big circle showing it enlarged.
- **Photo-in-frame:** archive photo in a white-bordered print, tilted, scales in and straightens.
- **Archive annotations:** red circle on a head, red hand-drawn arrow, red caps label ("AK-47"). Eye circles with colour words.
- **Phone-call transcript card:**
  - Black grainy bg, two blurred-face portrait cards with an offset dark-red shadow block, white caps role labels.
  - Phone icon with ringing waves. RED bold caps quote revealing line by line.
- **Audio-waveform card:** two silhouette frames with grey role tags, a live waveform pulsing between them. Plays the real audio, held 10s+.
- **SD-card / network graphic:** circle avatar at top, cards with changing photos, other people's circles pop in left and right.
- **Inventory row:** square item thumbnails pop in left → right, with count numbers and tiny labels.
- **ID card on wooden desk:** spotlight, highlight on fields, then pull back to reveal many cards.
- **CCTV mosaic:** 1 → 4 → 9 → 16 tiles, then a single hero clip.
- **Photo wall:** B&W photos turn to colour one by one (V2).
- **Numbered section card:**
  - Torn-paper grey bg with a yellow-outlined B&W cutout and a huge outline numeral.
  - Title typed word by word.
- **Chapter card** "VIDEO #xxx" over a burning or textured image with RGB split.
- **Data graph:** yellow line draws with labelled dots, then a "~90x" bracket callout. Waffle chart with a % counter. Counters counting up.

## 7. B-roll footage
- **Cinematic AI reconstruction**, shot like a film:
  - Wide → medium → insert → over-the-shoulder, plus shot/reverse-shot for calls.
  - Slow-mo details (casings, hands, eyes). Warm/teal grade.
  - Tiny "REPRESENTATIONAL" tag top-right.
- **V1:** realistic AI image-to-video clips with real motion, 2-5s each, in bursts of 2-4. Ken Burns slow push on stills.
- **Archive/news footage:**
  - ROUNDED-CORNER frame, black surround, heavy vignette.
  - "COURTESY: …" tiny credit bottom-right. Keep the original subtitles and timestamps.
- **Vertical phone footage:** a centre column with a blurred duplicate filling the sides.
- **Location b-roll:** YELLOW tag bottom-centre ("FARIDKOT, PAKISTAN", black bold caps), or a small white type-on label bottom-left ("THE OBEROI, MUMBAI").
- **Emotional beats:** slow push to an extreme close-up of the eyes, B&W desaturation, red tint for a death moment.

## 8. Text and lower-thirds
- **Keyword captions (V1, not full subtitles):**
  - White bold caps on BLUE box strips, typed word by word, bottom-centre or centre.
  - Two-line question style: big line plus a smaller line.
  - Single big word card ("ocean").
- **Name on footage:**
  - White bold caps with shadow, bottom-centre, no box, typed letter by letter.
  - Or white on a RED box ("HAFIZ SAEED").
  - Or name plus a smaller role line. Sentence-case variant ("Norma Rabinovich").
- **Big name BEHIND the subject** (depth occlusion) for a character intro.
- **Object label:** big white word next to the object ("AK-47").
- **Year lower-third:** "YEAR 1991" in a blue box, with a smaller place line.
- **Stat over footage:** a red box label ("166 CIVILIANS KILLED").
- **Fonts:**
  - Condensed bold sans for tags and labels.
  - Serif for articles.
  - Typewriter font for case-file cards.
  - Handwritten font for sticky notes.

## 8b. CAPTIONS — always ON (user rule, 2026-12-08)
- Every video gets full spoken-word captions, synced word by word to the VO from the transcript's word timestamps.
- Look (from V1): white bold caps on solid BLUE box strips. Words TYPE IN one by one as they are spoken.
- Chunk size is 2-4 words per caption (max ~22 chars per line, 1 line, 2 only if needed). The next chunk replaces the previous one; there is no scrolling.
- Key words (numbers, names, shock words) go on a YELLOW box with black text instead of blue. Danger words go on a RED box with white text.
- Position:
  - Bottom-centre at ~80% height.
  - Move to ~70% when a lower-third, name strip, location tag or CTA is on screen, so they never overlap.
  - Never over the speaker's face.
- Captions stay on over b-roll, maps and graphics. Hide them only when:
  - an article highlight or transcript card already shows the same words on screen, or
  - archive footage has its own burned-in subtitles.
- Small pop-in (scale 0.9→1, ~4 frames) per chunk. Fade out on transition flashes.

## 9. Colour palette
- Base: dark charcoal, black, navy.
- Accents:
  - YELLOW (#F5C518-ish) for highlight, origin and route.
  - RED (#D0021B-ish) for danger, target and scandal.
  - WHITE for labels.
  - ORANGE for top-priority highlights.
- Grade: desaturated, cinematic, vignette on almost everything. Slight RGB fringe on dramatic maps and photos.

## 10. Audio — background music + SFX (user rule, 2026-12-08)
- **Background music is ALWAYS on, and LIGHT.** Voice is king: the music must never compete with it.
  - Music level is about -28 to -32 dB LUFS under the voice (~8-12% volume) while the speaker talks.
  - Gentle swell to ~20% in VO gaps, the cold open, and recon montages without VO.
  - Sidechain/duck it smoothly (150 ms attack, 400 ms release). Fade in 1.5s at the start, fade out 2-3s at the end.
- **Music source** (licensed only): `public/music/mixkit/` (Mixkit free license). Never self-generate music. Don't use `public/music/ambient-original.wav`, because its source is unknown.
- **Pick music by mood**, and change the track at section changes with a 1-2s crossfade on a transition flash:
  - Explainer, curiosity → `documentary-discover`, `curiosity-staring-at-night-sky`
  - Mystery, investigation → `mystery-echoes`, `mystery-fragments-of-bangkok`
  - Dark, crime, danger → `dark-unforgiven`, `dark-vampires-in-the-city`
  - Sad, tribute, memorial → `sad-fallen`
  - Tech, AI → `tech-cyberpunk-city-2`
  - Dreamy, space → `dreamy-feedback-dreams`
  - Horror beat (short) → `horror-piano`
- **Music drops out** (fade to 0 over 0.3s) on the 1s black dip before a twist, then returns. It also ducks fully under real archive audio (calls, interviews, waveform card).
- **SFX are light too** (`public/sfx-library/`, Mixkit), at ~25-40% volume:
  - Whoosh on burn, light-leak and wash transitions.
  - Impact or short bass hit on a white flash.
  - Soft typing on date tags and name type-ons.
  - Pop on labels, cards and map markers popping in.
  - Paper slide on articles and corkboard cards.
  - Riser into big reveals.
  - Glitch on glitch transitions.
  - Camera shutter on polaroid drops.
- Never self-generate SFX either.

## 11. Ending
- Conclusion: long speaker hold (15-30s) with no b-roll.
- V1 outro: like icon + cursor click turns it blue, SUBSCRIBE button click → "SUBSCRIBED" + bell.
- Pro end card: B&W double-exposure image, "PRODUCED BY / <TEAM>" small spaced caps letter-reveal, then 1.5s black.
