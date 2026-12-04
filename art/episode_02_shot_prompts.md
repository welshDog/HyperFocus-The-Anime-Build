# Hyperfocus Mode — Episode 2 Shot List and Image Prompt Map
## "Signal Noise"

**Status:** Draft 1.0 — pairs with `story/episode_02_draft.md`. Nothing here overwrites Episode 1 files.
**Shots:** 69 · **Estimated runtime:** about 4.6 min · **Generation:** `production/generate_priority_shots.py` conventions (Imagen 4 for stills, Veo for clips) — see "Before you generate".

**Each shot has:** type · aspect · duration · camera/motion note · what the beat is · a ready-to-paste prompt.
Prompts contain the locked anchor lines verbatim (from `art/character_consistency_pack.md` and the proven wording in `production/generate_priority_shots.py`). Nothing is paraphrased.

---

## Shot types

ECU extreme close-up · CU close-up · MS medium · MLS medium long · LS long · EST establishing · AER aerial · POV point of view · INSERT cut-in detail · HERO hero moment · WIDE wide

## Before you generate

- **Billing is currently blocked on the Google project** (403 "billing must be enabled" as of 4 Dec). Test model IDs first. Imagen 4 endpoints may be deprecated — the replacement path is Gemini-native image models.
- **Calm Lydrix shots use the clean-room wording** (`quiet young man, plain matte black hoodie, opaque dark sunglasses, white wired earphones`). Do NOT add "technopath", "cyberpunk", "glitch" or any glow word near him — Imagen turns even negations into glow (proven in Episode 1).
- **Hyperfocus Lydrix only in Scenes 8 and 10.** Glow is thinner and calmer than Episode 1's power shot: this is a listening, not a blast.
- **Make It Work interiors: warm amber only.** No screens, no neon, no Grid lines. (The Static cannot touch it.)
- **Aspect:** `9:16` portrait CUs and `1:1` inserts are rendered as before; Veo has no 1:1, so 1:1 stills render 16:9 clips. Save every file by its exact shot ID (`S4-06.png`).
- **Ghost Bolts (S9-02):** generate ONE Bolt screen shot and duplicate it in edit. Thirty slightly different Bolts would defeat the point: the ghosts are perfect, the real Bolt wobbles.
- **The four-second tell (S2-04, S8-03):** best done as a simple edit effect (a pulse every 4.0s) over a still. Don't try to generate it.

## Character and setting anchors (verbatim, used in every prompt below)

| Token | Anchor |
|---|---|
| `LYDRIX` | Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones. |
| `LYDRIX_HF` | Young male technopath, early 20s, lean build, dark streetwear with glowing circuit seam details, dark tech shades covering eyes, earphones in, shades glowing electric blue, thin precise glowing circuit patterns across clothing, floating holographic system maps surrounding him, sound wave lines fading around his head, intense focused expression. |
| `KAT` | Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely. |
| `BOLT` | Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side. |
| `KING` | Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still. |
| `GLITCH` | Slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression. |
| `BYTEWITCH` | Stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression. |
| `NULL` | Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame. |
| `PRYCE` | Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression. |
| `VOSS` | Young man, mid-20s, lanky, rumpled pale grey Grid Watch uniform jacket, holding two paper coffee cups, tired earnest expression. |
| `TOMOS` | Big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it. |
| `OFFICER` | Grid Watch officer in pale grey angular armour with a smooth helmet visor, carrying a flat handheld scanner emitting a soft blue pulse. |
| `WORKSHOP` | Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow, no screens, no neon. |
| `SPRAWL` | The Sprawl district at night, low rooftops, washing lines, hand-painted shop signs, dimmer and more human than the city core, faint pale-blue Grid lines along walls and cables. |
| `UNDERCROFT` | Old tunnels turned into a server room, cables hanging like roots from the ceiling, cold blue light, hot dust and ozone, wall of dark screens. |
| `GRIDWATCH` | Cold glass-walled analysis room at night, cold blue screens, one warm desk lamp. |

