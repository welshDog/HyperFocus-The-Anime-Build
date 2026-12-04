#!/usr/bin/env python3
"""Check which Imagen / Gemini-image / Veo model IDs this Google project can use.

Run this FIRST when you come back to generation (after billing is back on).
It generates nothing and costs about nothing:
  - looks up each model's publisher metadata (free), and
  - sends each Veo model an INVALID request (durationSeconds=999). A live model
    answers 400 (bad parameter); a retired or missing one answers 404; a billing
    or permission problem answers 403.

Usage:
    python production/probe_vertex_models.py [--project hyperfocus-anime] [--location us-central1]

Auth: `gcloud auth print-access-token` (run `gcloud auth login` first).
Reading the result:
    metadata 200 / Veo 400  -> model exists, use it
    404                     -> retired or wrong ID, move to the next candidate
    403 "billing"           -> billing is not enabled on the project
"""

import argparse
import json
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

IMAGE_IDS = [
    "imagen-4.0-generate-001",
    "imagen-4.0-fast-generate-001",
    "imagen-4.0-ultra-generate-001",
    "imagen-3.0-generate-002",
    "gemini-2.5-flash-image",
    "gemini-3-pro-image-preview",
    "gemini-3.1-flash-image-preview",
]
VEO_IDS = [
    "veo-3.1-generate-001",
    "veo-3.1-fast-generate-001",
    "veo-3.1-lite-generate-001",
    "veo-3.1-fast-generate-preview",
    "veo-3.0-fast-generate-001",
    "veo-3.0-generate-001",
    "veo-2.0-generate-001",
]


def token():
    gc = shutil.which("gcloud") or shutil.which("gcloud.cmd")
    if not gc:
        sys.exit("gcloud not found on PATH")
    r = subprocess.run([gc, "auth", "print-access-token"], capture_output=True,
                       text=True, shell=gc.endswith(".cmd"))
    if r.returncode != 0 or not r.stdout.strip():
        sys.exit("gcloud gave no token. Run: gcloud auth login")
    return r.stdout.strip()


def call(tok, project, method, url, body=None):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode() if body is not None else None,
        method=method,
        headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json",
                 "x-goog-user-project": project})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:  # network trouble
        return 0, str(e).encode()


def short(b):
    try:
        return json.loads(b)["error"]["message"][:100]
    except Exception:
        return b[:100].decode(errors="replace") if isinstance(b, bytes) else str(b)[:100]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default="hyperfocus-anime")
    ap.add_argument("--location", default="us-central1")
    a = ap.parse_args()
    tok = token()
    base = f"https://{a.location}-aiplatform.googleapis.com"

    print("== metadata lookup (free) ==")
    for m in IMAGE_IDS + VEO_IDS:
        s, b = call(tok, a.project, "GET", f"{base}/v1beta1/publishers/google/models/{m}")
        print(f"{m:40s} {s} {'' if s == 200 else short(b)}")

    print("\n== Veo invalid-parameter probe (no generation) ==")
    for m in VEO_IDS:
        s, b = call(tok, a.project, "POST",
                    f"{base}/v1/projects/{a.project}/locations/{a.location}"
                    f"/publishers/google/models/{m}:predictLongRunning",
                    {"instances": [{"prompt": "probe"}],
                     "parameters": {"durationSeconds": 999, "sampleCount": 1}})
        verdict = {400: "LIVE", 404: "retired / wrong ID", 403: "billing or permission"}.get(s, "?")
        print(f"{m:40s} {s} {verdict:22s} {short(b)}")


if __name__ == "__main__":
    main()
