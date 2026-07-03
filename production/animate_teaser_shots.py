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

STYLE = (
    " Anime style, clean 2D cel animation feel, smooth 24fps motion, "
    "consistent character design, no morphing, no camera shake unless directed."
)

# Motion direction from video/episode_01_motion_notes.md.
# durations: Veo 3.x accepts 4/6/8s; Veo 2 accepts 5-8s (mapped at request time).
SHOTS = {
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
    aspect = "9:16" if shot_id in ("S2-02", "S2-03", "S4-04", "S6-01", "S12-03") else "16:9"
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
    """Try models until one accepts a submission; returns (model, first op name)."""
    for model in MODELS:
        try:
            op = submit(project, token, model, probe_shot)
            print(f"🎥 model in use: {model}", flush=True)
            return model, op
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:200]
            print(f"   ⚠️ {model}: HTTP {e.code} — {detail}", flush=True)
            if e.code not in (403, 404, 400):
                raise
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
                results[shot_id] = save_result(shot_id, done)
                print(f"   {'✅' if results[shot_id].startswith('ok') else '❌'} "
                      f"{shot_id}: {results[shot_id]}", flush=True)
                del active[shot_id]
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
