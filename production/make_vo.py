#!/usr/bin/env python3
"""Temporary voice-over for the teaser lines (Kokoro TTS) + auto caption timings (Whisper).

These are PLACEHOLDER voices so the TikTok cuts have a voice track now.
The real recordings (audio/voice_scripts/ + production/record_vo.py) replace them.

Run with the voice venv (kokoro-onnx + faster-whisper installed there), not repo Python:
    C:\\Users\\Lyndz\\tools\\hf-voice\\venv\\Scripts\\python.exe production\\make_vo.py
    ... make_vo.py --voices        # list available voices

Env (optional): HF_VOICE_DIR (default C:\\Users\\Lyndz\\tools\\hf-voice) holding
models/kokoro-v1.0.int8.onnx and models/voices-v1.0.bin.

Writes audio/voice_temp/<id>.wav and audio/voice_temp/captions.json
(display text from the script, start/end from Whisper word timings).
"""

import argparse
import json
import os
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "audio" / "voice_temp"
HOME = Path(os.environ.get("HF_VOICE_DIR", r"C:\Users\Lyndz\tools\hf-voice"))

# id -> (text, speaker, kokoro voice, lang, speed)
LINES = {
    # --- 15s hook / short posts ---
    "LX_not_a_choice": ("It's not a choice.", "LX", "am_liam", "en-us", 0.95),
    "SK_warm_light": ("Find the warm light.", "SK", "bm_lewis", "en-gb", 0.88),
    # --- extra lines for the 60s cut ---
    "SK_runs_on_grid": ("Nexus City runs on The Grid.", "SK", "bm_lewis", "en-gb", 0.9),
    "SK_people_trust": ("The people trust it.", "SK", "bm_lewis", "en-gb", 0.9),
    "SK_tear_down": ("Before we tear it down, we need to know how fast it fights back.",
                     "SK", "bm_lewis", "en-gb", 0.95),
    "LX_eight_million": ("Eight million people who never think about the systems "
                         "keeping them alive.", "LX", "am_liam", "en-us", 1.0),
    "LX_think_constantly": ("I think about them constantly.", "LX", "am_liam", "en-us", 0.95),
    "LX_push": ("That's not a glitch. That's a push.", "LX", "am_liam", "en-us", 0.98),
    "KT_storage": ("You can use the storage space upstairs.", "KT", "bf_emma", "en-gb", 1.0),
    "LX_not_moving_in": ("I'm not moving in.", "LX", "am_liam", "en-us", 0.95),
    "KT_sure_mate": ("Sure, mate.", "KT", "bf_emma", "en-gb", 1.0),
    "SK_stopped_walking": ("Find the place he stopped walking.", "SK", "bm_lewis", "en-gb", 0.9),
}


def synth(kokoro, sf, np):
    OUT.mkdir(parents=True, exist_ok=True)
    for lid, (text, _spk, voice, lang, speed) in LINES.items():
        samples, sr = kokoro.create(text, voice=voice, speed=speed, lang=lang)
        pad = np.zeros(int(sr * 0.15), dtype=samples.dtype)
        sf.write(OUT / f"{lid}.wav", np.concatenate([samples, pad]), sr)
        print(f"voice {lid}: {voice} {len(samples) / sr:.2f}s")


def speech_span(path):
    """Real onset/offset of the speech in a wav (first/last 10 ms above -40 dB of peak)."""
    import numpy as np
    import soundfile as sf
    x, sr = sf.read(path)
    x = np.abs(x if x.ndim == 1 else x.mean(axis=1))
    hop = int(sr * 0.01)
    env = np.array([x[i:i + hop].max() for i in range(0, len(x) - hop, hop)])
    live = np.where(env > env.max() * 0.01)[0]
    return live[0] * 0.01, (live[-1] + 1) * 0.01


def transcribe():
    from faster_whisper import WhisperModel
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    result = {}
    for lid, (text, spk, voice, _lang, _speed) in LINES.items():
        wav = OUT / f"{lid}.wav"
        segs, info = model.transcribe(str(wav), word_timestamps=True, language="en")
        words = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
        heard = " ".join(w[0] for w in words)
        if not words:
            raise SystemExit(f"whisper found no speech in {lid}")
        # Whisper's word times run short on TTS audio, so keep its word ORDER and
        # relative lengths but stretch them to the measured speech span.
        on, off = speech_span(wav)
        w0, w1 = words[0][1], words[-1][2]
        k = (off - on) / max(w1 - w0, 1e-6)
        words = [(w, on + (s - w0) * k, on + (e - w0) * k) for w, s, e in words]
        # Show the SCRIPT's words (Whisper mishears things like "in" -> "ends").
        # Keep Whisper's timing when the word counts agree, else split the speech
        # span by word length.
        script = text.replace("—", " ").split()
        if len(script) == len(words):
            words = [(sw, s, e) for sw, (_w, s, e) in zip(script, words)]
        else:
            weights = [len(w) + 1 for w in script]
            t, tot = on, sum(weights)
            words = []
            for sw, wt in zip(script, weights):
                d = (off - on) * wt / tot
                words.append((sw, t, t + d))
                t += d
        result[lid] = {
            "text": text, "speaker": spk, "voice": voice, "heard": heard,
            "start": round(on, 2), "end": round(off, 2),
            "duration": round(info.duration, 2),
            "words": [{"w": w, "start": round(s, 2), "end": round(e, 2)}
                      for w, s, e in words],
        }
        print(f"caption {lid}: heard '{heard}' speech {on:.2f}-{off:.2f}s "
              f"words " + " ".join(f"{w}@{s:.2f}" for w, s, _ in words))
    (OUT / "captions.json").write_text(json.dumps(result, indent=2), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", action="store_true", help="list Kokoro voices")
    args = ap.parse_args()
    import numpy as np
    import soundfile as sf
    from kokoro_onnx import Kokoro
    kokoro = Kokoro(str(HOME / "models" / "kokoro-v1.0.int8.onnx"),
                    str(HOME / "models" / "voices-v1.0.bin"))
    if args.voices:
        print(" ".join(sorted(kokoro.get_voices())))
        return
    synth(kokoro, sf, np)
    transcribe()


if __name__ == "__main__":
    main()
