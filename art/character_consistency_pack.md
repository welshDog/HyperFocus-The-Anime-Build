# Hyperfocus Mode — Character Consistency Pack
## Canonical generation prompts — v1.0

**Purpose:** ONE locked prompt block per character and location. Every keyframe, clip, and piece of promo art starts from these blocks so Lydrix looks like Lydrix in shot 1 and shot 39.

**How to use:**
1. Generate the **character sheet prompt** first → this becomes the reference image.
2. Keep that reference loaded (image prompt / reference feature / seed lock) for EVERY shot featuring that character.
3. When writing a scene prompt, paste the character's **anchor line** verbatim, then add the scene around it. Never re-describe the character from memory.
4. If a design change is ever approved, bump the version (v1.0 → v1.1) and note what changed. Old versions stay in this file.

**Global style tags (append to every prompt):**
```
high-energy shonen anime, cyberpunk neon palette, crisp line art, detailed background, cinematic atmosphere, glitch aesthetic
```

**Model suffixes:**
- Midjourney Niji: `--niji 6 --stylize 500 --ar 16:9`
- Stable Diffusion: `highly detailed, 4k, sharp focus, cinematic lighting`
- Flux: `cinematic, hyperdetailed, vibrant colours`
- Imagen / Vertex AI: append style tags as plain text, 16:9 output

---

## 🦸 HEROES

### Lydrix — v1.0

**Anchor line (paste into every Lydrix shot):**
```
Young male technopath, early 20s, lean build, dark streetwear with glowing circuit seam details, dark tech shades covering eyes, earphones in, quiet guarded expression
```
**Hyperfocus Mode variant — add ONLY when activated:**
```
shades glowing electric blue, glowing circuit patterns across clothing, floating metal fragments and holographic system maps surrounding him, sound wave lines fading around his head, intense focused expression
```
**Hard rules:** shades ALWAYS on. Circuit glow ONLY in Hyperfocus Mode. Never smiling for crowds. Palette: cool blue and dark tones.

> ⚠️ **Generation gotcha (proven on Imagen 4):** for CALM (non-Hyperfocus) Lydrix shots, do NOT use the words "technopath", "cyberpunk", "glitch", or any glow vocabulary — even as negations ("no glowing lines" still produces glowing lines). Write a clean-room prompt: "quiet young man, plain matte black hoodie, opaque dark sunglasses, white earphones". See the working S2-03 prompt in `../production/generate_priority_shots.py`.

**Character sheet prompt:**
```
Anime character sheet, white background, multiple angles. Young male technopath, early 20s. Dark streetwear with glowing circuit seams. Dark tech shades. Earphones. Lean build. Front, side, and back view. Expression sheet showing calm, focused, hyperfocus mode activated. Cyberpunk anime style, cool blue and dark tones.
--ar 16:9 --style anime
```

---

### Kat — v1.0

**Anchor line:**
```
Young woman, confident strong build, practical workshop clothing with sleeves rolled up, paint marks and workshop dust on clothes, hair tied back loosely, strong posture, slight smirk, carrying a tool or sketch
```
**Hard rules:** always mid-project energy — hands busy or carrying something. Palette: warm orange, amber, earthy tones. Warm light follows her.

**Character sheet prompt:**
```
Anime character sheet, white background, multiple angles. Young woman, confident build. Workshop clothes with paint marks. Hair tied back. Front, side, and back view. Expression sheet showing bold, caring, blunt, and laughing. Warm colour palette, orange and earthy tones.
--ar 16:9 --style anime
```

---

### Bolt — v1.0

**Anchor line:**
```
Small delivery robot, roughly human shaped, mismatched mechanical parts from different tech eras, battered delivery satchel on one shoulder, scratched silver-white casing with orange and yellow paint patches, small hand-painted lightning bolt on chest, two large round expressive cartoon-like optical eyes, small speaker grille mouth, slight wobble on the left side
```
**Hard rules:** eyes are the emotion — big, round, expressive. Lightning bolt always visible on chest. Warm and loveable against cold city backgrounds.

