#!/usr/bin/env python3
"""Generate the 6 priority Episode 1 keyframes via Vertex AI Imagen.

Usage:
    python production/generate_priority_shots.py [--project PROJECT_ID] [--only S6-05,...]

Auth comes from `gcloud auth print-access-token` — run `gcloud auth login` first.
Outputs land in art/generated/episode_01/<SHOT_ID>.png per the assembly guide.
"""

import argparse
import base64
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "art" / "generated" / "episode_01"

LOCATION = "us-central1"
# Try newest first; fall back if the project doesn't have access.
MODELS = [
    "imagen-4.0-generate-001",
    "imagen-3.0-generate-002",
    "imagegeneration@006",
]

STYLE_TAGS = (
    " high-energy shonen anime, cyberpunk neon palette, crisp line art, "
    "detailed background, cinematic atmosphere, glitch aesthetic, "
    "highly detailed, 4k, sharp focus, cinematic lighting"
)

# Anchor lines from art/character_consistency_pack.md v1.0
LYDRIX = (
    "Young male technopath, early 20s, lean build, dark streetwear with "
    "glowing circuit seam details, dark tech shades covering eyes, earphones in. "
)
# Canon hard rule: circuit glow ONLY in Hyperfocus Mode — calm shots use this.
LYDRIX_CALM = (
    "Young male technopath, early 20s, lean build, plain matte black "
    "streetwear hoodie with subtle dark circuit-pattern stitching that does "
    "NOT glow, powers dormant, no glowing lines anywhere on clothing or skin, "
    "dark tech shades covering eyes, earphones in. "
)
LYDRIX_HF = (
    "shades glowing electric blue, glowing circuit patterns across clothing, "
    "floating metal fragments and holographic system maps surrounding him. "
)
KAT = (
    "Young woman, confident strong build, practical workshop clothing with "
    "sleeves rolled up, paint marks on clothes, hair tied back loosely, "
    "carrying a tool. "
)
# Kat's look as established in the generated S10-02 — reuse for consistency.
KAT_V1 = (
    "Young woman, mid-20s, confident strong build, white shirt with rolled-up "
    "sleeves, blue work overalls with paint marks, red jacket tied around her "
    "waist, light headband, hair tied back loosely. "
)
BOLT = (
    "Small delivery robot, roughly human shaped, mismatched mechanical parts "
    "from different tech eras, battered delivery satchel on one shoulder, "
    "scratched silver-white casing with orange and yellow paint patches, small "
    "hand-painted lightning bolt on chest, two large round expressive "
    "cartoon-like optical eyes, small speaker grille mouth. "
)
# Calm Lydrix without any tech/glow vocabulary (see S2-03 note).
LYDRIX_PLAIN = (
    "Quiet young man, early 20s, lean build, short messy dark hair, plain "
    "matte black hoodie, opaque dark rectangular sunglasses, white earphones. "
)
KING_V1 = (
    "Tall imposing male villain, long dark coat with sharp angular lines and "
    "high collar, sleek dark visor band over his eyes with one cold glowing "
    "blue eye, calm cold expression, completely still. "
)
STATIC_KING = (
    "Tall imposing male villain, calm cold expression, long dark coat with "
    "sharp angular lines, high tech collar partially covering lower face, one "
    "glowing cold-blue eye visible through a sleek dark visor. "
)

