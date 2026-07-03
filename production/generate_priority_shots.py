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