**Character sheet prompt:**
```
Anime character sheet, white background, multiple angles. Small delivery robot, mismatched mechanical parts, battered satchel, large expressive round eyes, lightning bolt on chest, orange and yellow paint patches on silver casing. Front, side, and back view. Expression sheet showing enthusiastic, determined, concerned, and warmly happy. Worn silver, orange and yellow palette.
--ar 16:9 --style anime
```

---

## 😈 THE STATIC — VILLAIN CREW

### Static King — v1.0

**Anchor line:**
```
Tall imposing male figure, calm cold expression, long dark coat with sharp angular lines, high tech collar partially covering lower face, one glowing cold-blue eye visible through a sleek dark visor, standing perfectly still, commanding presence
```
**Hard rules:** never rushed, never loud. Stillness = threat. Palette: black, silver, cold blue.

**Character sheet prompt:**
```
Anime villain character sheet, white background, multiple angles. Tall male figure, long dark coat with sharp angular lines, high tech collar, dark visor with one glowing blue eye. Front, side, and back view. Expression sheet showing calm, calculating, cold amusement. Black, silver, and cold blue palette.
--ar 16:9 --style anime
```

---

### Glitch — v1.0

**Anchor line:**
```
Slim fast-looking chaotic figure, mismatched hooded jacket with tech panel patches, asymmetrical hair with neon pink and electric green streaks, gloves with flickering screen-like light patterns, laughing unpredictable expression
```
**Hard rules:** always mid-motion or mid-laugh. Background carries static noise and duplicated signal ghosts. Palette: neon pink, purple, electric green, white static.

---

### ByteWitch — v1.0

**Anchor line:**
```
Stylish eerie young woman, layered cyber fashion coat, sleek hair with metallic clip accents, eyes that look like glowing screens with code reflections, fingers covered in rings and delicate wires, calm calculating expression
```
**Hard rules:** elegant but dangerous — never messy, never rushed. Palette: violet, cyan, dark grey, digital glow.

---

### Null — v1.0

**Anchor line:**
```
Person-shaped absence, minimal dark clothing, plain featureless mask or shadowed hood, no visible tech glow, no reflections, moving like a silence in the frame
```
**Hard rules:** the LEAST detailed figure in any shot — a hole in the scene. All signal/glow effects DIE near him. Palette: deep black, dull grey, muted red.

---

### Overclock — v1.0

**Anchor line:**
```
Big heavy build, heavy cyber-street gear, exposed mechanical parts, boosted augmented limbs, machine scars, aggressive loud energy, heat shimmer and sparks around augmentations
```
**Hard rules:** always physically dominant in frame. Nearby tech looks overheated/degraded. Palette: red, orange, black, burnt metal.

---

## 🏙️ LOCATIONS

### Make It Work (Kat's workshop) — v1.0

**Anchor line:**
```
Warm cluttered creative workshop, paint everywhere, half-finished 3D prints on shelves, glass pieces catching light, tools covering every wall, sketches pinned across every surface, worn armchair in the corner, small robot charging corner with a lightning bolt sticker, warm amber glow
```
**Hard rules:** NO screens, NO Grid lines, NO neon inside — this is the one un-hackable place. Warm amber vs the city's cold blue. Hand-painted signs and warm glowing windows on the exterior.

---

### Nexus City / The Grid — v1.0

**Anchor line:**
```
Dense neon cyberpunk metropolis, towering buildings with glowing Grid network lines on every surface, massive advertising screens, delivery drones in formation, rain-slicked streets, data-screens everywhere, cool blue and cyan palette
```
**Hard rules:** The Grid reads as veins of light on every building. Corruption = wrong-coloured flicker in the blue. The Sprawl district is dimmer, quieter, more human — the transition zone toward Make It Work's warm light.

---

## ✅ Consistency Checklist (before any generation run)

- [ ] Character sheets generated and saved to `art/images/characters/`
- [ ] Reference images loaded before every character shot
- [ ] Anchor lines pasted verbatim — not paraphrased
- [ ] Lydrix circuit glow only in Hyperfocus shots
- [ ] Make It Work = warm amber, zero neon
- [ ] Shot saved with exact shot ID (e.g. `S6-05.png`)

---

*WelshDog — Hyperfocus Mode Series · Pack v1.0*
