#!/usr/bin/env python3
"""Guided VO recording booth — Hyperfocus Mode Episode 1.

Run this in a normal terminal (it's interactive):

    python production/record_vo.py --character lydrix
    python production/record_vo.py --character kat
    python production/record_vo.py --character bolt
    python production/record_vo.py --character static_king
    python production/record_vo.py --character crew      (Glitch/ByteWitch/Overclock)
    python production/record_vo.py --character crowd
    python production/record_vo.py --test                (3s mic level check)

Flow per take: read the direction → ENTER to start → speak → ENTER to stop →
auto playback → [k]eep / [r]etake / [m]ore takes / [s]kip / [q]uit.
Keeps land in audio/voice/episode_01/<character>/<TAKE-ID>_tN.wav (48kHz mono).
Aim for 3 keeps per line — the fine cut picks the best.
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT_ROOT = REPO / "audio" / "voice" / "episode_01"
MIC_DEFAULT = "Microphone Array (Realtek(R) Audio)"

# (take_id, direction, line)
SESSIONS: dict[str, tuple[str, list[tuple[str, str, str]]]] = {
    "lydrix": (
        "LYDRIX — calm, controlled, dry. States facts, never performs. Quiet "
        "confidence, low-medium pitch. Warm underneath, guarded on top. "
        "Restraint IS the emotion. Keep breath sounds in.",
        [
            ("LYDRIX-VO-01", "One continuous take. Slow, measured. Observing, not performing.",
             "Nexus City runs on The Grid. (pause) Every light. Every door. Every signal. (beat) "
             "Eight million people who never think about the systems keeping them alive. "
             "(longer pause, quieter) I think about them constantly. (very quiet) It's not a choice."),
            ("LYDRIX-VO-02", "Individual pull, normal read.", "Nexus City runs on The Grid."),
            ("LYDRIX-VO-03", "Individual pull.", "Every light. Every door. Every signal."),
            ("LYDRIX-VO-04", "Individual pull.", "Eight million people who never think about the systems keeping them alive."),
            ("LYDRIX-VO-05", "Quieter, internal.", "I think about them constantly."),
            ("LYDRIX-VO-06", "Very quiet. Almost to himself.", "It's not a choice."),
            ("LYDRIX-S6-01", "Alone, half to himself. Identifying, not alarmed.",
             "That's not a glitch. (tiny pause) That's a push."),
            ("LYDRIX-S10-01", "Post-crash. Flat, direct, not rude. He means it literally.", "I'm not moving in."),
            ("LYDRIX-S11-01", "Answers without looking up. Pure fact.",
             "Left side of the second bench. Under the copper tubing. It's been there for three hours."),
            ("LYDRIX-S11-02", "Neutral. Factual.", "I remember where things are."),
            ("LYDRIX-S11-03", "Honest assessment, not an insult.", "Your system was chaos."),
            ("LYDRIX-S11-04", "Small. Dry. Wins the argument with one sentence.", "You just asked me where the pry was."),
            ("LYDRIX-ALT-01", "ALT: slightly quieter, more internal.", "I think about them constantly. It's not a choice."),
            ("LYDRIX-ALT-02", "ALT: slightly more tired.", "That's not a glitch. That's a push."),
            ("LYDRIX-ALT-03", "ALT: a tiny beat of something — almost sad.", "I'm not moving in."),
        ],
    ),
    "kat": (
        "KAT — confident, direct. Fast when busy, slow when certain. Loud only "
        "when she means it. Warm under the bluntness. Mid pitch, lived-in, not "
        "polished. Signature lines: 'Cash. Always cash.' and 'Sure, mate.'",
        [
            ("KAT-S3-01", "Phone call, one continuous take. Mid-job, distracted, fully confident.",
             "Yeah, I can do that. (pause) What even is a pressure-reactive hinge? (beat, doesn't care) "
             "...No, doesn't matter, I'll figure it out. (practical) Drop it off Thursday. (firm) Cash. Always cash."),
            ("KAT-S3-01B", "Isolated signature pull. Firm.", "Cash. Always cash."),
            ("KAT-S3-02", "Not looking up. She's heard worse.", "What kind of minor incident?"),
            ("KAT-S3-03", "Not surprised — checking one specific thing.", "Was it on fire when it arrived?"),
            ("KAT-S3-04", "Satisfied. That's all she needed.", "That's all I needed."),
            ("KAT-S3-05", "Fond. Routine. Done this a thousand times.", "Go plug in. You've got the Eastside run in an hour."),
            ("KAT-S9-01", "Very quiet. Private. Making a decision.", "Well. (beat) That's someone worth knowing."),
            ("KAT-S10-01", "Matter of fact. No big deal. (Everything is a big deal.)", "You can use the storage space upstairs."),
            ("KAT-S10-02", "Flat, almost cheerful. The sentence means: I know.", "Sure, mate."),
            ("KAT-S11-01", "Mid-search, into the air.", "Where's the angled pry? I had it literally two minutes ago—"),
            ("KAT-S11-02", "Stares at him first. Then:", "How do you know that?"),
            ("KAT-S11-03", "Processing this.", "All things?"),
            ("KAT-S11-04", "FULL VOLUME. Deeply offended. Slightly impressed — does NOT show it.", "I HAD A SYSTEM."),
            ("KAT-S11-05", "Defending the system with full commitment.", "IT WAS MY CHAOS. I KNEW WHERE EVERYTHING WAS."),
            ("KAT-S11-06", "Caught out, won't admit it. To Bolt, pointing.", "Don't."),
            ("KAT-S11-07", "Warning. She means this one.", "Leave the shelves. Touch the red toolbox and I will throw you back into The Core."),
            ("KAT-ALT-01", "ALT: softer, more honest.", "That's someone worth knowing."),
            ("KAT-ALT-02", "ALT: more surprised.", "I HAD A SYSTEM."),
        ],
    ),
    "bolt": (
        "BOLT — cheerful precision. Technically accurate even when inconvenient. "
        "Light, warm, slightly buzzy, mid-high pitch. A golden retriever who "
        "knows exactly what it did and believes it was fine. Comedy = absolute "
        "sincerity; he is NEVER joking. (Robot texture added in post.)",
        [
            ("BOLT-S3-01", "Rolls in, very pleased, great confidence. One take.",
             "Delivery to Copper Lane: complete. (beat) No incidents. (tiny pause; honesty compels him) Minor incident. Resolved."),
            ("BOLT-S3-02", "THE line. Flat. Certain. Factual. He found his loophole.",
             "The package was briefly on fire. It is no longer on fire."),
            ("BOLT-S3-03", "Looking for an escape route. Stops mid-word.", "Definition of 'arrived' is flexible—"),
            ("BOLT-S3-04", "Relieved. Clean. Correct.", "No. It was not on fire when it arrived."),
            ("BOLT-S9-01", "Casual — completely normal that he knows this.",
             "He appears to have no fixed address. Signal trace returns nothing. He is effectively off-Grid by accident."),
            ("BOLT-S9-02", "Light. Unbothered.", "I notice things."),
            ("BOLT-S11-01", "A tiny sound. Not quite a laugh. Definitely a laugh. One syllable.", "[small chirp-laugh: 'hhhm' / 'heh']"),
            ("BOLT-S11-02", "Innocent. Completely innocent.", "I said nothing."),
            ("BOLT-ALT-01", "ALT: slower on the fire line, choosing words.", "The package was briefly on fire. It is no longer on fire."),
            ("BOLT-ALT-02", "ALT: more chipper.", "Definition of 'arrived' is flexible—"),
        ],
    ),
    "static_king": (
        "STATIC KING — deep, unhurried, never raises his voice. Every word costs "
        "something. Danger = stillness. Warm low register, close to the mic. "
        "PAUSES ARE INSTRUCTIONS — follow them exactly. No rushing.",
        [
            ("SK-S4-01", "A correction, not a speech. Not looking at anyone.",
             "This isn't breaking things. (beat — let it land) This is a test."),
            ("SK-S4-02", "Methodical. Certain.",
             "The Grid is strong. The people trust it. (pause) Before we tear it down — we need to know "
             "how fast it fights back. (now he looks at her) Do it. And watch what happens after."),
            ("SK-S8-01", "The room has gone quiet. Slow.",
             "He built that in fifteen seconds. (beat) From scrap. (beat) While in a crowd. (pause) "
             "And then he just... walked away. (even slower) No celebration. No fear. Like it was nothing."),
            ("SK-S8-02", "Measured. Already decided.",
             "Find out who he is. Where he goes. Who knows him. (beat) He's not an obstacle. Not yet. "
             "(pause) But if we leave him alone — he becomes one."),
            ("SK-S12-01", "Reading the dossier. Quiet recognition.", "He's been invisible on purpose. (beat) Smart."),
            ("SK-S12-02", "Each sentence placed like a chess piece.",
             "The cascade today was a test. (beat) The Grid recovered in fifteen seconds because of one person. "
             "(looks at the city) All future operations will account for him."),
            ("SK-S12-03", "Very quiet. Direct. THE trailer hook — get it perfect.",
             "Find the place he stopped walking. (beat) Find the warm light."),
            ("SK-S12-04", "MOST IMPORTANT LINE IN EP1 — do 5+ takes. Alone. One honest moment.",
             "You can't rebuild the world by fixing one junction at a time, kid. (long pause) But I understand the instinct."),
            ("SK-ALT-01", "ALT: barely a whisper — most threatening.", "Find the warm light."),
            ("SK-ALT-02", "ALT: slightly softer — almost sympathetic.",
             "You can't rebuild the world by fixing one junction at a time, kid. But I understand the instinct."),
            ("SK-ALT-03", "ALT: trailer pull — commanding.", "This isn't breaking things. This is a test."),
        ],
    ),
    "crew": (
        "GLITCH: chaotic bright delight, fast, loves her job too much. "
        "BYTEWITCH: calm, precise, dry — minimal energy, maximum weight. "
        "OVERCLOCK: big, blunt, impatient, physical weight — not stupid, just direct.",
        [
            ("GLITCH-S4-01", "GLITCH — she loves the crack. Building excitement, almost giddy.",
             "Okay, okay. I found a beautiful little crack in the Core transit hub. If I push a signal fork "
             "through the tertiary node — cascades like dominoes. Buses. Lifts. Security doors. "
             "The whole junction becomes a lovely little disaster."),
            ("GLITCH-S4-02", "GLITCH — already doing it.", "With pleasure."),
            ("GLITCH-S8-01", "GLITCH — obsessed. 'Interesting' gets ALL the emphasis. Do 5 rhythms.",
             "Oh that is *interesting.*"),
            ("BW-S4-01", "BYTEWITCH — dry observation, not an insult.", "You're always bored."),
            ("BW-S8-01", "BYTEWITCH — professional assessment.",
             "Technopath. Advanced. (beat) The bypass he built — that's not amateur hour."),
            ("OC-S4-01", "OVERCLOCK — done waiting.", "Do it. I'm bored."),
            ("OC-S4-02", "OVERCLOCK — his one constant complaint.", "Because we keep planning instead of breaking things."),
            ("OC-S8-01", "OVERCLOCK — doesn't see the problem.", "So? We just hit him harder next time."),
        ],
    ),
    "crowd": (
        "CROWD — ordinary people, varied voices. Do each line 3 ways. "
        "Mixed under crowd wash in post, so play with distance/energy.",
        [
            ("CROWD-S5-01", "Confused.", "What's happening?"),
            ("CROWD-S5-02", "Rising panic.", "The Grid's down — my phone, everything—"),
            ("CROWD-S5-03", "Urgent, pointing.", "Someone's trapped in there!"),
            ("CROWD-S7-01", "Muttering, wary.", "Is that... is he modified?"),
            ("CROWD-S7-02", "Filming, amazed.", "Did you see that? He just — he just built that—"),
            ("CROWD-S7-03", "Nervous.", "Someone should call Grid Watch."),
        ],
    ),
}


def record(mic: str, out_path: Path) -> bool:
    """Record until ENTER. Returns True if a file landed."""
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "dshow",
         "-i", f"audio={mic}", "-ac", "1", "-ar", "48000", str(out_path)],
        stdin=subprocess.PIPE)
    print("      🔴 RECORDING — ENTER to stop", flush=True)
    input()
    try:
        proc.stdin.write(b"q")
        proc.stdin.flush()
    except OSError:
        pass
    proc.wait(timeout=10)
    return out_path.exists() and out_path.stat().st_size > 1000


def play(path: Path) -> None:
    subprocess.run(["ffplay", "-autoexit", "-nodisp", "-loglevel", "quiet",
                    str(path)])


def mic_test(mic: str) -> None:
    print(f"🎙️ 3-second level check on: {mic}\n   Speak normally...")
    tmp = OUT_ROOT / "_mic_test.wav"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "dshow",
                    "-i", f"audio={mic}", "-t", "3", "-ac", "1",
                    "-ar", "48000", str(tmp)])
    out = subprocess.run(["ffmpeg", "-i", str(tmp), "-af", "volumedetect",
                          "-f", "null", "-"], capture_output=True, text=True)
    for line in out.stderr.splitlines():
        if "mean_volume" in line or "max_volume" in line:
            print("   " + line.split("]")[-1].strip())
    print("   Target: mean around -25 to -18 dB, max above -6 dB. Playing back...")
    play(tmp)
    tmp.unlink(missing_ok=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--character", choices=sorted(SESSIONS))
    ap.add_argument("--mic", default=MIC_DEFAULT)
    ap.add_argument("--test", action="store_true")
    args = ap.parse_args()

    if args.test:
        mic_test(args.mic)
        return
    if not args.character:
        sys.exit("Pick a session: --character " + " | ".join(sorted(SESSIONS)))

    direction, takes = SESSIONS[args.character]
    out_dir = OUT_ROOT / args.character
    out_dir.mkdir(parents=True, exist_ok=True)

    print("\n" + "=" * 72)
    print(f"🎙️  SESSION: {args.character.upper()}  ({len(takes)} takes)")
    print("=" * 72)
    print(f"\nVOICE DIRECTION: {direction}\n")
    print("Aim for 3 keeps per take. Warm up, sip water, have fun. ENTER to begin.")
    input()

    for n, (take_id, note, line) in enumerate(takes, 1):
        existing = sorted(out_dir.glob(f"{take_id}_t*.wav"))
        keeps = len(existing)
        print("\n" + "-" * 72)
        print(f"[{n}/{len(takes)}]  {take_id}" +
              (f"   ({keeps} keeps already)" if keeps else ""))
        print(f"   📋 {note}")
        print(f"   🗣️  \"{line}\"")
        while True:
            print("\n      ENTER = record  ·  s = skip take  ·  q = quit session")
            cmd = input("      > ").strip().lower()
            if cmd == "q":
                print("\n👋 Session saved. Come back anytime — takes accumulate.")
                return
            if cmd == "s":
                break
            keeps_now = len(sorted(out_dir.glob(f"{take_id}_t*.wav")))
            out_path = out_dir / f"{take_id}_t{keeps_now + 1}.wav"
            time.sleep(0.3)
            if not record(args.mic, out_path):
                print("      ⚠️ nothing recorded — check mic, try again")
                continue
            print("      ▶️ playback...")
            play(out_path)
            print("      [k]eep  ·  [r]etake (delete this one)  ·  [m]ore takes after keeping  ·  [s]kip to next")
            verdict = input("      > ").strip().lower()
            if verdict == "r":
                out_path.unlink(missing_ok=True)
                continue
            if verdict == "m" or verdict == "k":
                print(f"      ✅ kept {out_path.name}")
                if verdict == "m":
                    continue
                break
            if verdict == "s":
                break

    total = len(list(out_dir.glob("*.wav")))
    print("\n" + "=" * 72)
    print(f"🎉 Session complete — {total} takes banked in {out_dir.relative_to(REPO)}")
    print("=" * 72)


if __name__ == "__main__":
    main()