SHOTS = {
    "S1-03": {
        "aspect": "16:9",
        "prompt": (
            "Anime title card design. Dark black background with faint glitching "
            "city grid lines. Clean white sans-serif tech font displaying: "
            '"NEXUS CITY. POPULATION: 8 MILLION." second line "THE GRID UPTIME: '
            '99.97%" third line "ANOMALY LOG: 1 INCIDENT — CLASSIFIED" in warning '
            "red. Glitch distortion effect on the text edges. Subtle neon blue "
            "grid lines underneath. Minimal, cinematic, anime opening title "
            "aesthetic." + STYLE_TAGS
        ),
    },
    # Clean-room prompt: "technopath"/"cyberpunk"/glow words make Imagen paint
    # circuit lines on him, which breaks the glow-only-in-Hyperfocus canon rule.
    "S2-03": {
        "aspect": "9:16",
        "prompt": (
            "Anime close-up portrait of a quiet young man, early 20s, short "
            "messy dark hair, lean face. Wearing a plain matte black hoodie and "
            "opaque dark rectangular sunglasses. White earphones in his ears. "
            "Calm guarded neutral expression, jaw subtly tight, holding "
            "composure — someone managing overwhelm with practiced control, "
            "calm on the surface, working hard underneath. Morning light from "
            "behind, blurred modern city buildings in the background. Cool blue "
            "and dark tones. Studio Trigger anime close-up aesthetic, crisp "
            "line art, sharp focus, cinematic lighting, highly detailed."
        ),
    },
    "S4-04": {
        "aspect": "9:16",
        "prompt": (
            "Anime close-up portrait, villain finally looking up from his "
            "thoughts. " + STATIC_KING + "Cold, calculating expression of quiet "
            "confidence and absolute certainty. Underground blue light on his "
            "face. Dark and silver tones, cold blue glow. Menacing and "
            "intelligent. Studio Trigger villain aesthetic." + STYLE_TAGS
        ),
    },
    "S6-05": {
        "aspect": "16:9",
        "prompt": (
            "Anime hero moment, full hyperfocus activation. " + LYDRIX + LYDRIX_HF
            + "Arms wide, surrounded by floating scrap metal assembling mid-air — "
            "construction material, cable conduit, drone chassis rotating and "
            "locking together with mechanical precision. Circuit lines pulsing "
            "from his hands outward. Expression locked in — intense, free, "
            "completely himself. Enormous dynamic composition, blue and white "
            "energy explosion outward from his body. City chaos frozen around "
            "him. Studio Trigger peak animation moment, cinematic anime hero "
            "shot." + STYLE_TAGS
        ),
    },
    "S10-02": {
        "aspect": "16:9",
        "prompt": (
            "Anime wide shot, quiet street at dusk outside a warm workshop. "
            'Above the shopfront a hand-painted wooden sign in English reads '
            '"MAKE IT WORK" in friendly brushed lettering. Warm glowing '
            "windows. " + LYDRIX_CALM + "He is "
            "walking past, directionless, post-crash exhaustion in his posture. "
            "In the workshop doorway: " + KAT + "watching him like she already "
            "knows who he is. The contrast: cool blue empty city street versus "
            "warm amber workshop light. Slice of life anime, the moment before "
            "everything changes." + STYLE_TAGS
        ),
    },
    "S1-02": {
        "aspect": "16:9",
        "prompt": (
            "Anime extreme close-up of a single glowing data node in a perfect "
            "digital grid. All surrounding nodes are calm blue. This one node "
            "flickers — a tiny pulse of wrong-coloured light, slightly too "
            "bright, slightly off-rhythm. Almost unnoticeable. Unsettling. "
            "Like something alive hiding in a machine. Dark blue background, "
            "single node with faint corrupted glow. Cyberpunk anime, tense "
            "close-up detail shot." + STYLE_TAGS
        ),
    },
    "S2-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime background environment, busy cyberpunk city main boulevard "
            "in morning light. Towering buildings with glowing Grid network "
            "lines on every surface. Massive advertising screens blasting "
            "bright content. Delivery drones in tight formation above. "
            "Hundreds of people flooding the pavement in morning commuter "
            "rush. Warm amber sunrise fighting against the cool blue neon of "
            "the city. Ghost in the Shell street scale, anime background art, "
            "incredibly detailed." + STYLE_TAGS
        ),
    },
    # Clean-room: calm Lydrix (see S2-03 note).
    "S2-05": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot. " + LYDRIX_PLAIN + "He has stepped off a busy "
            "morning pavement to let a group of office workers rush past. He "
            "stands at the edge, one hand lightly on the wall, head slightly "
            "down, taking a breath. The crowd streams past without noticing "
            "him. A small moment of self-regulation in a noisy world. Modern "
            "city morning light. Quiet, still energy in a busy scene. Slice "
            "of life anime, warm and cool contrast, crisp line art, sharp "
            "focus, cinematic lighting, highly detailed."
        ),
    },
    "S2-06": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot, busy city street in the morning. A woman ahead "
            "has dropped her bag and items have spilled across the pavement. "
            "Everyone around her steps over or past the items without helping. "
            "In the background, a " + LYDRIX_PLAIN.lower() + "has stopped "
            "walking and is already bending down to help gather the items — "
            "no hesitation, not looking at her face. Just doing it. Morning "
            "commuter chaos around them. Warm and cool city tones. Slice of "
            "life anime, quiet heroic beat, crisp line art, sharp focus, "
            "highly detailed."
        ),
    },
    "S3-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime interior background art, inside a warm creative workshop, "
            "daytime. Central workbench covered in tools, 3D printed figures, "
            "paint jars, wire and half-built gadgets. Walls packed with "
            "pegboards of tools, wooden shelves overflowing with handmade "
            "objects and experiments. Paint splatters on wooden floors and "
            "walls. Half a glass sculpture in a vice. A motorcycle engine "
            "next to children's toys on a bench. A worn armchair in the "
            "corner. Large front windows with cool blue city outside, warm "
            "golden amber glow inside. Studio Ghibli interior style, warm "
            "amber and orange tones, extremely detailed anime environment "
            "art, crisp line art, sharp focus."
        ),
    },
    "S3-02": {
        "aspect": "9:16",
        "prompt": (
            "Anime medium shot. " + KAT_V1 + "She is in her workshop on the "
            "phone, holding it against her shoulder, writing with an actual "
            "pen on actual paper — not a screen. Confident, relaxed, slight "
            "smirk. Warm workshop behind her: tools on walls, organised "
            "chaos. Warm amber and orange tones. Slice of life anime, Studio "
            "Ghibli warmth, crisp line art, sharp focus, highly detailed."
        ),
    },
    "S3-03": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot. " + BOLT + "He is rolling in through a warm "
            "workshop doorway, looking pleased with himself, satchel bouncing. "
            "Warm glowing workshop behind him with tools and paint everywhere. "
            "Animated, confident entry. Charming and loveable. Warm amber "
            "tones, Studio Ghibli warmth, crisp line art, sharp focus, highly "
            "detailed anime scene."
        ),
    },
    "S3-04": {
        "aspect": "1:1",
        "prompt": (
            "Anime extreme close-up of a small robot's two large round "
            "expressive optical eyes. The eyes show the specific energy of "
            "someone who has technically done nothing wrong and is very "
            "pleased about it. Warm workshop light reflected in the lenses. "
            "Warm amber and golden tones. Anime expression close-up, charming "
            "comedy beat, Studio Ghibli warmth, crisp line art."
        ),
    },
    "S3-05": {
        "aspect": "9:16",
        "prompt": (
            "Anime medium shot. " + BOLT + "He stands in a cosy built-for-him "
            "charging corner in a warm workshop, looking at it with genuine "
            "pride and ownership, large round eyes warm and happy. Above the "
            'corner a hand-painted wooden sign in English reads "BOLT\'S '
            'CORNER. KNOCK FIRST." and a lightning bolt symbol is painted on '
            "the wall. Warm amber lighting, cosy workshop detail. Studio "
            "Ghibli slice of life warmth, crisp line art, highly detailed."
        ),
    },
    "S4-03": {
        "aspect": "9:16",
        "prompt": (
            "Anime close-up, young chaotic female villain, face lit by the "
            "glow of a holoscreen she is actively hacking. Wild asymmetrical "
            "neon pink and green hair streaks. Wide unhinged grin — she has "
            "found the crack in the system and is loving every second of it. "
            "Blue code reflections on her face. Underground darkness behind "
            "her. Neon pink and electric green palette. Studio Trigger "
            "villain energy, expressive and dangerous." + STYLE_TAGS
        ),
    },
    "S5-03": {
        "aspect": "16:9",
        "prompt": (
            "Anime wide shot, city street level view showing a wave of system "
            "failure spreading outward from a central junction. Security "
            "doors slamming randomly. Lights dying in sequence. Drones "
            "veering off course. A visual representation of the Grid cascade "
            "failure spreading like a shockwave through the city "
            "infrastructure. People scattering. Cool blue tones going dark in "
            "sequence. Dynamic anime background art, disaster energy."
            + STYLE_TAGS
        ),
    },
    "S6-02": {
        "aspect": "16:9",
        "prompt": (
            "Anime point of view HUD shot, cyberpunk street seen through "
            "technopath perception. Normal street overlaid with a glowing "
            "system map. Red threads spreading from a single junction three "
            "blocks ahead — signal breaks, black holes where systems died, a "
            "cascading web of failure radiating outward. One blazing hot spot "
            "at the origin point. The pattern is clear and readable. Urgent, "
            "critical tech-sense overlay. Cool blue and red warning palette."
            + STYLE_TAGS
        ),
    },
    # Clean-room: pre-activation Lydrix (see S2-03 note).
    "S6-03": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot. " + LYDRIX_PLAIN + "One earphone out, hanging "
            "loose. He walks deliberately toward distant street chaos while "
            "everyone else runs the other way. His gaze methodically "
            "catalogues objects around him: construction scrap in a corner, "
            "torn signage, a broken service robot abandoned on the kerb, "
            "exposed cable conduit on a building edge. Calm in the face of "
            "spreading panic behind him. Purposeful energy, modern city "
            "street. Crisp line art, sharp focus, cinematic lighting, highly "
            "detailed anime scene."
        ),
    },
    "S6-06": {
        "aspect": "1:1",
        "prompt": (
            "Anime close-up, a hand-built bypass relay device — assembled "
            "from scrap metal, cable, and drone parts — being slotted by hand "
            "into a city junction panel. The device glows with stable blue "
            "light as it connects. Systems around it flickering back to life. "
            "Clean, precise, satisfying mechanical click moment. Cool blue "
            "and electric white light. Detail-focused anime close-up, "
            "resolution beat." + STYLE_TAGS
        ),
    },
    # Clean-room: the crash — power gone, so explicitly no glow anywhere.
    "S7-01": {
        "aspect": "9:16",
        "prompt": (
            "Anime medium shot. " + LYDRIX_PLAIN + "Utterly exhausted. Hands "
            "slightly shaking at his sides. Posture heavy, like the world "
            "just doubled in weight. Tired somewhere deeper than physical. "
            "Behind him a crowded city street rushes back in: people, bright "
            "screens, noise. Quiet devastating contrast, someone holding "
            "himself upright through willpower. Cool tones, crisp line art, "
            "sharp focus, cinematic lighting, highly detailed."
        ),
    },
    "S7-02": {
        "aspect": "16:9",
        "prompt": (
            "Anime shot from a character's point of view looking out at a "
            "city crowd. Several people have their phones up filming directly "
            "at the viewer. Some pointing. Some talking to each other with "
            "nervous expressions. One person on a phone call in the "
            "background, clearly reporting something. Being noticed, being "
            "documented, being discussed. Uncomfortable, observed. Warm city "
            "light on the crowd's faces, cool blue background. Crisp line "
            "art, sharp focus, highly detailed anime scene."
        ),
    },
    # Clean-room: calm Lydrix exit.
    "S7-03": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot from mid-distance. " + LYDRIX_PLAIN + "He is "
            "pulling his hood collar up and putting an earphone back in, "
            "turning away, already walking. The crowd behind him still buzzes "
            "with activity, people still filming where he was. He moves away "
            "with quiet deliberate speed — not running, but already gone, "
            "disappearing into the crowd. Cool blue city tones. Slice of "
            "life anime, quiet exit beat, crisp line art, sharp focus, "
            "highly detailed."
        ),
    },
    # Canon: exactly five villains — count them in review (see S4-02 note).
    "S8-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot, a villain crew of exactly five gathered "
            "around glowing holoscreen feeds showing shaky footage of a city "
            "junction incident. From left to right: a chaotic hacker with "
            "neon pink and green hair leaning in, rewinding and replaying "
            "with visible excitement; an elegant woman in a layered cyber "
            "coat standing back with arms folded, analytical; centre, " +
            KING_V1.lower() + "watching with unreadable expression; a single "
            "featureless shadow figure perfectly still; and a large heavy "
            "brute with mechanical arms, impatient. No other people. "
            "Underground blue light on all their faces. Corrupted neon and "
            "dark palette. Villain reaction scene, tense dynamic."
            + STYLE_TAGS
        ),
    },
    "S8-02": {
        "aspect": "9:16",
        "prompt": (
            "Anime close-up, chaotic female villain leaning in close to a "
            "holoscreen, face lit with fascinated delight. Wild asymmetrical "
            "neon pink and electric green hair framing the shot. Wide eyes "
            "and wide grin — the expression of someone who has just found a "
            "new obsession. One finger on the screen, pausing footage. "
            "Electric and dangerous energy. Neon palette, underground blue "
            "light." + STYLE_TAGS
        ),
    },
    "S8-03": {
        "aspect": "9:16",
        "prompt": (
            "Anime close-up. " + KING_V1 + "He stands close to a holoscreen "
            "displaying a paused frame of a young man in dark sunglasses and "
            "black hoodie caught mid-motion at a city junction. The villain "
            "studies the face on screen — unreadable, calculating, quietly "
            "fascinated. His one glowing blue eye reflected in the screen "
            "light. Dark, cold, intelligent. Studio Trigger villain "
            "aesthetic." + STYLE_TAGS
        ),
    },
    "S9-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot. " + KAT_V1 + "She sits at a workbench in her "
            "warm workshop, watching shaky footage on an old battered tablet. "
            "On the small screen: a blurry figure at a city junction with "
            "scrap metal rising around them. She watches with quiet focus, "
            "leaning in slightly, expression shifting from curious to "
            "certain. Warm workshop behind her, tool-covered walls. Warm "
            "amber tones, intimate slice of life energy, crisp line art, "
            "sharp focus, highly detailed."
        ),
    },
    "S9-02": {
        "aspect": "9:16",
        "prompt": (
            "Anime close-up. " + KAT_V1 + "Her face in warm workshop light, "
            "watching something off-screen. Expression: certain, quiet, "
            "interested. Not awe — recognition. The face of someone who has "
            "just made a decision. Warm amber light, tools and materials "
            "softly visible behind her. Slice of life anime, emotionally "
            "loaded quiet moment, crisp line art, sharp focus, highly "
            "detailed."
        ),
    },
    # Clean-room: calm Lydrix.
    "S10-03": {
        "aspect": "9:16",
        "prompt": (
            "Anime medium shot from a side angle. " + LYDRIX_PLAIN + "Stopped "
            "on a quiet dusk street, one earphone pulled out and hanging "
            "loose. Looking towards a warm glowing doorway off-screen, "
            "expression carefully neutral. Exhaustion visible in his "
            "posture. The city behind him cold and busy. He is standing "
            "still for the first time all day. Quiet loaded beat, dusk "
            "light, crisp line art, sharp focus, highly detailed anime "
            "scene."
        ),
    },
    "S10-04": {
        "aspect": "9:16",
        "prompt": (
            "Anime close-up at dusk. " + LYDRIX_PLAIN + "Behind him, the cold "
            "blue city. In front, warm amber light from a workshop window "
            "reflected subtly on his face and sunglasses. Expression: "
            "controlled, but something underneath — tiredness, recognition "
            "of something safe. The most human he has looked all day. Quiet, "
            "intimate close-up, crisp line art, soft warm rim light, highly "
            "detailed."
        ),
    },
    # Clean-room: Lydrix indoors, warm scene.
    "S11-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime interior establishing shot, warm workshop in the evening — "
            "beautiful chaos of tools, works in progress on every surface, "
            "paint splatters, warmth. Near a workbench stands a " +
            LYDRIX_PLAIN.lower() + "slightly rigid, taking in the "
            "environment like he is cataloguing everything simultaneously. "
            "Warm amber tones, Studio Ghibli interior, two people learning "
            "to share a space. Crisp line art, sharp focus, extremely "
            "detailed anime environment."
        ),
    },
    "S11-02": {
        "aspect": "1:1",
        "prompt": (
            "Anime close-up, a hand in a dark hoodie sleeve picking a wrench "
            "off a workshop floor and placing it precisely on the correct "
            "hook on a pegboard wall. No hesitation. Just doing it. Warm "
            "cluttered workshop background, amber light. Detail-focused, dry "
            "comedy energy. Crisp line art, sharp focus, highly detailed "
            "anime insert shot."
        ),
    },
    "S11-03": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot. " + KAT_V1 + "She is mid-search in her warm "
            "cluttered workshop, pulling things aside, checking under "
            "sketches, muttering, hunting for a missing tool. Confident "
            "chaos energy — she absolutely has a system, this IS the system. "
            "Warm messy workshop around her. Warm amber tones, expressive "
            "comedic energy. Slice of life anime, crisp line art, sharp "
            "focus, highly detailed."
        ),
    },
    "S11-04": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot, comedy beat in a warm workshop. " + KAT_V1 +
            "She is mid-reaction, pointing indignantly at a " +
            LYDRIX_PLAIN.lower() + "who is quietly and methodically "
            "reorganising her shelves. Her expression: absolute indignation "
            "fighting really hard not to find this useful. She is pointing. "
            "He is not stopping. Warm workshop behind them. Expressive anime "
            "faces, Studio Ghibli slice of life warmth with attitude, crisp "
            "line art, highly detailed."
        ),
    },
    "S11-05": {
        "aspect": "1:1",
        "prompt": (
            "Anime extreme close-up, a small robot's two large round "
            "expressive optical eyes in a warm workshop corner. The eyes are "
            "doing the anime equivalent of desperately suppressing laughter "
            "and absolutely losing the battle internally. Warm amber "
            "workshop light reflected in the lenses. Comedy reaction shot, "
            "pure warmth and charm, Studio Ghibli expression energy, crisp "
            "line art."
        ),
    },
    # Clean-room: deadpan Lydrix.
    "S11-06": {
        "aspect": "9:16",
        "prompt": (
            "Anime medium shot in a warm workshop. " + LYDRIX_PLAIN + "He is "
            "stepping deliberately away from a red toolbox on a bench. "
            "Expression perfectly neutral — he is absolutely not going to "
            "touch it, he has been told not to touch it. But his head is "
            "still angled towards it. Warm amber workshop behind him. "
            "Perfectly dry deadpan anime comedy energy, crisp line art, "
            "sharp focus, highly detailed."
        ),
    },
    # Canon: exactly two figures — King + Null.
    "S12-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot, exactly two villain figures alone in an "
            "empty underground data room. " + KING_V1 + "He reviews a small "
            "dossier on a small handheld holographic device — abstract "
            "glowing data readouts only, no readable text. Beside him, nearly "
            "invisible, a single featureless person-shaped shadow figure "
            "stands in perfect stillness, waiting. Nobody else in the room. "
            "Underground blue light, cables and corrupted screens in the "
            "background. Cold and dangerous intimacy. Dark tones."
            + STYLE_TAGS
        ),
    },
    "S1-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime abstract digital space establishing shot. Vast luminous "
            "network of interconnected nodes and pathways stretching to "
            "infinity. Glowing blue and cyan grid lines flowing like liquid "
            "light. Every node pulsing with perfect steady rhythm. Clean, "
            "pristine, beautiful. No humans, pure data architecture. Deep blue "
            "and cyan on black. Ethereal, god-like perspective, zoomed out. "
            "Cyberpunk anime background art, cinematic wide." + STYLE_TAGS
        ),
    },
    # Clean-room: calm Lydrix — no technopath/glow words (see S2-03 note).
    "S2-02": {
        "aspect": "9:16",
        "prompt": (
            "Anime medium shot, quiet young man seen from behind moving "
            "through a dense city crowd at morning rush. Lean build, plain "
            "matte black hooded jacket, short messy dark hair, white earphone "
            "cables visible, dark sunglasses arms visible from behind. He "
            "moves fluidly through the crowd like water around stones — "
            "deliberate, controlled. Other commuters busy around him, tall "
            "modern buildings with big advertising screens above. Morning "
            "city light. Cool blue and dark urban tones. Studio Trigger "
            "aesthetic, crisp line art, sharp focus, cinematic lighting, "
            "highly detailed."
        ),
    },
    "S2-04": {
        "aspect": "16:9",
        "prompt": (
            "Anime point of view shot, cyberpunk city street seen through a "
            "technopath's perception. Normal street scene underneath but "
            "overlaid with a superimposed data layer — every person "
            "surrounded by a faint aura of data signals, every device "
            "emitting a visible frequency line, buildings showing their Grid "
            "connections as thin glowing threads. The whole city is screaming "
            "in code. Overwhelming but structured. Cool blue UI lines on warm "
            "city background. Cyberpunk anime HUD aesthetic." + STYLE_TAGS
        ),
    },
    "S4-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime villain environment establishing shot. Underground tunnel "
            "network beneath a cyberpunk city. Walls completely covered in "
            "illegal data feeds — live holographic streams of every city "
            "camera and sensor. Dark, damp, oppressive. Faint corrupted Grid "
            "signal flickering on broken screens. Cables everywhere, makeshift "
            "blue and purple lighting. Five silhouettes visible in the space — "
            "seated, standing, looming, hiding. Dark green, black and "
            "corrupted neon palette. Atmospheric and dangerous." + STYLE_TAGS
        ),
    },
    # Canon: The Static is EXACTLY five members — count them in review.
    "S4-02": {
        "aspect": "16:9",
        "prompt": (
            "Anime villain team lineup of exactly five villains standing in a "
            "row in an underground data-filled lair. From left to right: "
            "first, a young chaotic hacker cross-legged on a server rack with "
            "wild asymmetrical neon pink and green hair, grinning at a "
            "holoscreen. Second, a single ghost-like silhouette half-hidden "
            "in darkness, featureless, like a person-shaped hole in the "
            "scene. Third and centre, the leader: tall imposing male seated "
            "on a throne of server hardware, long angular dark coat with high "
            "collar, sleek smooth rounded dark visor with one cold glowing "
            "blue eye, no helmet, completely still. Fourth, an elegant young "
            "woman in a layered cyber coat with wired jewellery on her "
            "fingers, arms folded, watching. Fifth, a large heavy brute with "
            "mechanical augmented arms and an impatient posture. No other "
            "people anywhere in the scene. Dramatic moody underground "
            "lighting, corrupted neon palette. Studio Trigger villain scene "
            "aesthetic." + STYLE_TAGS
        ),
    },
    "S5-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime wide street shot, busy cyberpunk city main boulevard, "
            "daytime. Everything normal for one moment — then a traffic light "
            "glitches, turns red-green-dead. A delivery drone clips a building "
            "corner and sparks. Shop display screens go black one after "
            "another in sequence. People's phones die simultaneously. The "
            "cascade spreading outward visually from one point. Panic "
            "beginning at the edges of the crowd. Cool blue and neon palette, "
            "sudden energy shift. Dynamic anime background art." + STYLE_TAGS
        ),
    },
    "S5-02": {
        "aspect": "16:9",
        "prompt": (
            "Anime medium shot, a large transit bus stopped dead in the middle "
            "of a busy cyberpunk city road. Passengers inside visible through "
            "glass panels — panicking, hammering on doors and windows. Doors "
            "sealed shut, panel lights dead. People outside looking in "
            "helplessly. Chaos spreading in the background. Daytime city "
            "light, tense urgent energy. Anime scene, cinematic composition, "
            "people in danger beat." + STYLE_TAGS
        ),
    },
    # Clean-room: calm Lydrix — no technopath/glow words (see S2-03 note).
    "S6-01": {
        "aspect": "9:16",
        "prompt": (
            "Anime medium shot, quiet young man frozen mid-step on a city "
            "pavement. Plain matte black hooded jacket, short messy dark "
            "hair, opaque dark sunglasses, white earphones in. He has stopped "
            "completely — body language suddenly still, head slightly tilted, "
            "sensing something wrong that nobody else has noticed yet. Behind "
            "him the street is starting to go wrong: a traffic signal dead, "
            "people looking at dead phones, confusion beginning. Tense, "
            "quiet, loaded moment before action. Cool blue city tones. Studio "
            "Trigger aesthetic, crisp line art, sharp focus, cinematic "
            "lighting, highly detailed."
        ),
    },
    "S6-04": {
        "aspect": "16:9",
        "prompt": (
            "Anime wide shot, a lone young man in plain dark streetwear and "
            "dark sunglasses standing completely still at the centre of a "
            "failing city junction. Stopped bus behind him, crowd panicking to "
            "either side, dead traffic lights and dark screens around him. One "
            "deep breath visible in the posture. The eye of the storm. "
            "Dramatic wide composition, cool blue city chaos framing one calm "
            "central figure. Studio Trigger composition aesthetic, cinematic, "
            "crisp line art, sharp focus, highly detailed."
        ),
    },
    "S6-07": {
        "aspect": "16:9",
        "prompt": (
            "Anime wide shot, city junction at night. Bus doors opening, "
            "lights clicking back on in sequence, drones returning to "
            "formation, security doors releasing. The cascade failure "
            "reversing outward from one point. The crowd going from panic to "
            "stillness. Cool blue Grid lines restoring across buildings in "
            "sequence. One small figure standing at the centre, hands lowered, "
            "posture slightly dropped. Wide relief shot. Anime background "
            "environment art, restoration energy." + STYLE_TAGS
        ),
    },
    "S10-01": {
        "aspect": "16:9",
        "prompt": (
            "Anime environment establishing shot, small independent workshop "
            "on a quiet cyberpunk city street at dusk. Above the door a "
            'hand-painted wooden sign in English reads "MAKE IT WORK" in '
            "friendly brushed lettering. Warm amber and orange glowing light "
            "spilling through windows, tools and art pieces visible inside. "
            "Potted plants near the door. Cool blue and purple dusk sky and "
            "neon city behind it — the warm shop glowing like a beacon in the "
            "cold. Studio Ghibli warmth meets cyberpunk city." + STYLE_TAGS
        ),
    },
    "S12-02": {
        "aspect": "16:9",
        "prompt": (
            "Anime long shot, imposing villain figure in a long angular dark "
            "coat seen from behind, standing facing a massive screen showing a "
            "live holographic map of an entire city. The city's Grid visible "
            "as glowing blue network lines spreading across the map. He is "
            "utterly still, looking at the whole city, thinking. One small "
            "detail: in one quiet district of the map, a single warm amber "
            "light dot glowing among the cold blue — a workshop. Vast and "
            "cold underground space around him. Cyberpunk anime, "
            "philosophical villain beat." + STYLE_TAGS
        ),
    },
    "S12-03": {
        "aspect": "9:16",
        "prompt": (
            "Anime close-up, villain leader's face in near-darkness. "
            + STATIC_KING + "Expression of someone who understands more than he "
            "lets on — almost grudging respect mixed with absolute certainty "
            "about what comes next. Dark tones, single cold blue eye glow. Fade "
            "to black composition. Studio Trigger villain close-up, "
            "season-setting final beat." + STYLE_TAGS
        ),
    },
}