**NEW in Episode 2 (v0.1, need Lyndz's approval before locking):** `PRYCE`, `VOSS`, `TOMOS`, `OFFICER`. Generate a character sheet for Pryce first, because she appears in 4 scenes.

---

## SCENE 1 — THE FILE
### INT. Grid Watch — Analysis Room — Night

---

### S1-01 | EST | 16:9 | 4s
**Beat:** Pryce and Voss in the cold room; the warm lamp is the only warm thing.  
**Motion:** slow push in across the room toward the desk lamp
```
Anime establishing shot. Cold glass-walled analysis room at night, cold blue screens, one warm desk lamp. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression, at a desk under the lamp, a big wall screen ahead of her. Young man, mid-20s, lanky, rumpled pale grey Grid Watch uniform jacket, holding two paper coffee cups, tired earnest expression, small in the doorway. Cold blue vs one warm lamp. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S1-02 | CU | 9:16 | 3s
**Beat:** Pryce watches the junction fix again and again.  
**Motion:** slow push-in on her eyes; screen light flickers on her face
```
Anime close-up portrait. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression, lit by cold blue screen light, tired but sharp, eyes tracking something. Faint reflection of a frozen city junction in her eyes. Cold blue and dark tones. Studio Trigger close-up aesthetic.
--ar 9:16 --style anime
```

### S1-03 | INSERT | 16:9 | 3s
**Beat:** The frozen frame where the lights come back.  
**Motion:** static, tiny scan-line flicker
```
Anime screen insert. A wall screen showing a frozen cyberpunk street junction at the exact moment the lights return, traffic lights flickering green, empty gap beside the junction where a person might stand. Cold blue, grainy video-playback look. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S1-04 | INSERT | 16:9 | 4s
**Beat:** Ninety days of anomalies filtered down to one ring of nothing.  
**Motion:** slow zoom into the red ring
```
Anime map insert. A glowing city map covered in small red flecks, filtered to a single perfectly round blank circle in one outer district, drawn with a red marker line. Cold blue map, one red circle. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S1-05 | TITLE | 16:9 | 3s
**Beat:** Title card.  
**Motion:** static with glitch flicker; red line pulses
```
Anime title card design. Dark black background with faint glitching city grid lines. Clean white sans-serif font: 'GRID WATCH — INCIDENT FILE 0001', second line 'OPERATOR: NONE', third line 'LOCATION OF INTEREST: THE SPRAWL' in warning red. Glitch distortion on the text edges. Minimal, cinematic, anime title aesthetic.
--ar 16:9 --style anime
```

## SCENE 2 — THE ROUND WINDOW
### INT. Make It Work — Storage Room — Dawn

---

### S2-01 | MS | 16:9 | 4s
**Beat:** Lydrix wakes after nine hours. He sleeps in his shades.  
**Motion:** slow push-in; dust motes drift in the light
```
Anime medium shot, small attic storage room at dawn, slanted ceiling, neatly labelled boxes in perfect rows, a narrow cot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, lying on the cot with eyes just opening, one earphone pulled out and resting on the pillow. Anime, crisp line art, cinematic, soft light. Warm dawn light, quiet stillness.
--ar 16:9 --style anime
```

### S2-02 | POV | 16:9 | 4s
**Beat:** Through the round window: the Sprawl at dawn, Grid like frost.  
**Motion:** slow drift forward to the glass
```
Anime POV through a small round warped window. Low Sprawl rooftops, washing lines, dawn light, and across every wall and cable faint pale-blue Grid lines like frost. Quiet, hopeful, cold blue meeting warm pink dawn. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S2-03 | HERO | 16:9 | 5s
**Beat:** Tech-sense: the Grid bends around the workshop's dark hole.  
**Motion:** slow pull-back reveals the perfectly round gap
```
Anime tech-sense view, millions of pale-blue data threads flowing toward the city core, every thread bending around one small perfectly round dark circle in the centre of the frame, a calm hole of silence in a sea of light. One distant thread on the edge pulses a different colour. Ethereal, vast, beautiful. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S2-04 | ECU | 16:9 | 3s
**Beat:** The four-second tell.  
**Motion:** locked; a pulse travels the thread every four seconds
```
Anime extreme close-up of a single thin glowing data thread in a field of calm blue threads, one bright pulse travelling along it, slightly too bright and slightly off rhythm, tiny wrong-coloured shimmer. Dark blue background. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S2-05 | MS | 16:9 | 4s
**Beat:** Bolt delivers tea (two sugars; he removed one).  
**Motion:** tracks Bolt as he wobbles in
```
Anime medium shot, attic room. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, backing in through the door, balancing a tray with one steaming mug and a folded paper napkin, big eyes guilty and proud. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, sitting up on the cot reaching for the mug. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S2-06 | INSERT | 1:1 | 3s
**Beat:** He labels the window: 4s. EAST. WRONG.  
**Motion:** static; a hand presses the label onto the window frame
```
Anime insert close-up. A small white paper label with hand-written black marker text '4s. EAST. WRONG.' being pressed onto a wooden window frame by a hand in a black sleeve. Warm dawn light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

## SCENE 3 — THE QUIET PLAN
### INT. Make It Work — Main Workshop — Morning

---

### S3-01 | EST | 16:9 | 4s
**Beat:** Sunlit workshop; the half-finished lamp still glowing at the neck.  
**Motion:** slow tilt across the room; coloured light shapes slide over the floor
```
Anime establishing interior. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow, no screens, no neon. Morning sunlight through glass pieces throws coloured shapes across the floor. A half-finished hand-blown glass lamp on the bench, its neck still glowing orange from the kiln. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S3-02 | MS | 16:9 | 5s
**Beat:** Kat tears the bench apart; Lydrix names where the cutter is.  
**Motion:** handheld energy, then settles on Lydrix on the stairs
```
Anime medium shot in a cluttered workshop. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, tearing open drawers and tins looking for something, tools flying. On the wooden staircase behind her, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, descending calmly, not breaking stride. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S3-03 | INSERT | 1:1 | 2.5s
**Beat:** The glass cutter behind the red paint tin.  
**Motion:** static, tiny push in
```
Anime insert close-up. A small glass cutter with a blue handle resting on a wooden shelf behind a red paint tin, neatly where it was put. Warm workshop light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S3-04 | MS | 16:9 | 6s
**Beat:** Kat promises the lamp by noon; Kat decides to make a plan.  
**Motion:** slow orbit; warm, soft, slow
```
Anime medium two-shot at a workbench. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, holding a half-made glass lamp up to the light, determined smile. Beside her, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, standing stiffly with arms folded, looking at the lamp not at her. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S3-05 | INSERT | 1:1 | 3s
**Beat:** The plan on a brown paper bag: 1. back route 2. earphones 3. two taps.  
**Motion:** static; pencil line draws itself
```
Anime insert close-up. A brown paper bag with a hand-drawn numbered list in pencil: '1. back route' '2. earphones stay in' '3. two taps = we go', with a tiny pencil sketch of a shoulder and two fingers. Warm workshop light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S3-06 | CU | 16:9 | 3s
**Beat:** The double tap: two taps on the shoulder.  
**Motion:** locked; two small taps then hold
```
Anime close-up of, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely's hand with paint-stained fingers tapping twice on the shoulder of a black hoodie. Warm amber workshop light. Gentle, deliberate. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 4 — THE MARKET
### EXT. The Sprawl — Market Day — Late Morning

---

### S4-01 | EST | 16:9 | 5s
**Beat:** Sprawl market: colour, noise, life; small Grid screens look out of place.  
**Motion:** lateral tracking through hanging paper lanterns
```
Anime establishing shot, a busy outdoor street market in a low cyberpunk district at late morning. Hand-painted stall signs, strings of paper lanterns, chalkboard prices, a soup stall, a bicycle-bell stall. Small glassy Grid screens on lamp posts look out of place against the painted stalls. Warm and lively. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S4-02 | MS | 16:9 | 4s
**Beat:** Lydrix carries the lamp box, Bolt leads on a clear route.  
**Motion:** follow cam behind the stalls; gentle sway
```
Anime medium shot behind the stalls at a market. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, carrying a cardboard box, shoulders just a little lower than before. Ahead of him, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, trundling on a clear path. Colourful stall backs and lanterns. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

### S4-03 | POV | 16:9 | 4s
**Beat:** Photographic memory: he maps every alley, awning and corner.  
**Motion:** drift forward; white lines draw themselves over the market
```
Anime tech-sense POV over a market. Thin white map lines draw themselves over stalls, awnings, alleys, fences and corners, each snapping into place like a floor plan. Crowd signals shimmer like weather. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S4-04 | LS | 16:9 | 4s
**Beat:** Grid Watch officers begin a sweep.  
**Motion:** slow push-in; cold blue pulse sweeps the stalls
```
Anime long shot, market square. Grid Watch officer in pale grey angular armour with a smooth helmet visor, carrying a flat handheld scanner emitting a soft blue pulse. Two of them entering the far end of the market, scanners sweeping soft blue pulses across stalls. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression, walking calmly behind them. The crowd goes still and polite. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S4-05 | INSERT | 16:9 | 3s
**Beat:** The scanner shows a perfect empty circle: not a blank, a hole.  
**Motion:** locked; a perfect empty circle sits dead centre
```
Anime insert. A handheld scanner display showing a map of a market, covered in small green dots for registered devices, with a perfectly round empty circle in the centre where there is nothing at all. Cold blue UI. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S4-06 | CU | 9:16 | 3s
**Beat:** Pryce: 'There you are.'  
**Motion:** slow push-in; eyes move
```
Anime close-up portrait. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression, looking up from a scanner, eyes narrowing as they find something across a crowded market. Cold blue light on one side, warm market light on the other. Studio Trigger close-up aesthetic.
--ar 9:16 --style anime
```

### S4-07 | MS | 16:9 | 6s
**Beat:** Kat blocks Pryce with a lamp: 'Buy a lamp or move along.'  
**Motion:** slow push-in; Kat is a wall
```
Anime medium shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, standing in a narrow alley between stalls holding a small crooked glass lamp, hand on hip, steady gaze. Facing her, woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression, with a notebook, calm and polite. Warm lantern light behind Kat, cold blue behind Pryce. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S4-08 | MS | 16:9 | 4s
**Beat:** Lydrix behind a canvas awning, breathing carefully.  
**Motion:** locked, handheld breath
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, standing behind a striped canvas awning with a cardboard box, eyes hidden, breathing in and out slowly. Colourful awning light across his face. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

## SCENE 5 — THE NOISE TEST
### INT. The Undercroft — Data Room — Day

---

### S5-01 | EST | 16:9 | 4s
**Beat:** The Static gathered in the data room.  
**Motion:** slow push in, cold and heavy
```
Anime establishing shot. Old tunnels turned into a server room, cables hanging like roots from the ceiling, cold blue light, hot dust and ozone, wall of dark screens. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, standing perfectly still at the centre. Slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, upside down on a chair, boots in the air. Stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, leaning on a rack. Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame, at the edge, barely visible. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S5-02 | MS | 16:9 | 4s
**Beat:** Glitch pitches the noise test, grinning.  
**Motion:** quick whip-pans and pops
```
Anime medium shot. Slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, flipping upright and tapping a glowing map, wide manic grin, pink and green static pops around the gloves. Dark data room behind. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S5-03 | INSERT | 16:9 | 3s
**Beat:** The ring on the map: the Sprawl.  
**Motion:** slow zoom on the ring
```
Anime map insert. A glowing city map with one district ringed in white, a perfectly round gap of nothing inside it. Cold blue, pink static at the edges. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S5-04 | CU | 9:16 | 4s
**Beat:** Static King: 'Do not harm anyone. Frighten them.'  
**Motion:** creeping push-in; no blink
```
Anime close-up portrait. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, calm, finally speaking, the one cold blue eye in the visor. Underground blue light on his face. Black, silver and cold blue. Studio Trigger villain aesthetic.
--ar 9:16 --style anime
```

### S5-05 | MS | 16:9 | 4s
**Beat:** Null shows the shape of the gap.  
**Motion:** slow zoom on Null's raised hand
```
Anime medium shot. Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame, raising one hand in a dark room, a map of a city district appearing on the screen with a perfectly round gap in its centre. All glow near him is dim. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

## SCENE 6 — FOUR THOUSAND LIES
### INT. Make It Work — Workshop / Night

---

### S6-01 | MS | 16:9 | 4s
**Beat:** Kat asleep in her chair, Bolt running a diagnostic.  
**Motion:** slow push-in; warm lamp glow
```
Anime medium shot. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow, no screens, no neon. Night. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, asleep in the worn armchair, a screwdriver still in her hand. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, sitting beside her, eyes softly glowing. A finished glass lamp on the bench giving warm light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S6-02 | HERO | 16:9 | 5s
**Beat:** Tech-sense: four thousand fake alerts bloom.  
**Motion:** the web explodes outward; sharp cuts
```
Anime tech-sense view. A calm web of pale-blue light threads suddenly explodes, every thread forking, every node doubling, four thousand red alert icons blooming like fireworks, gas leak, fire, lockdown, evacuate, all in perfect red. The loudest thing imaginable. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S6-03 | WIDE | 16:9 | 5s
**Beat:** The Sprawl in panic: screens say GAS LEAK — EVACUATE.  
**Motion:** handheld, fast; screens flash
```
Anime wide shot of a night street in a low cyberpunk district. Lamp-post screens flashing red 'GAS LEAK — EVACUATE NOW', people in half-dressed panic pouring out of doors, a child crying on a father's shoulders, a man carrying a cat in a laundry basket, siren light on wet streets. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S6-04 | MS | 16:9 | 6s
**Beat:** Kat and Lydrix: 'You don't get to vanish just because it's hard.'  
**Motion:** slow push-in; handheld breath
```
Anime medium two-shot in a warm workshop at night. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, standing at a workbench with his hands pressed flat to hide the shaking, head slightly bowed. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, standing close in front of him, calm and steady, not touching. Red light from outside the window on the wall behind. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S6-05 | CU | 9:16 | 4s
**Beat:** Kat: 'So tell me what you need.'  
**Motion:** slow push-in; warm light on her face
```
Anime close-up portrait. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, face to face, eyes firm and caring, a smudge of paint on her cheek, warm amber light, a tiny hint of red from outside on one side. Studio Ghibli warmth meets Studio Trigger close-up.
--ar 9:16 --style anime
```

## SCENE 7 — FOUR MINUTES
### INT. Make It Work — Workshop — Continuous

---

### S7-01 | MS | 16:9 | 4s
**Beat:** Kat pulls parts as Lydrix calls them out.  
**Motion:** fast, joyful, handheld
```
Anime medium shot, workshop. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, pulling parts out of a biscuit tin and a drawer, laughing, hair coming loose. In the background, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, pointing without looking, calling out where each thing is. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S7-02 | INSERT | 1:1 | 3s
**Beat:** Copper coil, capacitor, a clock dial.  
**Motion:** static; little parts catch the light
```
Anime insert close-up. A copper coil wrapped in a red cloth, a small capacitor, a cracked clock dial and a glass bead laid on a workbench in warm light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S7-03 | INSERT | 1:1 | 3s
**Beat:** The finished hand-built radio.  
**Motion:** slow turn of the handset
```
Anime insert close-up. A hand-built analog radio handset made from an old headset, a glass bead, a cracked clock dial and scrap wire, with a tiny hand-painted lightning bolt on the side. Warm workshop light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S7-04 | CU | 1:1 | 3s
**Beat:** Bolt: 'Loud. And. Clear. Over.'  
**Motion:** static; tiny crackle pulse
```
Anime extreme close-up of, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side's large round expressive optical eyes, wide with delighted surprise, tiny crackle of static in the lenses. Warm amber workshop reflection. Charming comedy beat. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S7-05 | INSERT | 1:1 | 3s
**Beat:** Kat's brass kitchen timer set to ten.  
**Motion:** static; the bell trembles
```
Anime insert close-up. A brass wind-up kitchen timer with a bell on top, dial set to ten minutes, sitting on a wooden bench. Warm workshop light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

## SCENE 8 — HYPERFOCUS
### INT. Make It Work — Storage Room — Night

---

### S8-01 | MS | 16:9 | 4s
**Beat:** Lydrix at the round window; Kat behind him with the timer.  
**Motion:** slow push in
```
Anime medium shot, attic room at night. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, seated at a small round window, eyes closed behind his shades, a hand-made radio handset in his lap. Behind him, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, sitting cross-legged on the floor with a brass timer in her lap, eyes on him. Warm lamp, a hint of red from outside. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S8-02 | CU | 9:16 | 3s
**Beat:** The shades ignite blue: not a blast, a listening.  
**Motion:** blue ignites in the lenses
```
Anime close-up portrait. Young male technopath, early 20s, lean build, dark streetwear with glowing circuit seam details, dark tech shades covering eyes, earphones in, shades glowing electric blue, thin precise glowing circuit patterns across clothing, floating holographic system maps surrounding him, sound wave lines fading around his head, intense focused expression. Face lit softly by blue glow reflected in the lenses, thin precise circuit lines tracing across the collar. Calm, controlled focus, not an explosion. Cool blue and dark tones. Studio Trigger anime close-up aesthetic.
--ar 9:16 --style anime
```

### S8-03 | HERO | 16:9 | 6s
**Beat:** Hyperfocus: four thousand lights, one hidden pattern.  
**Motion:** slow drift; the lights rain past
```
Anime tech-sense hero view. Four thousand glittering points of light drifting like rain, each an identical echo, and beneath them a faint repeating beat spreading out as concentric rings every four seconds. Calm, vast, clean, hypnotic. Blue and white. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

## SCENE 9 — THE REAL ALERT
### EXT. The Sprawl / INT. Transit Hub 9 — Night

---

### S9-01 | WIDE | 16:9 | 4s
**Beat:** Bolt runs through the panic.  
**Motion:** fast tracking; Bolt small against the crowd
```
Anime wide action shot. The Sprawl district at night, low rooftops, washing lines, hand-painted shop signs, dimmer and more human than the city core, faint pale-blue Grid lines along walls and cables. A panicking crowd, red alert screens everywhere, and through the middle of it small and silver, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, running with wobbling steps, satchel bouncing. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-02 | MS | 16:9 | 5s
**Beat:** Ghost Bolts: thirty perfect copies on every camera.  
**Motion:** slow push-in on the wall of feeds
```
Anime medium shot of a wall of surveillance monitors, each showing a perfect identical silver delivery robot with a lightning bolt on its chest running in a different direction, thirty perfect copies. Pink and green static noise at the edges. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-03 | MS | 16:9 | 4s
**Beat:** Glitch on a rooftop, laughing.  
**Motion:** handheld, shaky with laughter
```
Anime medium shot. Slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, on a dark rooftop gripping the railing, doubled over laughing, ghost copies of himself flickering around him, a night city of red alerts behind. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-04 | CU | 1:1 | 3s
**Beat:** Bolt sees his own wobble in a shop window.  
**Motion:** static; subtle wobble
```
Anime close-up. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, looking at his own reflection in a shop window, his left side visibly tilted a little, big eyes quietly pleased. Neon shop light on the glass. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 1:1 --style anime
```

### S9-05 | AER | 16:9 | 4s
**Beat:** Drones lock on the ghost Bolts and crash into each other.  
**Motion:** crash-zoom, pink static bursts
```
Anime aerial shot of a night street. Three pale grey surveillance drones diving at different silver ghost images and colliding in mid-air, bursts of pink static. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-06 | EST | 16:9 | 4s
**Beat:** Transit Hub 9: shutters sealed, seven people trapped.  
**Motion:** slow push in; red lockdown lights pulse
```
Anime interior establishing shot. A concrete transit concourse sealed by heavy steel shutters, red lockdown lights, seven people trapped: a family, an old man, two Grid Watch officers and woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression, with one hand flat on the shutter. Tense, claustrophobic. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-07 | MS | 1:1 | 3s
**Beat:** Bolt unscrews the mechanical plate and turns the lever.  
**Motion:** static; tiny tool turns four times
```
Anime medium close shot. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, using a small tool from his satchel to open a metal plate beside a steel shutter and turn a manual lever, concentrating. Red emergency light. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 1:1 --style anime
```

### S9-08 | WIDE | 16:9 | 5s
**Beat:** The shutters rise; people stumble out.  
**Motion:** shutters rise; night air floods in
```
Anime wide shot. Steel shutters grinding upward, cool blue night air flooding a transit concourse, people stumbling out gasping, crying and laughing, an old man squeezing, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side's wrist. Emotional relief. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-09 | CU | 9:16 | 4s
**Beat:** Pryce: 'Who's in your ear?'  
**Motion:** slow push-in
```
Anime close-up portrait. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression, crouched in front of a small robot, looking at a radio handset glinting in a satchel, serious and thoughtful, red light fading to cool blue. Studio Trigger close-up aesthetic.
--ar 9:16 --style anime
```

## SCENE 10 — THE QUIET
### INT. Make It Work — Storage Room — Night

---

### S10-01 | CU | 9:16 | 3s
**Beat:** Lydrix at nine minutes forty.  
**Motion:** slow push-in; glow flickers harder at the edges
```
Anime close-up portrait. Young male technopath, early 20s, lean build, dark streetwear with glowing circuit seam details, dark tech shades covering eyes, earphones in, shades glowing electric blue, thin precise glowing circuit patterns across clothing, floating holographic system maps surrounding him, sound wave lines fading around his head, intense focused expression. Shades blazing brighter, circuit lines flickering harder at the edges, jaw tight, strain showing. Cool blue and dark tones. Studio Trigger close-up aesthetic.
--ar 9:16 --style anime
```

### S10-02 | HERO | 16:9 | 5s
**Beat:** He answers the tell with a counter-beat.  
**Motion:** two bells ring against each other
```
Anime abstract tech-sense hero shot. Two glowing circular wave rings, one blue and one red, ringing offset by half a beat and cancelling each other into perfect stillness in a field of light. Elegant, musical. Blue and white. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S10-03 | WIDE | 16:9 | 5s
**Beat:** Four thousand lies wink out in a ripple.  
**Motion:** ripple outward from centre
```
Anime wide tech-sense shot. Four thousand red alert icons winking out one after another in an expanding ripple across a night city, leaving calm blue Grid lines behind. Fireworks without flame. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S10-04 | CU | 9:16 | 3s
**Beat:** Glitch: 'Oh. He's GOOD.'  
**Motion:** snap zoom
```
Anime close-up portrait. Slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, on a rooftop, grin gone slack, eyes wide in delighted shock, pink static flickering and dying around his gloves. Studio Trigger close-up aesthetic.
--ar 9:16 --style anime
```

### S10-05 | INSERT | 1:1 | 2.5s
**Beat:** The brass timer rings.  
**Motion:** bell shakes
```
Anime insert close-up. A brass wind-up kitchen timer with its bell blurred from ringing, motion lines, warm workshop light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S10-06 | MS | 16:9 | 5s
**Beat:** Kat kneels, taps twice, takes his hands.  
**Motion:** slow, quiet push-in
```
Anime medium shot in a warm attic room at night. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, kneeling in front of, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, sitting rigid at a round window with blue lit lenses, she tapping his shoulder twice then taking both his hands, calm and steady. Warm lamp, soft blue light on her face. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S10-07 | CU | 9:16 | 4s
**Beat:** The blue fades and he mumbles: under your grey hoodie.  
**Motion:** glow fades; head tips forward
```
Anime close-up portrait. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, the blue light fading from his sunglasses, face softening, exhausted, head tipping forward. Warm amber light returning. Anime, crisp line art, cinematic, soft light.
--ar 9:16 --style anime
```

## SCENE 11 — BLANKETS
### INT. Make It Work — Workshop — Late Night

---

### S11-01 | MS | 16:9 | 5s
**Beat:** Bolt tucks the blanket around Kat.  
**Motion:** slow push-in; very soft
```
Anime medium shot. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow, no screens, no neon. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, asleep in the worn armchair. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, tucking a folded blanket tight around her shoulders and smoothing the corner twice, eyes full of care. A small glass lamp glowing beside them. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-02 | MS | 16:9 | 5s
**Beat:** Bolt covers Lydrix with the labelled spare blanket.  
**Motion:** slow tilt down to the blanket
```
Anime medium shot in a small attic. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, asleep on a narrow cot with sunglasses still on, a hand-made radio handset in his hand. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, spreading a second blanket over him and straightening the edge. A small label 'BLANKET — BOX 4' on a shelf. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-03 | LS | 16:9 | 4s
**Beat:** The little lamp glowing.  
**Motion:** slow pull-back from the window
```
Anime long shot of a quiet street at night, the warm lit window of a hand-painted workshop with a small glass lamp glowing inside, every nearby Grid screen calm and blue. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 12 — TWO TAGS
### INT. Grid Watch / The Undercroft / EXT. Make It Work

---

### S12-01 | MS | 16:9 | 5s
**Beat:** Pryce and the silhouette: 'Bring me everything.'  
**Motion:** locked, cold
```
Anime medium shot in a bare glass office at night. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, pale grey Grid Watch uniform jacket with sleeves pushed up, notebook in one hand, calm composed expression, standing in front of a tall window, hands at her sides, the tall silhouette of a figure facing away high above in a lit tower window. Cold blue light. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-02 | LS | 16:9 | 4s
**Beat:** The silhouette lifts a hand.  
**Motion:** slow zoom; the Grid brightens
```
Anime long shot of a dark city tower with a single lit window, a silhouette with its hands behind its back facing the city, the Grid lines on the glass glowing a little brighter. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-03 | MS | 16:9 | 4s
**Beat:** Static King watches the collapse in slow motion.  
**Motion:** creeping push-in
```
Anime medium shot. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, alone in a dark room in front of a screen replaying four thousand red alerts winking out one by one. Cold blue light on his coat. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-04 | MS | 16:9 | 4s
**Beat:** Null shows the ring, smaller now.  
**Motion:** slow push-in on the smaller ring
```
Anime medium shot. Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame, raising a hand, a city map on the screen with a perfectly round ring of nothing at its centre. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, half in shadow turning to look. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-05 | LS | 16:9 | 5s
**Beat:** Null walks the street; screens die behind him.  
**Motion:** slow track; every screen dies as he passes
```
Anime long shot of a quiet street at night. Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame, walking down the middle of the road, every lamp-post screen going dark as he passes. At the end of the street a warm lit workshop window with a hand-painted sign. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-06 | ECU | 1:1 | 4s
**Beat:** Null's hand stops at the golden light.  
**Motion:** locked; light touches his fingertips
```
Anime extreme close-up. A gloved hand with spread fingers held out at the edge of a narrow line of warm golden window light, the fingertips just touching the light, no glow anywhere else. Dark night, single warm golden light. Moody, quiet. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S12-07 | FINAL | 16:9 | 4s
**Beat:** Final image: the lamp still glowing in the window.  
**Motion:** slow pull-back; fade to black
```
Anime final shot. A hand-painted workshop window at night with a small glass lamp glowing steadily inside, behind it the soft silhouette of a robot and a woman sleeping, outside the dark empty street. Warm amber vs the cold blue city. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

---

**Total:** 69 shots, 276 seconds of raw clip time.

*WelshDog x Claude — Hyperfocus Mode Series*
