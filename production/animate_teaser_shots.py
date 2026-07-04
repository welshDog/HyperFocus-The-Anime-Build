#!/usr/bin/env python3
"""Animate the 17 teaser keyframes via Vertex AI Veo (image-to-video).

Usage:
    python production/animate_teaser_shots.py [--project PROJECT_ID] [--only S6-05,...]

Reads keyframes from art/generated/episode_01/<ID>.png, applies the motion
direction from video/episode_01_motion_notes.md, and writes clips to
video/clips/episode_01/<ID>.mp4 per the assembly guide.

Auth comes from `gcloud auth print-access-token`.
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
IMG_DIR = REPO_ROOT / "art" / "generated" / "episode_01"
OUT_DIR = REPO_ROOT / "video" / "clips" / "episode_01"

LOCATION = "us-central1"
# Newest/cheapest first; fall back if the project doesn't have access.
MODELS = [
    "veo-3.1-fast-generate-001",
    "veo-3.1-fast-generate-preview",
    "veo-3.0-fast-generate-001",
    "veo-3.0-generate-001",
    "veo-2.0-generate-001",
]
MAX_ACTIVE = 4          # concurrent long-running operations
POLL_SECONDS = 15
OP_TIMEOUT = 900        # per-clip generation timeout
MAX_SHOT_RETRIES = 4    # re-queues per shot after server load-kills (code 8)

STYLE = (
    " Anime style, clean 2D cel animation feel, smooth 24fps motion, "
    "consistent character design, no morphing, no camera shake unless directed."
)

PORTRAIT_SHOTS = {"S2-02", "S2-03", "S3-02", "S3-05", "S4-03", "S4-04",
                  "S6-01", "S7-01", "S8-02", "S8-03", "S9-02", "S10-03",
                  "S10-04", "S11-06", "S12-03"}

# Motion direction from video/episode_01_motion_notes.md.
# durations: Veo 3.x accepts 4/6/8s; Veo 2 accepts 5-8s (mapped at request time).
# 1:1 keyframes (S3-04, S6-06, S11-02, S11-05) render 16:9 — Veo has no 1:1.
SHOTS = {
    "S1-02": (4, "Slow zoom into the single corrupted node on the glowing grid. The node flickers with one-frame glitch pops and a slight chromatic tear while everything around it stays calm and steady. Unease, something tiny but wrong." + STYLE),
    "S1-03": (4, "Static title card frame. Glitch flicker and scanline distortion ripple across the text. The red CLASSIFIED line pulses like a warning. Hard anime cold-open energy, minimal motion otherwise." + STYLE),
    "S2-01": (4, "Lateral tracking shot drifting across the crowded morning boulevard. Layered parallax: advertising screens flicker, drones drift overhead in formation, commuters flow like machinery. The city as overwhelming, beautiful noise." + STYLE),
    "S2-05": (4, "Camera eases sideways with the young man as he steps to the edge of the pavement, one hand on the wall, head down, taking a breath. The crowd streaks past faster than him, slightly blurred. A quiet self-regulation beat inside the rush." + STYLE),
    "S2-06": (4, "Slight tilt down as spilled items settle on the pavement, then the frame holds as the young man in black quietly enters and kneels to help gather them. Everyone else keeps walking past. Understated, kind, no drama." + STYLE),
    "S3-01": (6, "Slow pan across the warm workshop interior from left to right. Tiny living details animate: dust motes in the window light, a hanging tool swaying gently, warm lamplight flickering. The room feels alive and loved." + STYLE),
    "S3-02": (4, "Gentle push-in on the woman as she writes on paper with the phone held to her shoulder. Her pen moves, her head tilts slightly, a small smirk forms. Warm, confident, practical energy." + STYLE),
    "S3-03": (4, "Dolly alongside the small robot as he rolls in through the doorway, satchel bouncing, a tiny wobble in his stride. He looks proud of himself. Charming, bouncy entrance full of personality." + STYLE),
    "S3-04": (4, "Minimal push-in on the robot's huge round optical eyes. A tiny blink, warm light reflections shifting in the lenses, the smile widening a fraction. Pure comedy beat held on the eyes." + STYLE),
    "S3-05": (4, "Tiny upward tilt revealing the hand-painted sign, then settling back down on the small robot standing proud in his corner. His charging light pulses softly. Cosy, warm micro-beat." + STYLE),
    "S4-03": (4, "Slight slow arc move around the grinning hacker's face as code reflections crawl across her skin. Her eyes flick across the holoscreen, grin widening. Playful menace, kinetic energy under the stillness." + STYLE),
    "S5-03": (4, "Wide static frame while the failure wave propagates outward through the street: lights die in sequence, security doors slam, drones veer off course, people scatter. A visible shockwave of systems going dark." + STYLE),
    "S6-02": (4, "POV drift forward toward the origin point of the cascade map. Red threads pulse outward, black dead zones bloom where systems die, the hot spot blazes brighter. Urgent readable pattern." + STYLE),
    "S6-03": (4, "Side tracking shot as the young man strides toward the chaos while everyone else flees the other way. His head turns methodically, cataloguing scrap, signage, the broken droid, cable conduit. Purposeful, calm forward motion." + STYLE),
    "S6-06": (4, "Tight insert: the hand slots the scrap-built relay into the junction panel. Sparks settle, the blue glow stabilises, surrounding lights flicker back to life. One clean, satisfying mechanical click of a moment." + STYLE),
    "S7-01": (4, "Slow heavy push-in on the exhausted young man. His hands tremble slightly at his sides, shoulders sinking, breath visible. The crowd and screens behind him feel too loud, too bright, pressing in. The cost after the power." + STYLE),
    "S7-02": (4, "Unsteady POV sway looking out at the crowd. Phone screens rise into frame one after another, faces point and murmur, focus shifts nervously between them. Uncomfortable, observed, exposed." + STYLE),
    "S7-03": (4, "Hold the frame as the young man turns, pulls his hood up and slips into the crowd, moving away with quiet deliberate speed. The crowd keeps buzzing where he was. He is simply gone. Anti-hero exit, no celebration." + STYLE),
    "S8-01": (4, "Slow pan across the five villains' faces lit by looping replay footage. Screen flicker plays over their skin: the hacker leans in excited, the elegant woman analyses, the brute shifts impatiently, the shadow stays frozen, the leader watches unreadable." + STYLE),
    "S8-02": (4, "Small push-in as the hacker's finger freezes the frame on the holoscreen and her grin widens further. Code light dances on her face. The exact moment an obsession is born." + STYLE),
    "S8-03": (4, "Slow push-in from profile toward the villain's eye line as he studies the paused face on the screen. The screen light reflects off his visor, his one blue eye glowing steadily brighter. A hunter recognising a worthy target." + STYLE),
    "S9-01": (4, "Over-shoulder push-in toward the old tablet as shaky junction footage loops on the small screen. The woman leans in slightly, elbow on the bench. Warm workshop light, quiet focus." + STYLE),
    "S9-02": (4, "Tiny push-in only. Her eyes sharpen, her expression settles into certainty — a decision being made before any words. Warm light, intimate stillness." + STYLE),
    "S10-03": (4, "Slight push-in from the side angle. The key action: he pulls one earphone out and lets it hang. He looks toward the warm doorway light off-screen and does not move away. The first true pause of his day." + STYLE),
    "S10-04": (4, "Intimate close push-in as warm window light creeps across his face and sunglasses, replacing the cold blue of the city. Something in his expression softens by a single degree. Safety landing before words do." + STYLE),
    "S11-01": (4, "Slow pan through the warm evening workshop, landing on the young man standing rigid by the workbench, visibly cataloguing everything at once. Busy background detail, soft ambient motion, warm amber light." + STYLE),
    "S11-02": (4, "Quick clean insert: the hand lifts the wrench from the floor and places it precisely on its hook. Exact, decisive motion, then stillness. One-shot deadpan character joke." + STYLE),
    "S11-03": (4, "Quick lateral moves following the woman as she hunts through the workshop, pulling things aside, checking under sketches, muttering. Objects shift everywhere. Confident chaos in motion." + STYLE),
    "S11-04": (4, "Slight snap push-in for comedy emphasis as the woman points in indignation, holding the pose, mouth mid-outburst. Behind her the young man keeps calmly reorganising the shelf without pausing. Big comedy beat." + STYLE),
    "S11-05": (4, "Almost static close-up on the robot's huge round eyes. Micro eye-shape changes — the anime equivalent of desperately suppressing laughter and losing. A tiny mechanical shiver. Reaction-shot punchline." + STYLE),
    "S11-06": (4, "Hold the frame as the young man steps back from the red toolbox, perfectly neutral, while it stays ominously in the foreground. His head stays angled toward it a beat too long. Deadpan exit button." + STYLE),
    "S12-01": (4, "Slow lateral creep across the empty data room. The leader reviews the glowing dossier device in his hands; beside him the shadow figure stands perfectly still. Screens flicker faintly. Cold, quiet threat." + STYLE),
    "S1-01": (4, "Slow steady camera push forward through the luminous data grid. A subtle pulse ripple travels through the glowing nodes in rhythm. Perfect, calm, pristine digital world." + STYLE),
    "S2-02": (4, "Follow camera from behind with a gentle handheld sway as the young man in the black hoodie walks forward. The crowd flows and parts around him naturally. He moves deliberately, controlled, unhurried." + STYLE),
    "S2-03": (4, "Very slow push-in on his face. He stays almost perfectly still, jaw tight, holding composure. The blurred city background blooms and drifts slightly behind him, hinting at overstimulation." + STYLE),
    "S2-04": (4, "Slight slow drift forward through the street. The holographic UI overlays shimmer and flow: data auras around people pulse gently, signal lines animate along buildings, readouts flicker. The people walk normally." + STYLE),
    "S4-01": (6, "Slow creeping camera move forward through the underground lair between cables and glowing screens. The illegal data feeds flicker and glitch. Distant screens stutter. Dark, secretive, dangerous atmosphere." + STYLE),
    "S4-02": (4, "Slow horizontal pan across the villain crew. Each member stays in character: the hacker grins at her holoscreen, the shadow figure stays unnaturally still, the leader sits motionless, the woman watches coldly, the brute shifts his weight impatiently. Screens flicker behind them." + STYLE),
    "S4-04": (4, "Locked slow push-in on the villain's face. He is completely still. Only his one cold blue glowing eye intensifies subtly. Underground light flickers faintly on his face." + STYLE),
    "S5-01": (4, "Handheld-style jitter as the city systems fail. The traffic light glitches between colours and dies. The delivery drone sparks against the building corner. Shop screens go black one after another in sequence. People start to panic at the edges." + STYLE),
    "S5-02": (4, "Camera pushes slowly toward the bus doors from street level. Passengers inside pound on the glass and windows in panic. Dead signage reflects in the bus glass. Tension rising." + STYLE),
    "S6-01": (4, "Locked frame with only a tiny slow push-in. The young man stands unnaturally still mid-step while the background chaos keeps moving: people checking dead phones, confusion spreading. His stillness is the point." + STYLE),
    "S6-04": (4, "Slow circular orbit around the lone calm figure standing at the centre of the failing junction. The crowd panics and scatters around him in motion while he remains perfectly still. Eye of the storm." + STYLE),
    "S6-05": (6, "Dramatic push-in on the hero, then a slight upward arc as the floating scrap metal rises and rotates around him. Blue-white energy pulses outward from his body. Holographic maps bloom and expand. Metal pieces assemble mid-air with mechanical precision. Full anime hero transformation moment." + STYLE),
    "S6-07": (4, "Slow pull back from the junction as the city comes back online. Lights reactivate in a chain sequence spreading outward. Bus doors open. Drones return to formation. The crowd settles from panic to stillness. Relief." + STYLE),
    "S10-01": (4, "Slow gentle push toward the warm workshop door from street view. The warm amber light flickers softly through the windows. Neon reflections pass faintly on the street outside. The shop glows like a beacon in the cold city." + STYLE),
    "S10-02": (6, "Very slow push-in on the wide street scene, holding the contrast between the cold blue street and the warm doorway. The young man walks slowly past, tired. The woman in the doorway watches him, still. Quiet, mythic, understated." + STYLE),
    "S12-02": (6, "Slow behind-the-back push toward the massive holographic city map. The villain stays perfectly still in silhouette. On the map, one small warm amber light pulses gently in a quiet district while the blue grid lines flow." + STYLE),
    "S12-03": (4, "Slow relentless push into the villain's face until the frame is nearly abstract. The background falls away to black. Only the cold blue glowing eye remains, intensifying. Hard villain end-tag." + STYLE),
}


def run_gcloud(*args: str) -> str:
    return subprocess.run(
        ["gcloud", *args], capture_output=True, text=True, check=True,
        shell=(sys.platform == "win32"),
    ).stdout.strip()


def api(url: str, body: dict, token: str) -> dict:
    req = urllib.request.Request(
        url, data=json.dumps(body).encode(), method="POST",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.load(resp)


def model_url(project: str, model: str, verb: str) -> str:
    return (
        f"https://{LOCATION}-aiplatform.googleapis.com/v1/projects/{project}"
        f"/locations/{LOCATION}/publishers/google/models/{model}:{verb}"
    )


def duration_for(model: str, seconds: int) -> int:
    if model.startswith("veo-2"):
        return max(5, min(8, seconds))
    return seconds if seconds in (4, 6, 8) else 6


def submit(project: str, token: str, model: str, shot_id: str) -> str:
    seconds, prompt = SHOTS[shot_id]
    png = (IMG_DIR / f"{shot_id}.png").read_bytes()
    aspect = "9:16" if shot_id in PORTRAIT_SHOTS else "16:9"
    params = {
        "aspectRatio": aspect,
        "durationSeconds": duration_for(model, seconds),
        "sampleCount": 1,
        "personGeneration": "allow_adult",
    }
    if not model.startswith("veo-2"):
        params["generateAudio"] = False  # sound design is built separately
    body = {
        "instances": [{
            "prompt": prompt,
            "image": {"bytesBase64Encoded": base64.b64encode(png).decode(),
                      "mimeType": "image/png"},
        }],
        "parameters": params,
    }
    data = api(model_url(project, model, "predictLongRunning"), body, token)
    return data["name"]


def poll(project: str, token: str, model: str, op_name: str) -> dict | None:
    data = api(model_url(project, model, "fetchPredictOperation"),
               {"operationName": op_name}, token)
    return data if data.get("done") else None


def save_result(shot_id: str, result: dict) -> str:
    if "error" in result:
        return f"ERROR: {json.dumps(result['error'])[:300]}"
    resp = result.get("response", {})
    videos = resp.get("videos") or [
        s.get("video", {}) for s in resp.get("generatedSamples", [])
    ]
    if not videos:
        return f"NO VIDEO (rai filtered? {json.dumps(resp)[:300]})"
    vid = videos[0]
    if "bytesBase64Encoded" in vid:
        out = OUT_DIR / f"{shot_id}.mp4"
        out.write_bytes(base64.b64decode(vid["bytesBase64Encoded"]))
        return f"ok ({out.stat().st_size // 1024} KB)"
    return f"UNEXPECTED SHAPE: {json.dumps(vid)[:300]}"


def pick_model(project: str, token: str, probe_shot: str) -> tuple[str, str]:
    """Try models until one accepts a submission; returns (model, first op name).

    429 = service temporarily out of capacity → back off and retry the whole
    list (up to ~30 min) instead of dying on the first submit.
    """
    for attempt in range(30):
        saw_capacity = False
        for model in MODELS:
            try:
                op = submit(project, token, model, probe_shot)
                print(f"🎥 model in use: {model}", flush=True)
                return model, op
            except urllib.error.HTTPError as e:
                detail = e.read().decode(errors="replace")[:200]
                print(f"   ⚠️ {model}: HTTP {e.code} — {detail}", flush=True)
                if e.code == 429:
                    saw_capacity = True
                    continue
                if e.code not in (403, 404, 400):
                    raise
        if not saw_capacity:
            break
        wait = min(60 * (attempt + 1), 300)
        print(f"   ⏳ capacity exhausted — retrying in {wait}s "
              f"(attempt {attempt + 1}/30)", flush=True)
        time.sleep(wait)
        token = run_gcloud("auth", "print-access-token")
    sys.exit("No Veo model available on this project.")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project")
    ap.add_argument("--only")
    args = ap.parse_args()

    project = args.project or run_gcloud("config", "get-value", "project")
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    queue = list(SHOTS) if not args.only else [s.strip() for s in args.only.split(",")]
    for shot_id in queue:
        if not (IMG_DIR / f"{shot_id}.png").exists():
            sys.exit(f"Missing keyframe: {shot_id}.png — generate it first.")

    token = run_gcloud("auth", "print-access-token")
    token_time = time.time()

    results: dict[str, str] = {}
    retries: dict[str, int] = {}
    first = queue.pop(0)
    model, first_op = pick_model(project, token, first)
    active = {first: (first_op, time.time())}
    print(f"⚡ submitted {first}", flush=True)

    while active or queue:
        if time.time() - token_time > 2700:  # refresh auth before the 1h expiry
            token = run_gcloud("auth", "print-access-token")
            token_time = time.time()

        while queue and len(active) < MAX_ACTIVE:
            shot_id = queue.pop(0)
            try:
                active[shot_id] = (submit(project, token, model, shot_id), time.time())
                print(f"⚡ submitted {shot_id}", flush=True)
            except urllib.error.HTTPError as e:
                detail = e.read().decode(errors="replace")[:300]
                if e.code == 429:  # quota — put it back and wait
                    queue.insert(0, shot_id)
                    break
                results[shot_id] = f"SUBMIT ERROR: HTTP {e.code} — {detail}"
                print(f"   ❌ {shot_id}: {results[shot_id]}", flush=True)

        time.sleep(POLL_SECONDS)
        for shot_id, (op_name, started) in list(active.items()):
            try:
                done = poll(project, token, model, op_name)
            except urllib.error.HTTPError as e:
                e.read()
                continue  # transient poll error — retry next round
            if done is not None:
                outcome = save_result(shot_id, done)
                del active[shot_id]
                # "code": 8 = server high-load kill — re-queue, don't fail
                if ('"code": 8' in outcome or "high load" in outcome) \
                        and retries.get(shot_id, 0) < MAX_SHOT_RETRIES:
                    retries[shot_id] = retries.get(shot_id, 0) + 1
                    queue.append(shot_id)
                    print(f"   🔁 {shot_id}: load-killed — re-queued "
                          f"(retry {retries[shot_id]}/{MAX_SHOT_RETRIES})",
                          flush=True)
                    continue
                results[shot_id] = outcome
                print(f"   {'✅' if outcome.startswith('ok') else '❌'} "
                      f"{shot_id}: {outcome}", flush=True)
            elif time.time() - started > OP_TIMEOUT:
                results[shot_id] = "TIMEOUT"
                print(f"   ❌ {shot_id}: timed out", flush=True)
                del active[shot_id]

    print("\n=== ANIMATION RUN SUMMARY ===")
    ok = sum(1 for v in results.values() if v.startswith("ok"))
    for shot_id in SHOTS:
        if shot_id in results:
            print(f"  {shot_id}: {results[shot_id]}")
    print(f"\n{ok}/{len(results)} clips saved to {OUT_DIR.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