def get_token() -> str:
    return subprocess.run(
        ["gcloud", "auth", "print-access-token"],
        capture_output=True, text=True, check=True, shell=(sys.platform == "win32"),
    ).stdout.strip()


def get_project(cli_project: str | None) -> str:
    if cli_project:
        return cli_project
    out = subprocess.run(
        ["gcloud", "config", "get-value", "project"],
        capture_output=True, text=True, check=True, shell=(sys.platform == "win32"),
    ).stdout.strip()
    if not out or out == "(unset)":
        sys.exit("No project set. Run: gcloud config set project YOUR_PROJECT_ID")
    return out


def generate(project: str, token: str, model: str, prompt: str, aspect: str) -> bytes:
    url = (
        f"https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{project}"
        f"/locations/{LOCATION}/publishers/google/models/{model}:predict"
    )
    body = json.dumps({
        "instances": [{"prompt": prompt}],
        "parameters": {"sampleCount": 1, "aspectRatio": aspect},
    }).encode()
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    })
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.load(resp)
    preds = data.get("predictions") or []
    if not preds or "bytesBase64Encoded" not in preds[0]:
        raise RuntimeError(f"No image in response: {json.dumps(data)[:500]}")
    return base64.b64decode(preds[0]["bytesBase64Encoded"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project")
    ap.add_argument("--only", help="comma-separated shot IDs, e.g. S6-05,S2-03")
    args = ap.parse_args()

    project = get_project(args.project)
    token = get_token()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    wanted = list(SHOTS) if not args.only else [s.strip() for s in args.only.split(",")]
    model_in_use = None
    results = []

    for shot_id in wanted:
        shot = SHOTS[shot_id]
        out_path = OUT_DIR / f"{shot_id}.png"
        print(f"⚡ {shot_id} ({shot['aspect']}) ...", flush=True)
        models = [model_in_use] if model_in_use else MODELS
        for model in models:
            try:
                png = generate(project, token, model, shot["prompt"], shot["aspect"])
                out_path.write_bytes(png)
                model_in_use = model
                print(f"   ✅ saved {out_path.relative_to(REPO_ROOT)} ({len(png)//1024} KB, {model})")
                results.append((shot_id, "ok"))
                break
            except urllib.error.HTTPError as e:
                detail = e.read().decode(errors="replace")[:300]
                print(f"   ⚠️ {model}: HTTP {e.code} — {detail}")
                if e.code in (403, 404):
                    continue  # model not available → try next
                results.append((shot_id, f"HTTP {e.code}"))
                break
        else:
            results.append((shot_id, "no model available"))
        time.sleep(2)

    print("\n=== RUN SUMMARY ===")
    for shot_id, status in results:
        print(f"  {shot_id}: {status}")


if __name__ == "__main__":
    main()
