# Hyperfocus Mode — Episode 4 Shot List and Image Prompt Map
## "Grid Day"

**Status:** Draft 1.0 — pairs with `story/episode_04_draft.md`. Nothing here overwrites Episode 1–3 files.
**Shots:** 71 · **Estimated runtime:** about 5.1 min · Same conventions as `art/episode_02_shot_prompts.md`.

**Each shot has:** type · aspect · duration · camera/motion note · what the beat is · a ready-to-paste prompt.
Character and setting anchors are pasted verbatim (from `art/character_consistency_pack.md`, the working wording in `production/generate_priority_shots.py`, and the Episode 2–3 lists).

---

## Before you generate

- **Billing is still blocked on the Google project** (403 as of 4 Dec). Test model IDs first.
- **Hyperfocus glow only in Scene 8** (S8-06 to S8-08). Every other Lydrix shot uses the calm clean-room wording, and the builder swaps any "glow" for "light" in those prompts.
- **Colour tells you who is in control.** The Sprawl's neighbours and the shop are **warm amber and gold**. Nexus's Grid, lamps and tower are **pale blue**. The Static's takeover is **red and violet**. The Warm Line is the only **gold** in the blue (S8-07, S12-04). Keep that colour clean.
- **Make It Work stays warm and screen-free** (S2, S3, S4).
- **New in Episode 4 (v0.1, need Lyndz's approval before locking):** `OVERCLOCK` (action design), `IDRIS`, `CAI`, `HUGHES`, `INSTALLER`, `MURAL`, `TOWER`. Generate **Overclock's character sheet first**. He is a major crew member who has never been drawn in an episode, so his look needs locking before S6.
- **Key visual worth doing properly:** the painted wall (S5-05, S9-02, S10-02). It is the most beautiful location in the series, and it appears three times. Generate one strong version and reuse it.
- **Overclock vs Wren (S10)** is mostly close-ups. It is a quiet scene dressed as an action one, so don't over-generate wide action.
- **The switch-on wave (S7-03)** works best as a single hero shot, with the lamps animated in edit.
- **Aspect:** `9:16` portrait CUs and `1:1` inserts as before. Save every file by its exact shot ID.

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
| `VOSS` | Young man, mid-20s, lanky, rumpled pale grey Grid Watch uniform jacket, holding two paper coffee cups, tired earnest expression. |
| `TOMOS` | Big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it. |
| `OFFICER` | Grid Watch officer in pale grey angular armour with a smooth helmet visor, carrying a flat handheld scanner emitting a soft blue pulse. |
| `WORKSHOP` | Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow, no screens, no neon. |
| `UNDERCROFT` | Old tunnels turned into a server room, cables hanging like roots from the ceiling, cold blue light, hot dust and ozone, wall of dark screens. |
| `WREN` | Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression. |
| `PRYCE_CASUAL` | Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression. |
| `OVERCLOCK` | Big heavy build, heavy cyber-street gear, exposed mechanical parts, boosted augmented limbs with visible pistons, machine scars, aggressive loud energy, heat shimmer and sparks around the augmentations, a wide reckless grin. |
| `IDRIS` | Elderly man, kind weathered face, flat cap, knitted cardigan, gentle grateful expression. |
| `CAI` | Small cheerful child about nine, oversized jacket dusted with chalk, chalk in one hand, bright curious eyes. |
| `HUGHES` | Elderly woman in her seventies, soft white hair, warm floral cardigan with a small emergency button pinned to it, delighted smile. |
| `INSTALLER` | Nexus Corp installer in a bright orange jacket fitting a pale-blue street lamp. |
| `MURAL` | Huge hand-painted map mural across a forty-foot brick market wall, bright yellow and red routes and arrows, tiny painted landmarks of a neighbourhood, a wobbly painted dog in the corner, fresh wet paint. |
| `TOWER` | Tall white Nexus Corp relay tower in the middle of a market square, rings of pale-blue lights like a lighthouse, a countdown clock on its face. |

---

## SCENE 1 — WELCOME TO THE GRID
### EXT. The Sprawl — Market — Morning

---

### S1-01 | EST | 16:9 | 5s
**Beat:** A cheerful Nexus advert above the market; lamps being fitted.  
**Motion:** slow lateral track under the paper lanterns
```
Anime establishing shot. A busy outdoor market in a low cyberpunk district at morning, a big pale-blue advert screen above the stalls showing a smiling presenter, orange-jacketed crews fitting new pale-blue lamps on every post, some stallholders pleased and some wary. Bright and almost cheerful. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S1-02 | MS | 16:9 | 4s
**Beat:** Mrs. Hughes gets her emergency button: it is a good thing.  
**Motion:** slow push-in; a small chime
```
Anime medium shot. Elderly woman in her seventies, soft white hair, warm floral cardigan with a small emergency button pinned to it, delighted smile, having the button pinned to her cardigan by, nexus Corp installer in a bright orange jacket fitting a pale-blue street lamp, on a market street, bright morning light, genuine delight. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S1-03 | MS | 16:9 | 4s
**Beat:** Tomos taps the unused blue screen on his stall, like it might bite.  
**Motion:** locked; a single tap
```
Anime medium shot. Big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it, with his arms folded at a market stall, one finger gently tapping a small unlit blue screen fitted to the counter, a cautious expression. Lanterns behind. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S1-04 | CU | 9:16 | 4s
**Beat:** Wren puts her palm on a new lamp: 'It's okay.'  
**Motion:** slow push-in; the lamp flickers once
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, with one gloved palm resting on the base of a brand-new pale-blue street lamp, eyes half closed, listening, gentle reassuring expression. Soft morning light. Studio Ghibli warmth.
--ar 9:16 --style anime
```

### S1-05 | TITLE | 16:9 | 3s
**Beat:** Title card.  
**Motion:** static with glitch flicker; red line pulses
```
Anime title card design. Dark black background with faint glitching city grid lines. Clean white sans-serif font: 'NEXUS CORP — GRID DAY', second line 'SWITCH-ON: THURSDAY 12:00', third line 'SPRAWL COVERAGE: 100%' in warning red. Glitch distortion on the text edges. Minimal, cinematic, anime title aesthetic.
--ar 16:9 --style anime
```

## SCENE 2 — THE PAPER WARRANT
### INT. Make It Work — Main Workshop — Morning

---

### S2-01 | MS | 16:9 | 4s
**Beat:** Kat opens the door to a polite Pryce: 'You knock.'  
**Motion:** slow push-in; a door opens
```
Anime medium shot at a paint-splashed workshop door. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, opening the door, wiping her hands on her overalls, woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression, outside on the step holding a plain envelope and a pen. Warm light inside, cool morning outside. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S2-02 | MS | 16:9 | 5s
**Beat:** Pryce sets the envelope on the bench and takes in the room without staring.  
**Motion:** slow orbit
```
Anime medium shot in a warm cluttered workshop. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression, setting a plain envelope on a workbench. Behind her, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, at a bench, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, in his corner, and quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, on the stairs holding a label maker. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber light, no screens, no neon. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S2-03 | CU | 9:16 | 4s
**Beat:** Pryce: 'And I've read the manual.'  
**Motion:** slow push-in
```
Anime close-up portrait. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression, with a small dry almost-smile, tapping a plain envelope, eyes steady and tired. Warm workshop light on one side, cool daylight on the other. Studio Trigger close-up aesthetic.
--ar 9:16 --style anime
```

### S2-04 | INSERT | 1:1 | 3s
**Beat:** The paper warrant: served in person, by a named officer, thirty minutes' notice.  
**Motion:** static; tiny push in
```
Anime insert close-up. A plain paper warrant on a wooden bench with typed text 'OFF-GRID PREMISES: SERVED IN PERSON, NAMED OFFICER, 30 MINUTES NOTICE, COMMUNITY WITNESS' and a signature, a pen beside it. Warm workshop light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S2-05 | MS | 16:9 | 4s
**Beat:** At the door: 'You don't have to hide from me.'  
**Motion:** locked; a quiet beat
```
Anime medium shot. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression, at the workshop door looking back toward a staircase where, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, stands in shadow, warm interior light behind, cool daylight on her face. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 3 — THE QUESTION
### INT. Make It Work — Main Workshop — Morning

---

### S3-01 | MS | 16:9 | 5s
**Beat:** Lydrix paces; Wren watches; Bolt sorts washers; Kat leans on the wall.  
**Motion:** slow track along the pacing
```
Anime medium shot in a warm workshop. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, pacing and counting steps, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, on a bench with her knees pulled up watching him, small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, sorting washers by colour and size, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, leaning on the wall with her arms folded. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S3-02 | CU | 9:16 | 4s
**Beat:** Wren: 'That's a bigger hole.'  
**Motion:** slow push-in
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, pulling her long coat sleeves over her hands, gentle but certain, eyes lifted. Warm workshop light. Studio Ghibli close-up.
--ar 9:16 --style anime
```

### S3-03 | MS | 16:9 | 4s
**Beat:** Bolt: 'Question. The radio. It worked. Why?'  
**Motion:** locked; Bolt small and sincere
```
Anime medium shot. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, holding up a single washer, big round eyes sincere and focused, the rest of a warm workshop soft behind him. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S3-04 | CU | 9:16 | 4s
**Beat:** Wren: 'What if everyone had one?'  
**Motion:** slow push-in; a spark of an idea
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, with eyes widening, the idea arriving, a hopeful quiet smile starting. Warm amber light. Studio Ghibli close-up.
--ar 9:16 --style anime
```

### S3-05 | MS | 16:9 | 5s
**Beat:** Kat pushes off the wall: 'I never say no.'  
**Motion:** handheld energy; boxes come off shelves
```
Anime medium shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, pushing off a wall and pulling boxes down from shelves with a grin, in the foreground, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, stopped mid-pace turning to look. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber light, no screens, no neon. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 4 — THE NIGHT SHIFT
### INT. Make It Work — Main Workshop — Night

---

### S4-01 | WIDE | 16:9 | 5s
**Beat:** Lydrix's perfect assembly line: forty labelled radios.  
**Motion:** slow dolly back to reveal the whole line
```
Anime wide shot. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow, no screens, no neon. At night, the whole bench turned into a perfect assembly line: coils in labelled tins, forty hand-built radio handsets in labelled rows, each with a hand-written number tag, one warm lamp over it all. Order meeting craft. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S4-02 | MS | 16:9 | 4s
**Beat:** Wren tunes a radio by listening: 'This one's shy.'  
**Motion:** slow push-in; a bright crackle
```
Anime medium shot. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, sitting cross-legged on a workshop floor with a half-built radio held against her ear, tapping the casing and listening, a small delighted grin. Warm lamp light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S4-03 | INSERT | 1:1 | 3s
**Beat:** Paper tags: TOMOS, IDRIS, MRS. HUGHES, THE SOUP STALL.  
**Motion:** static; tags sway
```
Anime insert close-up. Hand-built radios in a row, each wrapped with a paper tag with a number and a name written in neat handwriting: 'TOMOS', 'IDRIS', 'MRS. HUGHES', 'THE SOUP STALL'. Warm lamp light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S4-04 | CU | 1:1 | 3s
**Beat:** Kat's soldering iron drifts as she falls asleep.  
**Motion:** static; a bead of solder drips
```
Anime close-up. A soldering iron slipping in a tired hand, a drip of molten solder falling onto a wooden bench, a woman's head tipping onto folded arms in soft blur behind. Warm lamp light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S4-05 | MS | 16:9 | 6s
**Beat:** Lydrix takes the iron from sleeping Kat; Wren whispers.  
**Motion:** slow push-in; quiet
```
Anime medium shot at night. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, asleep with her head on her folded arms at a workbench. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, gently lifting a soldering iron from her fingers, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, whispering beside him. Warm lamp light, soft. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S4-06 | MS | 16:9 | 5s
**Beat:** Bolt tucks the blanket around Kat; they keep working.  
**Motion:** slow tilt down to the blanket
```
Anime medium shot at night. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, tucking a folded blanket around the shoulders of, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, asleep at a workbench, smoothing the corner twice, while, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, and slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, quietly keep building radios in the lamp light behind. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 5 — THE WALL
### EXT. The Sprawl — Market — Dawn

---

### S5-01 | EST | 16:9 | 5s
**Beat:** A forty-foot bare brick wall at dawn; Kat with a bucket, a ladder and a paper map.  
**Motion:** slow tilt up the bare wall
```
Anime establishing shot at pink dawn. A bare forty-foot brick wall at the back of a market, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, standing in front of it with a paint bucket, a ladder and a hand-drawn paper map, a crate of radios at her feet. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S5-02 | MS | 16:9 | 4s
**Beat:** Bolt hands Tomos a radio: 'Does it do soup?'  
**Motion:** locked, warm
```
Anime medium shot at a market stall at dawn. Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, handing a small hand-built radio to big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it, who turns it over in his big hands, delighted and sceptical. Soft pink light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S5-03 | CU | 9:16 | 4s
**Beat:** Idris holds his radio against his chest: 'Thank you, lad.'  
**Motion:** slow push-in
```
Anime close-up portrait. Elderly man, kind weathered face, flat cap, knitted cardigan, gentle grateful expression, holding a small hand-built radio against his chest with both hands, eyes soft and grateful, dawn light on his face. Studio Ghibli warmth.
--ar 9:16 --style anime
```

### S5-04 | MS | 16:9 | 5s
**Beat:** Lydrix takes the brush and paints one careful line.  
**Motion:** slow orbit; the first line
```
Anime medium shot at dawn. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, on a ladder painting one crisp careful line on a huge brick wall, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, holding out the brush with a steady quiet look. Pink morning light. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

### S5-05 | HERO | 16:9 | 6s
**Beat:** The mural fills: neighbours take brushes; the Sprawl becomes a map.  
**Motion:** slow pull-back; the wall fills with people
```
Anime hero shot. Huge hand-painted map mural across a forty-foot brick market wall, bright yellow and red routes and arrows, tiny painted landmarks of a neighbourhood, a wobbly painted dog in the corner, fresh wet paint. Neighbours of every age painting it together in morning light, a ladder, buckets, a child on a barrel, the Warm Line lettered across the top in big yellow letters. Warm golden light, communal joy. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S5-06 | CU | 1:1 | 3s
**Beat:** Cai adds a wobbly dog in the corner.  
**Motion:** static; a wobbly brush
```
Anime close-up. Small cheerful child about nine, oversized jacket dusted with chalk, chalk in one hand, bright curious eyes, painting a small wobbly dog in the corner of a big brick wall mural, tongue between teeth in concentration, paint on the chin. Warm light. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 1:1 --style anime
```

### S5-07 | MS | 16:9 | 5s
**Beat:** Two taps: Lydrix steps away; Kat keeps painting where he left off.  
**Motion:** locked, quiet
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, stepping away behind a ladder into a quiet corner of a market, breathing slowly, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, at the wall in the background carrying on painting his line exactly where he left it. Soft dawn light. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

### S5-08 | MS | 16:9 | 5s
**Beat:** Lydrix and Cai at the wall: 'Start with the dog.'  
**Motion:** slow push-in; gentle
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, crouched beside, small cheerful child about nine, oversized jacket dusted with chalk, chalk in one hand, bright curious eyes, at a painted wall, pointing at a spot for the child to paint, a serious kind expression behind his sunglasses. Warm dawn light. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

## SCENE 6 — THE FLOOR
### INT. The Undercroft — Data Room — Day

---

### S6-01 | EST | 16:9 | 4s
**Beat:** The whole crew, and a new face leaning on a smoking console.  
**Motion:** slow push in; heat shimmers the air
```
Anime establishing shot. Old tunnels turned into a server room, cables hanging like roots from the ceiling, cold blue light, hot dust and ozone, wall of dark screens. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, standing still at the centre, slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, upside down on a chair, stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, leaning on a rack, person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame, at the edge, and a huge new figure leaning on a smoking console. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S6-02 | MS | 16:9 | 4s
**Beat:** Overclock: 'Finally! Something to hit!'  
**Motion:** heavy and loud; heat shimmer
```
Anime medium shot. Big heavy build, heavy cyber-street gear, exposed mechanical parts, boosted augmented limbs with visible pistons, machine scars, aggressive loud energy, heat shimmer and sparks around the augmentations, a wide reckless grin. Leaning an elbow on a console that is beginning to smoke, in a cold blue data room, cracking his knuckles. Red and orange against cold blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S6-03 | MS | 16:9 | 4s
**Beat:** Static King: 'At 12:04 we take the floor out.'  
**Motion:** creeping push-in; a countdown
```
Anime medium shot. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, before a wall of screens showing a dark city map and a single countdown timer, stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, and slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, behind him. Cold blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S6-04 | MS | 16:9 | 4s
**Beat:** Null's hand rests on the thin white ring around the shop.  
**Motion:** slow push-in on the ring
```
Anime medium shot. Person-shaped absence, minimal dark clothing, plain featureless mask, no visible tech glow, no reflections, moving like a silence in the frame, standing at the edge of a dark data room with one hand resting on a wall screen where a thin white ring is drawn around one small building on a city map. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

## SCENE 7 — NOON
### EXT. Market Square / INT. Workshop — Day

---

### S7-01 | EST | 16:9 | 4s
**Beat:** Node Tower Seven with a countdown on its face.  
**Motion:** slow push-in on the clock
```
Anime establishing shot. Tall white Nexus Corp relay tower in the middle of a market square, rings of pale-blue lights like a lighthouse, a countdown clock on its face. A market square around it in daylight, crowds gathering, clock showing 00:03. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S7-02 | WIDE | 16:9 | 4s
**Beat:** The crowd waits: radios at their sides, tablets, Mrs. Hughes with her button.  
**Motion:** slow pan across faces
```
Anime wide shot of a market square before a countdown, neighbours of every age holding small hand-built radios and tablets, elderly woman in her seventies, soft white hair, warm floral cardigan with a small emergency button pinned to it, delighted smile, holding her alert button like a medal, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, and small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side, at the back, big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it, at his soup stall, small cheerful child about nine, oversized jacket dusted with chalk, chalk in one hand, bright curious eyes, on a barrel with chalk. Tense, expectant. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S7-03 | HERO | 16:9 | 6s
**Beat:** The switch-on: every lamp in the Sprawl lights pale blue in a rolling wave.  
**Motion:** a sweeping wave from the tower outward
```
Anime hero shot. An aerial view of a low cyberpunk district at noon as a wave of pale-blue light rolls outward from a white tower, every street lamp switching on in turn, crowds cheering below, doors chiming, beautiful and a little uncanny. Pale blue and white. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S7-04 | CU | 9:16 | 4s
**Beat:** Wren drops to her knees: 'Too many.'  
**Motion:** handheld, overwhelmed; sound lost
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, with her hands slammed over her ears and her eyes squeezed shut, overwhelmed, mouth open in a thin cry, a warm workshop blurred behind her. Studio Trigger close-up.
--ar 9:16 --style anime
```

### S7-05 | MS | 16:9 | 5s
**Beat:** Lydrix crouches to her level: 'One at a time.'  
**Motion:** slow, steady push-in
```
Anime medium shot. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, crouching at, slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression's level in a warm workshop without touching her, calm, steady, while she kneels with her hands over her ears. Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber light, no screens, no neon. Anime, crisp line art, cinematic, soft light.
--ar 16:9 --style anime
```

### S7-06 | CU | 9:16 | 4s
**Beat:** Wren listens to the shelf lamp: 'He's okay.'  
**Motion:** slow push-in; her face softens
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, with her eyes opening and her face softening, a small glass lamp glowing warm on a shelf behind her out of focus, relief and wonder. Warm amber light. Studio Ghibli close-up.
--ar 9:16 --style anime
```

### S7-07 | MS | 16:9 | 5s
**Beat:** Kat welcomes the warrant with a tea tray: 'You're early.'  
**Motion:** locked; absurdly polite
```
Anime medium shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, at a workshop door holding a tray with a teapot and biscuits and a bright polite smile, woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression, handing her a paper warrant, two, grid Watch officer in pale grey angular armour with a smooth helmet visor, carrying a flat handheld scanner emitting a soft blue pulse, behind looking confused. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 8 — 12:04
### EXT. Market Square / INT. Storage Room — 12:04

---

### S8-01 | WIDE | 16:9 | 5s
**Beat:** Overclock tears at the tower; lamps pop white.  
**Motion:** handheld; a boom shakes the frame
```
Anime action hero shot. Big heavy build, heavy cyber-street gear, exposed mechanical parts, boosted augmented limbs with visible pistons, machine scars, aggressive loud energy, heat shimmer and sparks around the augmentations, a wide reckless grin. Climbing a tall white relay tower in a market square, ripping out huge handfuls of panel, orange flash, smoke, heat shimmer, every pale-blue lamp near him popping white, panicked crowd below. Orange against pale blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S8-02 | WIDE | 16:9 | 4s
**Beat:** Every lamp flares red; locks slam; GAS LEAK alerts.  
**Motion:** quick, tense cuts
```
Anime wide shot of a market district as every pale-blue lamp flares red and shutters, gates and doors slam shut, alert screens reading 'GAS LEAK. EVACUATE. LOCKDOWN. FIRE.', people running. Red and blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S8-03 | MS | 16:9 | 4s
**Beat:** Glitch laughs on one rooftop; ByteWitch's rings tap on another.  
**Motion:** split: two rooftops
```
Anime medium shot. Slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, doubled over laughing on a rooftop and, on a rooftop behind, stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, with her rings tapping in time as street lamps below blink in perfect violet rhythm. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S8-04 | MS | 16:9 | 3s
**Beat:** Pryce at the door: 'Whatever you're going to do, do it.'  
**Motion:** locked; a look back
```
Anime medium shot. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression, in a workshop doorway looking back over her shoulder at, young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely., sharp, urgent, a flash of red from the street on her face. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S8-05 | MS | 16:9 | 4s
**Beat:** Wren winds the brass timer; Lydrix at the round window.  
**Motion:** slow push-in
```
Anime medium shot in an attic room. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, sitting cross-legged on the floor winding a brass kitchen timer in her lap, steady hands, and in front of her, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, at a small round window, back to us. Warm lamp, a hint of red from outside. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S8-06 | CU | 9:16 | 3s
**Beat:** Hyperfocus ignites.  
**Motion:** blue ignites in the lenses
```
Anime close-up portrait. Young male technopath, early 20s, lean build, dark streetwear with glowing circuit seam details, dark tech shades covering eyes, earphones in, shades glowing electric blue, thin precise glowing circuit patterns across clothing, floating holographic system maps surrounding him, sound wave lines fading around his head, intense focused expression. Face lit softly by blue glow reflected in the lenses, thin precise circuit lines tracing across the collar. Calm, controlled focus, not an explosion. Cool blue and dark tones. Studio Trigger anime close-up aesthetic.
--ar 9:16 --style anime
```

### S8-07 | HERO | 16:9 | 6s
**Beat:** The Grid is full now; and forty small warm gold points: the Warm Line.  
**Motion:** slow pull-back; the gold constellation
```
Anime tech-sense hero view. A vast web of pale-blue Grid threads covering a whole city district, thousands of red alert icons, and in the middle a small constellation of forty warm gold points of light, each one a small radio, glowing steadily against the cold, a faint violet rhythm pulsing every three seconds under the red alerts. Cool blue and red, warm gold. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S8-08 | CU | 9:16 | 4s
**Beat:** Lydrix into the radio: 'This is... Lydrix.'  
**Motion:** slow push-in; a long breath
```
Anime close-up portrait. Young male technopath, early 20s, lean build, dark streetwear with glowing circuit seam details, dark tech shades covering eyes, earphones in, shades glowing electric blue, thin precise glowing circuit patterns across clothing, floating holographic system maps surrounding him, sound wave lines fading around his head, intense focused expression. Holding a small hand-built radio handset to his mouth, hesitating, about to say his own name aloud for the first time, shades blazing blue. Cool blue and dark tones. Studio Trigger anime close-up aesthetic.
--ar 9:16 --style anime
```

## SCENE 9 — THE WARM LINE
### EXT. The Sprawl — Streets — Continuous

---

### S9-01 | MS | 16:9 | 4s
**Beat:** Forty radios crackle: Tomos and the crowd stop running.  
**Motion:** slow push-in; a crowd listening
```
Anime medium shot. Big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it, holding a small radio to his ear behind a soup stall with a frightened crowd huddled behind him, red alert light on their faces, all turning to listen. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-02 | WIDE | 16:9 | 5s
**Beat:** The mural glows in the red lamp light: red arrows are the way out.  
**Motion:** slow push-in on the painted lines
```
Anime wide shot. Huge hand-painted map mural across a forty-foot brick market wall, bright yellow and red routes and arrows, tiny painted landmarks of a neighbourhood, a wobbly painted dog in the corner, fresh wet paint. Lit by red alert lamp light in the middle of a panic, every route a clear painted line, people looking up at it, a small wobbly dog in the corner. Red and gold. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-03 | WIDE | 16:9 | 5s
**Beat:** Neighbours follow a painted arrow down an alley: Idris in a chair, Mrs. Hughes.  
**Motion:** tracking along the line of people
```
Anime wide shot. A line of neighbours following a painted yellow arrow down a narrow alley in red alert light, elderly man, kind weathered face, flat cap, knitted cardigan, gentle grateful expression, carried in a chair by two young men, elderly woman in her seventies, soft white hair, warm floral cardigan with a small emergency button pinned to it, delighted smile, held up by two neighbours, big cheerful stall-holder, broad warm grin, canvas apron with a small lightning bolt sticker stuck on it, at the front holding up a radio like a torch. Human, messy, hopeful. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-04 | MS | 16:9 | 5s
**Beat:** Kat with a crowbar and the manual: 'Page fourteen! Manual isolator!'  
**Motion:** handheld; a page flaps
```
Anime action shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, at the base of a violet-blinking street lamp holding a crowbar in one hand and a folded paper manual in the other, shouting, hair coming loose, red alert light on her face. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-05 | INSERT | 1:1 | 3s
**Beat:** The red lever pops out of the lamp post; the lamp dies.  
**Motion:** static; the lever slams
```
Anime insert close-up. A small red manual isolator lever popping out from the base of a pale-blue street lamp, a crowbar beside it, the lamp light above dying in a flicker. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 1:1 --style anime
```

### S9-06 | WIDE | 16:9 | 4s
**Beat:** Blinking lamps die one by one; locked doors click open.  
**Motion:** quick ripple across the district
```
Anime wide shot. Across a market district, violet-blinking street lamps dying one after another as people pull small red levers at their bases, locked doors clicking open, relief spreading. Violet fading to calm blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S9-07 | CU | 9:16 | 3s
**Beat:** ByteWitch: 'They're reading the manual.'  
**Motion:** slow push-in; a soft incredulous breath
```
Anime close-up portrait. Stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression, on a rooftop with her screen-bright eyes wide and a faint disbelieving smile, violet lamp light dying below her. Studio Trigger villain aesthetic.
--ar 9:16 --style anime
```

## SCENE 10 — THE ARM
### EXT. The Sprawl — Market Square — Continuous

---

### S10-01 | WIDE | 16:9 | 4s
**Beat:** Overclock lands in the square; the paving cracks.  
**Motion:** heavy impact; dust and heat
```
Anime action wide shot. Big heavy build, heavy cyber-street gear, exposed mechanical parts, boosted augmented limbs with visible pistons, machine scars, aggressive loud energy, heat shimmer and sparks around the augmentations, a wide reckless grin, landing on cracked paving in a market square in front of a broken white tower, heat roiling off him in sheets, scorched footprints, a grin, neighbours frozen. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S10-02 | MS | 16:9 | 4s
**Beat:** Kat in front of the mural with a crowbar: 'Not today, mate.'  
**Motion:** slow push-in; steady
```
Anime medium shot. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, standing in front of a huge painted map mural with a crowbar held low and her chin up, steady, children behind her. Red light and warm paint. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S10-03 | MS | 16:9 | 5s
**Beat:** Wren, six feet from him, hands open: 'Your arm's screaming.'  
**Motion:** slow push-in; very quiet
```
Anime medium shot. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, standing alone in the middle of a market square with both hands open at her sides and her eyes half closed, six feet from a huge grinning, big heavy build, heavy cyber-street gear, exposed mechanical parts, boosted augmented limbs with visible pistons, machine scars, aggressive loud energy, heat shimmer and sparks around the augmentations, a wide reckless grin, who is mid-swing, calm and listening. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S10-04 | CU | 9:16 | 3s
**Beat:** Overclock stares at his own arm.  
**Motion:** snap, then stillness
```
Anime close-up portrait. Big heavy build, heavy cyber-street gear, exposed mechanical parts, boosted augmented limbs with visible pistons, machine scars, aggressive loud energy, heat shimmer and sparks around the augmentations, a wide reckless grin, staring down at his own mechanical arm with a flash of raw recognition cracking his grin, sweat and steam. Studio Trigger villain close-up.
--ar 9:16 --style anime
```

### S10-05 | CU | 9:16 | 4s
**Beat:** Wren's palm an inch from the casing: 'You can stop.'  
**Motion:** slow push-in; steam hisses
```
Anime close-up portrait. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, holding her palm an inch from a huge steaming mechanical forearm, whispering to it, calm, brave, a thin curl of steam between them. Warm light. Studio Ghibli close-up.
--ar 9:16 --style anime
```

### S10-06 | CU | 9:16 | 3s
**Beat:** Overclock kneels: 'What did you do?' / 'I asked.'  
**Motion:** slow push-in
```
Anime close-up portrait. Big heavy build, heavy cyber-street gear, exposed mechanical parts, boosted augmented limbs with visible pistons, machine scars, aggressive loud energy, heat shimmer and sparks around the augmentations, a wide reckless grin, on one knee, panting, exhausted and bewildered, the heat shimmer fading, an expression nobody has ever seen on him. Studio Trigger villain close-up.
--ar 9:16 --style anime
```

### S10-07 | WIDE | 16:9 | 5s
**Beat:** The square claps. Wren pulls her sleeves over her hands and does not hide.  
**Motion:** slow pull-back; applause
```
Anime wide shot. A market square of neighbours applauding as a small girl in an oversized coat stands in the middle pulling her sleeves over her hands, a retreating huge figure walking away in the distance, smoke drifting, red light turning to warm gold. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

## SCENE 11 — THE QUIET AFTER
### INT. Storage Room / EXT. Make It Work — Evening

---

### S11-01 | MS | 16:9 | 5s
**Beat:** Wren kneels and takes his hands: 'Come back.'  
**Motion:** slow, quiet push-in
```
Anime medium shot in an attic room. Slight teenage girl, late teens, oversized worn tram-driver's coat with the sleeves rolled up four times, short uneven dark hair, fingerless gloves, wide watchful eyes, quiet cautious expression, kneeling in front of, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, at a round window, taking both his hands, gentle, her eyes wet, the blue light in his sunglasses beginning to fade. Warm lamp, a brass timer on the floor. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-02 | CU | 9:16 | 4s
**Beat:** 'Under the grey hoodie.'  
**Motion:** glow fades; head tips
```
Anime close-up portrait. Quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, with the blue light fading from his sunglasses, face softening, exhausted, a thread of a smile. Warm amber light. Anime, crisp line art, cinematic, soft light.
--ar 9:16 --style anime
```

### S11-03 | WIDE | 16:9 | 4s
**Beat:** The banner: GRID DAY with DAY painted over, so it reads GRID.  
**Motion:** slow pull-back to the banner
```
Anime wide shot. A market square at sunset with a Nexus banner above it, the word 'DAY' painted over so it reads only 'GRID', pale-blue lamps behind, neighbours talking and laughing, trucks idle. Golden hour. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-04 | MS | 16:9 | 6s
**Beat:** Kat and Lydrix on the doorstep: 'We did it all, didn't we?'  
**Motion:** slow push-in; quiet
```
Anime medium shot at sunset. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, sitting on a workshop doorstep with a mug of tea and a blanket round her shoulders, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones, sitting beside her, both exhausted, looking out at a painted wall across the market. Golden hour. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

### S11-05 | MS | 16:9 | 5s
**Beat:** Kat leans her head on his shoulder; he freezes, then doesn't.  
**Motion:** slow, held
```
Anime medium shot at sunset. Young woman, mid-20s, confident strong build, white shirt with rolled-up sleeves, blue work overalls with paint marks, red jacket tied around her waist, light headband, hair tied back loosely, leaning her head against, quiet young man, early 20s, lean build, short messy dark hair, plain matte black hoodie, opaque dark rectangular sunglasses, white wired earphones's shoulder on a workshop doorstep, his shoulders stiff and then slowly softening, neither looking at the other, the mural lit in the distance. Golden hour. Warm amber anime, crisp line art, detailed background, cinematic atmosphere, soft golden light.
--ar 16:9 --style anime
```

## SCENE 12 — THREE TAGS
### INT. Nexus Corp / INT. Grid Watch / INT. The Undercroft

---

### S12-01 | MS | 16:9 | 5s
**Beat:** The silhouette: 'Find the rest of his name.'  
**Motion:** locked, cold
```
Anime medium shot. A tall silhouette at a high tower window looking down at a map on a screen showing a city district with forty tiny warm gold points of light where the Grid reads nothing. Cold blue. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-02 | MS | 16:9 | 5s
**Beat:** Pryce signs: GRID DAY: ALL CLEAR. Recommend no further action.  
**Motion:** slow push-in; a pen moves
```
Anime medium shot. Woman in her 40s, neat practical features, tired watchful eyes, short dark hair with a few grey strands, plain dark civilian jacket with sleeves pushed up, paper cup of tea in one hand, calm composed expression, at a desk under a single warm lamp writing carefully on a blank incident form, young man, mid-20s, lanky, rumpled pale grey Grid Watch uniform jacket, holding two paper coffee cups, tired earnest expression, in the doorway with two coffee cups. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-03 | MS | 16:9 | 5s
**Beat:** Static King watches forty small lights that won't go out.  
**Motion:** creeping push-in
```
Anime medium shot. Tall imposing male villain, long dark coat with sharp angular lines, high collar, sleek dark visor band over his eyes with one cold glowing blue eye, calm cold expression, completely still, alone before a wall of screens, one of them showing a city map with forty small warm gold points of light, slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression, dropping into the frame behind him, quieter than usual. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

### S12-04 | FINAL | 16:9 | 4s
**Beat:** Final image: forty gold points on the map.  
**Motion:** slow pull-back; fade to black
```
Anime final shot. A dark wall map of a city district glowing pale blue, with forty small warm gold points of light scattered across it, steady and unmoving. Quiet, hopeful, ominous. High-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic.
--ar 16:9 --style anime
```

---

**Total:** 71 shots, 306 seconds of raw clip time.

*WelshDog x Claude — Hyperfocus Mode Series*
