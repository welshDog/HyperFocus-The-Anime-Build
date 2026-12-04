# Hyperfocus Mode — Episode 3 Shot List and Image Prompt Map
## "Dead Zone"

**Status:** Draft 1.0 — pairs with `story/episode_03_draft.md`. Nothing here overwrites Episode 1 or 2 files.
**Shots:** 73 · **Estimated runtime:** about 5.2 min · Same conventions as `art/episode_02_shot_prompts.md`.

**Each shot has:** type · aspect · duration · camera/motion note · what the beat is · a ready-to-paste prompt.
Character and setting anchors are pasted verbatim (from `art/character_consistency_pack.md`, the working wording in `production/generate_priority_shots.py`, and the Episode 2 list).

---

## Before you generate

- **Billing is still blocked on the Google project** (403 as of 4 Dec). Test model IDs first.
- **No Hyperfocus glow in this episode.** In a Dead Zone Lydrix can't use it, so every Lydrix shot uses the calm clean-room wording. Don't add "technopath", "cyberpunk", "glitch" or glow words near him.
- **Two palettes:** the Dead Zone and depot are **warm dusty amber and rust**, and Tram 4's bulb is **warm gold** (never Grid blue). The Static, ByteWitch's puppets and the Nexus floor are **cold blue and violet**. The colour tells you who is in control.
- **Make It Work stays warm and screen-free** (S2, S11).
- **New in Episode 3 (v0.1, need Lyndz's approval before locking):** `WREN`, `PRYCE_CASUAL`, `DEPOT`, `DEADZONE`, `TRAM4`, `NEXUSCREW`. Generate **Wren's character sheet first**: she is in 5 scenes, and her face must stay consistent.
- **Tram chase (S10):** the biggest action beat so far, built from few strong shots. Generate the aerial once, and cut the others together with the motion notes.
- **The depot whispers (S1-02, S5-05, S9-02):** picture needs only Wren's hand and a soft glow. The whispers are a **sound** job.
- **Aspect:** `9:16` portrait CUs and `1:1` inserts as before. Save every file by its exact shot ID.

## Character and setting anchors (verbatim, used in every prompt below)

| Token | Anchor |
|---|---|
| `LYDRIX` | Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones. |
| `KAT` | Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely. |
| `BOLT` | Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side. |
| `KING` | Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still. |
| `GLITCH` | Slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression. |
| `BYTEWITCH` | Stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression. |
| `NULL` | Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame. |
| `TOMOS` | Big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it. |
| `WORKSHOP` | Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow, no screens, no neon. |
| `UNDERCROFT` | Old tunnels turned into a server room, cables hanging like roots from the ceiling, cold blue light, hot dust and ozone, wall of dark screens. |
| `WREN` | Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression. |
| `PRYCE_CASUAL` | Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression. |
| `DEPOT` | Vast abandoned tram depot at dusk, rows of old grey trams on rusted rails, dusty windows, long shafts of orange light through high dirty windows, dust floating in the air, small neat collections of wire and glass on every surface, no screens, no glow. |
| `DEADZONE` | Flat grey wasteland at the edge of a city, broken fence, dry weeds, cracked road, dead lamp posts with dark blank screens, no glow, no Grid lines, quiet and empty. |
| `TRAM4` | Very old ugly tram, peeling paint, black dusty windows, a single warm gold filament bulb glowing in the cab. |
| `NEXUSCREW` | Nexus Corp worker in an orange jacket drilling a small glowing pale-blue node into a lamp post. |

---

## SCENE 1 — THE LISTENER
### INT. Tram Depot 4 — Dead Zone — Dusk

---

### S1-01 | EST | 16:9 | 5s
**Beat:** The quietest place in the series: Depot 4.  
**Motion:** slow push in along the rails; dust drifts through the light
```
Anime establishing shot. Vast abandoned tram depot at dusk, rows of old grey trams on rusted rails, dusty windows, long shafts of orange light through high dirty windows, dust floating in the air, small neat collections of wire and glass on every surface, no screens, no glow. Quiet, still, beautiful. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S1-02 | CU | 9:16 | 4s
**Beat:** Wren listens to a lamp: 'Two more minutes. Then you can sleep.'  
**Motion:** slow push-in; the bulb flickers once
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, cross-legged with one gloved hand flat on the base of an old brass lamp, eyes half closed, listening, the lamp's dim bulb brightening by one flicker, a small gentle smile. Warm dusty amber light. Studio Ghibli warmth.
--ar 9:16 --style anime
```

### S1-03 | MS | 16:9 | 4s
**Beat:** Through a crack in the door: a Nexus crew installs a new Grid node.  
**Motion:** locked; the blue light creeps across the dust
```
Anime medium shot through a crack in a depot door. Nexus Corp worker in an orange jacket drilling a small glowing pale-blue node into a lamp post. Beyond them a lamp post at the edge of a grey lot, pale-blue light spreading in a circle on the ground where the dust shivers. Cold blue against the warm orange of the depot. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S1-04 | MS | 16:9 | 4s
**Beat:** Wren backs away; every old machine stirs.  
**Motion:** handheld; whispers swell
```
Anime medium shot inside a depot. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, backing away from the door with palms over her ears, panicked, her coat sleeve flickering faintly where the blue light touches it, old machines around her glowing faintly as if waking. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S1-05 | TITLE | 16:9 | 3s
**Beat:** Title card.  
**Motion:** static with glitch flicker; red line pulses
```
Anime title card design. Dark black background with faint glitching city grid lines. Clean white sans-serif font: 'NEXUS CORP — GRID EXPANSION: PHASE 2', second line 'DEAD ZONES REMAINING IN THE SPRAWL: 3', third line 'DEAD ZONES AFTER FRIDAY: 0' in warning red. Glitch distortion on the text edges. Minimal, cinematic, anime title aesthetic.
--ar 16:9 --style anime
```

## SCENE 2 — FORTY-ONE POUNDS AND A TRAM
### INT. Make It Work — Main Workshop — Morning

---

### S2-01 | MS | 16:9 | 4s
**Beat:** Tomos hands Kat the envelope.  
**Motion:** slow push-in; warm, soft
```
Anime medium shot in a warm workshop. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow, no screens, no neon. Big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it, leaning in the doorway holding a battered paper envelope, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, crawling out from under the bench to take it. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S2-02 | INSERT | 1:1 | 3s
**Beat:** The letter on the back of a tram ticket.  
**Motion:** static; ink looks wet
```
Anime insert close-up. A crumpled paper tram ticket with careful handwriting on the back reading 'I have forty-one pounds and a tram. — W.' Warm workshop light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S2-03 | MS | 16:9 | 5s
**Beat:** Kat reads the letter aloud, grinning; Lydrix on the stairs.  
**Motion:** slow orbit
```
Anime medium shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, holding up a crumpled paper tram ticket, grinning. On the bottom stair behind her, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, holding a label maker, very still. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber light, no screens, no neon. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S2-04 | INSERT | 1:1 | 3s
**Beat:** The printed side: TRAM DEPOT 4. SPRAWL LINE. 14 YEARS CLOSED.  
**Motion:** static; tiny push in
```
Anime insert close-up. The printed front of an old paper tram ticket reading 'TRAM DEPOT 4. SPRAWL LINE.' with a faded stamp 'CLOSED', old dusty paper, a hand in a black sleeve holding it. Warm light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S2-05 | CU | 9:16 | 4s
**Beat:** Lydrix: 'It could be bait.'  
**Motion:** slow push-in
```
Anime close-up portrait. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, holding a paper ticket, expression guarded and thoughtful, eyes hidden, jaw slightly tight. Warm workshop light on one side. Anime, crisp line art, cinematic, soft light.
--ar 9:16 --style anime
```

### S2-06 | MS | 16:9 | 6s
**Beat:** Kat: 'It's not just mine either. You live upstairs, mate.'  
**Motion:** slow, quiet push-in; Bolt small in the corner
```
Anime medium shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, standing facing, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, across a workbench, steady and caring, no smirk. In the corner, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, very small and quiet, eyes lowered. A small glass lamp lit on the shelf. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 3 — THE CARD
### EXT. The Sprawl — Market — Later

---

### S3-01 | EST | 16:9 | 4s
**Beat:** A quieter market, no scanners today.  
**Motion:** slow lateral track
```
Anime establishing shot. A calm outdoor street market in a low cyberpunk district, strings of paper lanterns, fewer people, no officers, soft afternoon light. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S3-02 | MS | 16:9 | 5s
**Beat:** Pryce in plain clothes at Tomos's stall.  
**Motion:** locked; slow push-in
```
Anime medium shot. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression, standing at a stall counter facing, big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it, who has his arms folded, cheerful and immovable. Lanterns behind them. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S3-03 | INSERT | 1:1 | 3s
**Beat:** Her card: 'If anyone wants to talk without a list.'  
**Motion:** static; a hand slides the card forward
```
Anime insert close-up. A plain white card on a wooden stall counter, printed 'R. PRYCE. If anyone wants to talk without a list.' with no logo, a hand just withdrawing. Warm market light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S3-04 | CU | 9:16 | 3s
**Beat:** Tomos: 'I'll mention it to the weather.'  
**Motion:** slow push-in
```
Anime close-up portrait. Big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it, with a kind, knowing half-smile, eyes on a small card on the counter. Warm lantern light. Studio Ghibli warmth.
--ar 9:16 --style anime
```

## SCENE 4 — THE EDGE OF THE GRID
### EXT. The Sprawl — Edge — Afternoon

---

### S4-01 | LS | 16:9 | 5s
**Beat:** Lydrix, Kat and Bolt walk the cracked road.  
**Motion:** slow pull-back; three small figures
```
Anime long shot. Flat grey wasteland at the edge of a city, broken fence, dry weeds, cracked road, dead lamp posts with dark blank screens, no glow, no Grid lines, quiet and empty. Three small figures walking side by side along the cracked road: a young man in a black hoodie, a young woman in blue overalls, and a small silver robot, the last Grid-lit lamp posts behind them dimming. Wide, lonely, hopeful. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

### S4-02 | WIDE | 16:9 | 4s
**Beat:** The sign: DEAD ZONE 4 — NO SERVICE.  
**Motion:** static, then slow push in
```
Anime wide shot. A broken wire fence with a hand-painted sign reading 'DEAD ZONE 4 — NO SERVICE', dry weeds, a flat grey plain beyond, a long road. Quiet, still. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

### S4-03 | POV | 16:9 | 5s
**Beat:** The Grid threads dim until they are gone.  
**Motion:** the threads fade as the camera steps through
```
Anime tech-sense POV. Thousands of shimmering pale-blue data threads filling the frame, then fading thread by thread to plain grey ground and dry weeds, until nothing remains. No glow, empty and quiet. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S4-04 | CU | 9:16 | 4s
**Beat:** Lydrix stops: no signal. His hand at his earphones.  
**Motion:** slow push-in; breathing
```
Anime close-up portrait. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, frozen mid-step, one hand at his earphones, a thin tight breath, eyes hidden, a flat grey sky behind him. Anime, crisp line art, cinematic, soft light.
--ar 9:16 --style anime
```

### S4-05 | MS | 16:9 | 5s
**Beat:** Kat: 'You can't hear it, can you?'  
**Motion:** slow push-in; Kat waits
```
Anime medium shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, stepping back toward, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, on a cracked road, reading his face, patient, hand open at her side. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, small in the background. Flat grey light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S4-06 | CU | 9:16 | 4s
**Beat:** 'The map isn't the Grid. It's mine.'  
**Motion:** slow push-in
```
Anime close-up portrait. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, closing his eyes behind his sunglasses, then opening them, steadier, a calm and resolved expression, grey light on his face. Anime, crisp line art, cinematic, soft light.
--ar 9:16 --style anime
```

## SCENE 5 — THE DEPOT
### INT. Tram Depot 4 — Dusk

---

### S5-01 | EST | 16:9 | 5s
**Beat:** They enter the depot.  
**Motion:** slow push in on the three entering
```
Anime wide interior shot. Vast abandoned tram depot at dusk, rows of old grey trams on rusted rails, dusty windows, long shafts of orange light through high dirty windows, dust floating in the air, small neat collections of wire and glass on every surface, no screens, no glow. Three small figures entering the huge depot, a young man in a black hoodie, a young woman in blue overalls, and a small silver robot. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S5-02 | POV | 16:9 | 4s
**Beat:** Lydrix files the whole room: trams, beams, crane, levers.  
**Motion:** slow pan along rows; white lines draw over each object
```
Anime POV scan of a depot interior. Thin white outline lines drawing themselves over every tram, overhead beam, crane rail, lever bank on the back wall, brake handle under each cab step, as if a floor plan is snapping into place. Warm dusty light. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S5-03 | MS | 16:9 | 5s
**Beat:** Wren steps out from behind a tram: 'Don't touch anything electronic.'  
**Motion:** slow push-in; she steps out slowly
```
Anime medium shot. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, stepping out from behind an old tram, six feet from three visitors, wary, hands tucked into the long coat sleeves. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, with both hands raised, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, beside her. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S5-04 | CU | 9:16 | 3s
**Beat:** Wren looks at Bolt: 'You came yesterday.'  
**Motion:** slow push-in; eyes soften
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, looking at something small and silver off-frame, her wary expression softening into the faintest almost-smile. Warm dusty amber light. Studio Ghibli close-up.
--ar 9:16 --style anime
```

### S5-05 | HERO | 16:9 | 5s
**Beat:** Wren shows him: the lamp wakes and whispers.  
**Motion:** slow push-in on her hand and the lamp
```
Anime hero moment. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, crouched with one palm flat on the floor by an old brass lamp, the bulb waking with a soft golden glow, faint translucent whisper-like wisps of light rising from the lamp and curling around her hand, intimate and gentle. Warm dusty amber. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S5-06 | MS | 16:9 | 4s
**Beat:** Lydrix sets the loose bolts in a perfect line.  
**Motion:** locked, small movement
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, crouched at a workbench setting loose bolts into a perfect row along the edge, while, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, watches in quiet surprise. Warm depot light. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

### S5-07 | MS | 16:9 | 5s
**Beat:** Kat: 'Do you eat? You look like you eat tins.'  
**Motion:** slow orbit
```
Anime medium shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, crouching beside, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, with a camping stove and a chipped mug, brisk and warm, a folded coat pillow on a worn tram seat in the background. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S5-08 | CU | 1:1 | 3s
**Beat:** The bolts, perfectly lined.  
**Motion:** static
```
Anime insert close-up. A neat row of old steel bolts lined along the edge of a dusty workbench, one thin shaft of orange light across them. Quiet and still. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 1:1 --style anime
```

## SCENE 6 — THE ROOM THAT HEARS
### INT. The Undercroft — Data Room

---

### S6-01 | EST | 16:9 | 4s
**Beat:** A map of waking devices clustered around one dead patch.  
**Motion:** slow push in on the map
```
Anime establishing shot. Old tunnels turned into a server room, cables hanging like roots from the ceiling, cold blue light, hot dust and ozone, wall of dark screens. A big wall map of a city district covered in small pulsing dots, each a device that has woken, all clustered around one dead patch. Stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, walking slowly along it. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S6-02 | CU | 9:16 | 4s
**Beat:** ByteWitch: 'Someone is talking to them.'  
**Motion:** slow push-in; her rings tap the wire
```
Anime close-up portrait. Stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, smiling like frost, screen-bright eyes reflecting a map of pulsing dots, rings and thin wires on her fingers. Violet and cyan light. Studio Trigger villain aesthetic.
--ar 9:16 --style anime
```

### S6-03 | MS | 16:9 | 4s
**Beat:** Static King: 'Do not frighten this one. Bring her. Not the others.'  
**Motion:** creeping push-in
```
Anime medium shot. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, at the far side of the data room, still as stone, slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, sitting upright in the foreground looking surprised. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

## SCENE 7 — THE PUPPETEER
### INT. Tram Depot 4 — Night

---

### S7-01 | MS | 16:9 | 5s
**Beat:** Tea by the camping stove: they're almost relaxed.  
**Motion:** slow push-in; almost relaxed
```
Anime medium shot. Vast abandoned tram depot at dusk, rows of old grey trams on rusted rails, dusty windows, long shafts of orange light through high dirty windows, dust floating in the air, small neat collections of wire and glass on every surface, no screens, no light. One lamp burning. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, pouring tea from a camping stove, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, holding a chipped mug in both hands, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, gently tidying a shelf, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, sitting very straight on an overturned crate. Warm lamp light. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S7-02 | WIDE | 16:9 | 5s
**Beat:** Every old tram opens its eyes.  
**Motion:** slow dolly back as the lights come on
```
Anime wide shot. Vast abandoned tram depot at dusk, rows of old grey trams on rusted rails, dusty windows, long shafts of orange light through high dirty windows, dust floating in the air, small neat collections of wire and glass on every surface, no screens, no glow. Night. Every old tram in the depot waking at once, its headlamps switching on one after another down the aisle, cold violet-tinted light cutting through the dust, windows reflecting it. Eerie and beautiful. Violet and amber.
--ar 16:9 --style anime
```

### S7-03 | MS | 16:9 | 5s
**Beat:** ByteWitch steps in: 'Hello, little listener.'  
**Motion:** slow push-in; her wires trail
```
Anime medium shot. Stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, stepping through the depot doorway at night, violet sparks in her eyes, wires trailing from her fingertips like silk, a calm hand raised. Behind her, the dark. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S7-04 | MS | 16:9 | 4s
**Beat:** Headlamps swing toward Wren.  
**Motion:** quick push-in
```
Anime medium shot. A line of old trams in a dark depot all swinging their headlamps toward one small girl in an oversized coat, her face lit white by the lamps, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, frozen. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S7-05 | CU | 9:16 | 3s
**Beat:** Lydrix reaches for the Grid: nothing.  
**Motion:** slow push-in; stillness
```
Anime close-up portrait. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, standing, head tilted as if listening for something that isn't there, eyes hidden, a flicker of panic in his jaw. Dark depot, violet light at the edge. Anime, crisp line art, cinematic, soft light.
--ar 9:16 --style anime
```

### S7-06 | INSERT | 1:1 | 3s
**Beat:** ByteWitch plugs a cable into the old tram.  
**Motion:** static; the cable clicks home
```
Anime insert close-up. A rolled-up violet-lit cable being plugged into an old brass tram connector, sparks of violet light running along the metal. Cold violet against warm rust. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 1:1 --style anime
```

## SCENE 8 — BLIND
### INT. Tram Depot 4 — Continuous

---

### S8-01 | MS | 16:9 | 4s
**Beat:** A crane swings at Kat; she dives.  
**Motion:** handheld, fast
```
Anime action shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, diving to the floor as a massive overhead crane arm swings through the space where she stood, chains swinging, sparks, dusty light. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S8-02 | CU | 9:16 | 4s
**Beat:** Lydrix stares at his hands: 'I can't see it.'  
**Motion:** slow push-in; hands tremble
```
Anime close-up portrait. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, staring down at his own hands, fast breathing, a dark noisy room blurred behind him, eyes hidden, overwhelmed. Anime, crisp line art, cinematic, soft light.
--ar 9:16 --style anime
```

### S8-03 | MS | 16:9 | 5s
**Beat:** Wren: 'I can hear it.' / Lydrix: 'I can tell you where everything is.'  
**Motion:** slow push-in; whispers swell
```
Anime medium two-shot. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, gripping, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones's sleeve, eyes wide and certain, he turning his head toward her, steadier. Dark depot with swinging chains behind. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S8-04 | MS | 16:9 | 5s
**Beat:** Wren hears, Lydrix names, Kat acts: crane switch.  
**Motion:** quick cuts; locked framing
```
Anime action shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, hauling down a heavy lever on a back wall with both hands, a crane stopping mid-swing behind her, dust falling, teeth gritted, determined. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S8-05 | MS | 16:9 | 4s
**Beat:** Bolt yanks the hand brake under the tram.  
**Motion:** quick, handheld
```
Anime action shot. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, scrambled under the cab step of an old tram, yanking a brake lever with both hands, wheels locking, sparks on the rail. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S8-06 | WIDE | 16:9 | 5s
**Beat:** Four people, one rhythm: no Grid, no code.  
**Motion:** slow orbit through the chaos
```
Anime wide shot. A dusty depot at night, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, standing with eyes closed and arms open listening, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, beside her with eyes closed pointing, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, on a crate with bolt cutters, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, beneath a tram, chains and cranes stopped mid-swing all around them. A team moving as one. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S8-07 | CU | 9:16 | 3s
**Beat:** Kat: 'Someone's at the door.'  
**Motion:** slow push-in
```
Anime close-up portrait. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, staring at something off-frame in the dark, no fear, only focus, her eyes catching a thin line of light. Dusty amber. Studio Ghibli close-up.
--ar 9:16 --style anime
```

### S8-08 | LS | 16:9 | 5s
**Beat:** Null in the doorway; the tram lamps die behind him.  
**Motion:** slow push in; blue lamps go out in turn
```
Anime long shot. Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame, standing in a depot doorway at night, small and still, and behind him a row of old tram lamps going out one after another. No glow around him. Dark, quiet, eerie. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S8-09 | CU | 9:16 | 4s
**Beat:** Wren: 'I can't hear him.'  
**Motion:** slow push-in; hands over her ears
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, kneeling with her hands clasped to her head, tears and terror, the old lamps around her fading out, her eyes wide as if she's lost a sound she's known all her life. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 9:16 --style anime
```

### S8-10 | MS | 16:9 | 5s
**Beat:** Lydrix and Kat step between: 'Not today, mate.'  
**Motion:** slow push-in; two shapes in front of her
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, and young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, side by side stepping between a kneeling, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, and a distant masked figure in a doorway, both steady, shoulders set. Low dusty light. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

## SCENE 9 — TRAM 4
### INT. Tram Depot 4 — Continuous

---

### S9-01 | MS | 16:9 | 4s
**Beat:** The depot is dark; every tram is just a tram again.  
**Motion:** slow tilt along the dark trams
```
Anime medium shot. Vast abandoned tram depot at dusk, rows of old grey trams on rusted rails, dusty windows, long shafts of orange light through high dirty windows, dust floating in the air, small neat collections of wire and glass on every surface, no screens, no glow. Night, all lamps out, every old tram dead again, the shapes just silhouettes, at the far end one very old tram standing apart. A distant masked figure in the doorway. Dark and silent. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S9-02 | HERO | 16:9 | 5s
**Beat:** Wren wakes Tram 4: warm gold, not blue.  
**Motion:** slow push-in on the cab; gold bulb ignites
```
Anime hero moment. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, standing at the cab door of, very old ugly tram, peeling paint, black dusty windows, a single warm gold filament bulb glowing in the cab, with her palm flat on an old brass handle and eyes closed, a single warm gold filament bulb waking in the cab, soft gold whispers of light curling off the metal. Warm gold against a dark depot. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S9-03 | CU | 9:16 | 3s
**Beat:** Null tilts his head: he is surprised.  
**Motion:** slow push-in
```
Anime close-up portrait. Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame, head tilted slightly, plain featureless mask, no glow, no reflection, the faintest sense of surprise in his stillness. Dark depot behind. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 9:16 --style anime
```

### S9-04 | MS | 16:9 | 4s
**Beat:** Everybody in: Bolt hauls Kat, Kat hauls Lydrix.  
**Motion:** handheld, fast
```
Anime action shot. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, pulling, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, up into the cab of an old tram as she in turn hauls, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, aboard, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, in the driver's seat gripping the controls, warm gold light. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S9-05 | WIDE | 16:9 | 5s
**Beat:** Tram 4 rolls out past Null, who steps aside.  
**Motion:** tracking along the tram as it moves
```
Anime wide shot. Very old ugly tram, peeling paint, black dusty windows, a single warm gold filament bulb glowing in the cab, rolling out of a dark depot doorway on old rails, warm gold light in the cab, a small masked figure stepping aside to let it pass, ByteWitch silhouetted shouting in the background. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

## SCENE 10 — THE LINE
### EXT. Sprawl Line — Old Rails — Night

---

### S10-01 | AER | 16:9 | 6s
**Beat:** Tram 4 thunders along the old rails.  
**Motion:** slow aerial follow; the gold bulb a lantern
```
Anime aerial shot. A single old tram with a warm gold lamp racing along a long silver railway line across a dark flat plain at night, a tunnel mouth behind it, distant city lights on the horizon. Warm gold against deep blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S10-02 | MS | 16:9 | 4s
**Beat:** Wren: 'He says it's the happiest he's been in fourteen years.'  
**Motion:** handheld sway; laughter
```
Anime medium shot inside a tram cab. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, gripping the controls with wide eyes, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, hanging from a strap laughing with her head thrown back, warm gold light from the old bulb. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S10-03 | MS | 16:9 | 4s
**Beat:** Lydrix, eyes closed, counts the seconds to the junction.  
**Motion:** tight, handheld
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, braced against the wall of a moving tram, eyes closed behind his sunglasses, lips moving as he counts, warm gold light flickering across him. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

### S10-04 | WIDE | 16:9 | 4s
**Beat:** Bolt jumps from the rear door and runs beside the tram.  
**Motion:** side-on tracking
```
Anime action shot. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, leaping from the rear door of a moving old tram and running alongside it on a railway embankment at night, satchel bouncing, mid-wobble, warm gold light from the cab behind. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S10-05 | INSERT | 1:1 | 3s
**Beat:** The rusty junction lever slams over.  
**Motion:** static; the lever slams
```
Anime insert close-up. A rusty hand lever on a railway junction slamming across, sparks and flakes of rust flying, a small silver robot hand on the handle. Night. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 1:1 --style anime
```

### S10-06 | WIDE | 16:9 | 5s
**Beat:** ByteWitch's tram hits the dead end.  
**Motion:** wide, then slow-mo crash
```
Anime wide shot. A tram with violet-lit windows thundering along the wrong rail toward a heap of broken rail and a rusted wall, impact imminent, sparks, violet light dying as it crashes. Night. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S10-07 | LS | 16:9 | 5s
**Beat:** Null watches the sparks die; ByteWitch climbs from the wreck.  
**Motion:** slow push-in; the glow dies in a ring
```
Anime long shot. A distant masked figure on a hill, a field of silence spreading outward as every violet light in a tram wreck winks out, and in the foreground, stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, climbing furiously from the wreckage. Night. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

## SCENE 11 — BOX SEVEN
### EXT. Make It Work — Dusk

---

### S11-01 | EST | 16:9 | 4s
**Beat:** The tram stops near the shop; its bulb flickers out.  
**Motion:** slow push-in on the tram and the lit window
```
Anime establishing shot. Very old ugly tram, peeling paint, black dusty windows, a single warm gold filament bulb glowing in the cab, stopped at the end of a Sprawl street at dusk, its gold bulb dimming, and at the end of the street a hand-painted workshop with warm lit windows and a paint-splashed door. Warm amber against the blue dusk. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-02 | MS | 16:9 | 5s
**Beat:** Wren in the road: 'It's different quiet.'  
**Motion:** slow push-in
```
Anime medium shot. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, standing in the middle of a quiet street looking at a warm lit workshop, small in her oversized coat, listening, a trace of wonder. Dusk. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-03 | MS | 16:9 | 5s
**Beat:** 'You can use the storage space upstairs.' / 'I'm not moving in.'  
**Motion:** locked; a shared look
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, deadpan beside, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, in front of a workshop door, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, whipping her head round in the background mid-protest, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, beaming. Warm dusk light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-04 | CU | 9:16 | 3s
**Beat:** Wren laughs: a real one.  
**Motion:** slow push-in; a startled laugh
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, laughing helplessly, startled by her own laugh, eyes bright. Warm golden dusk light. Studio Ghibli warmth.
--ar 9:16 --style anime
```

### S11-05 | MS | 16:9 | 5s
**Beat:** 'Box seven. Blanket. Pillow. Labelled.' Everyone looks at Lydrix.  
**Motion:** slow push-in; everyone turns
```
Anime medium shot. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, proudly reporting, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, turning slowly with eyebrows raised, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, wide-eyed, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, caught looking at the ground. Warm dusk light outside a workshop door. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-06 | MS | 16:9 | 6s
**Beat:** 'It's not that it's safe. It's that someone's here.'  
**Motion:** slow, soft; the door held open
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, holding a warm lit workshop door open with one hand, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, stepping across the threshold into the light, a small glass lamp flickering once on a shelf inside. Warm amber light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 12 — THREE TAGS
### EXT. Depot / INT. Nexus Corp / INT. The Undercroft

---

### S12-01 | MS | 16:9 | 5s
**Beat:** Pryce walks the empty depot.  
**Motion:** slow push-in; torch beam
```
Anime medium shot. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression. Walking through an empty abandoned tram depot at night holding a torch, beam sweeping over dead trams and small neat collections of wire and glass, a folded bed in the corner. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 16:9 --style anime
```

### S12-02 | INSERT | 1:1 | 3s
**Beat:** Fresh marks on the old rails.  
**Motion:** static
```
Anime insert close-up. Fresh bright scrape marks on rusted old railway track, a gloved hand tracing them with one finger, torch light. Warm dusty amber anime, crisp line art, detailed background, cinematic atmosphere, soft shafts of light.
--ar 1:1 --style anime
```

### S12-03 | INSERT | 1:1 | 4s
**Beat:** Her notebook: DEAD ZONE 4 — UNOCCUPIED.  
**Motion:** slow push in on the line
```
Anime insert close-up. A notebook page in neat handwriting reading 'DEAD ZONE 4 — UNOCCUPIED.', a pen resting just beside the last full stop. Torch light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S12-04 | MS | 16:9 | 5s
**Beat:** The silhouette on the Nexus floor: 'Phase Two. Friday.'  
**Motion:** locked, cold
```
Anime medium shot. A tall silhouette standing at a long glass window in a high tower looking down at a city map on a screen where three small red dots go out one by one, one dark perfectly round ring left in the centre. Cold blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-05 | ECU | 1:1 | 3s
**Beat:** The silhouette's hand rests on the ring.  
**Motion:** slow push in on the ring
```
Anime extreme close-up. A gloved hand resting flat on a glowing glass map, directly over one dark perfectly round ring in a calm blue field. Cold blue light. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 1:1 --style anime
```

### S12-06 | MS | 16:9 | 5s
**Beat:** Static King: 'Two. A mapper and a listener, in one building.'  
**Motion:** creeping push-in
```
Anime medium shot. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, turning away from a wall map, stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, in the foreground with dust on her coat and one cracked ring. Cold blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-07 | FINAL | 16:9 | 4s
**Beat:** Final image: the ring on the map.  
**Motion:** slow pull-back; fade to black
```
Anime final shot. A wall map of a city district glowing calm even blue, with one small dark perfectly round ring at its centre. Quiet, ominous, minimal. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

---

**Total:** 73 shots, 311 seconds of raw clip time.

*WelshDog x Claude — Hyperfocus Mode Series*
