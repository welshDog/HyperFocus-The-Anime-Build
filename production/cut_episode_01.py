#!/usr/bin/env python3
"""Assemble the full Episode 1 rough cut — "Overload and Sparks".

Usage:
    python production/cut_episode_01.py [--no-audio]

All 49 Veo clips in screenplay order (story/episode_01_script.md), dialogue
as colour-coded captions (VO pass to replace them later), scene-based temp
music from audio/music/. Clips shorter than a segment hold their last frame.

Output: video/episode_01/hyperfocus_mode_ep01_roughcut.mp4 (~4:40, 1080p24)
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CLIPS = REPO / "video" / "clips" / "episode_01"
MUSIC = REPO / "audio" / "music"
OUT_DIR = REPO / "video" / "episode_01"

W, H, FPS = 1920, 1080, 24
PORTRAIT = {"S2-02", "S2-03", "S3-02", "S3-05", "S4-03", "S4-04", "S6-01",
            "S7-01", "S8-02", "S8-03", "S9-02", "S10-03", "S10-04", "S11-06",
            "S12-03"}

FONTS = [Path(r"C:\Windows\Fonts\bahnschrift.ttf"),
         Path(r"C:\Windows\Fonts\arialbd.ttf")]
FONT = next(str(p) for p in FONTS if p.exists()).replace("\\", "/").replace(":", r"\:")

# Speaker palette
LX = "0xFFFFFF"    # Lydrix — white
KT = "0xFFC978"    # Kat — warm amber
BT = "0xFFE38A"    # Bolt — soft yellow
SK = "0xB0F0FF"    # Static King — cold cyan
GL = "0xFF7ADF"    # Glitch — neon pink
BW = "0xC9A0FF"    # ByteWitch — violet
OC = "0xFF9060"    # Overclock — hot orange
XT = "0xCCCCCC"    # crowd / bystanders / narration

# (source | "BLACK" | "END", seconds, [(text, colour, start, end)])
SEQUENCE = [
    # ---- SCENE 1 — COLD OPEN ----
    ("BLACK", 3.0, []),
    ("S1-01", 4.0, []),
    ("S1-02", 4.0, []),
    ("S1-03", 4.0, []),
    # ---- SCENE 2 — LYDRIX IN THE CROWD ----
    ("S2-01", 4.5, [("Nexus City runs on The Grid.\nEvery light. Every door. Every signal.", LX, 0.4, 4.3)]),
    ("S2-02", 4.0, [("Eight million people who never think\nabout the systems keeping them alive.", LX, 0.3, 3.8)]),
    ("S2-04", 4.0, [("I think about them constantly.", LX, 0.5, 3.6)]),
    ("S2-03", 4.0, [("It's not a choice.", LX, 0.5, 3.4)]),
    ("S2-05", 4.0, []),
    ("S2-06", 5.0, [("Oh — thank you—", XT, 2.2, 4.6)]),
    # ---- SCENE 3 — MAKE IT WORK — KAT'S WORLD ----
    ("S3-01", 6.0, []),
    ("S3-02", 9.0, [("Yeah, I can do that. What even is\na pressure-reactive hinge?", KT, 0.4, 3.4),
                    ("No, doesn't matter, I'll figure it out.\nDrop it off Thursday.", KT, 3.7, 6.4),
                    ("Cash. Always cash.", KT, 6.7, 8.6)]),
    ("S3-03", 6.0, [("Delivery to Copper Lane: complete.\nNo incidents.", BT, 0.5, 3.2),
                    ("Minor incident. Resolved.", BT, 3.6, 5.6)]),
    ("S3-04", 9.0, [("The package was briefly on fire.\nIt is no longer on fire.", BT, 0.4, 3.4),
                    ("Was it on fire when it arrived?", KT, 3.7, 6.0),
                    ("No. It was not on fire when it arrived.", BT, 6.3, 8.6)]),
    ("S3-05", 5.0, [("Go plug in. You've got\nthe Eastside run in an hour.", KT, 0.5, 4.4)]),
    # ---- SCENE 4 — THE STATIC MOVES ----
    ("S4-01", 6.0, []),
    ("S4-03", 8.0, [("I found a beautiful little crack\nin the Core transit hub.", GL, 0.4, 3.6),
                    ("Cascades like dominoes. The whole junction\nbecomes a lovely little disaster.", GL, 3.9, 7.6)]),
    ("S4-02", 9.0, [("Do it. I'm bored.", OC, 0.4, 2.2),
                    ("You're always bored.", BW, 2.5, 4.3),
                    ("This isn't breaking things.\nThis is a test.", SK, 4.7, 8.6)]),
    ("S4-04", 9.0, [("The Grid is strong. The people trust it.", SK, 0.4, 3.2),
                    ("Before we tear it down — we need\nto know how fast it fights back.", SK, 3.5, 6.6),
                    ("Do it. And watch what happens after.", SK, 6.9, 8.7)]),
    # ---- SCENE 5 — THE CASCADE ----
    ("S5-01", 4.0, []),
    ("S5-02", 5.0, [("The Grid's down — my phone, everything—", XT, 0.6, 2.8),
                    ("Someone's trapped in there!", XT, 3.0, 4.7)]),
    ("S5-03", 4.0, []),
    # ---- SCENE 6 — LYDRIX ACTIVATES ----
    ("S6-01", 4.0, []),
    ("S6-02", 5.0, [("That's not a glitch. That's a push.", LX, 1.0, 4.5)]),
    ("S6-03", 4.0, []),
    ("S6-04", 4.0, []),
    ("S6-05", 6.0, []),                       # ← Hyperfocus theme hit
    ("S6-06", 4.0, []),
    ("S6-07", 4.0, []),
    # ---- SCENE 7 — AFTERMATH ----
    ("S7-01", 4.0, []),
    ("S7-02", 6.0, [("Is that... is he modified?", XT, 0.5, 2.6),
                    ("Someone should call Grid Watch.", XT, 3.0, 5.5)]),
    ("S7-03", 4.0, []),
    # ---- SCENE 8 — STATIC KING WATCHES ----
    ("S8-02", 5.0, [("Oh that is interesting.", GL, 1.0, 4.2)]),
    ("S8-01", 7.0, [("Technopath. Advanced. The bypass he built —\nthat's not amateur hour.", BW, 0.4, 3.6),
                    ("So? We just hit him harder next time.", OC, 3.9, 6.6)]),
    ("S8-03", 11.0, [("He built that in fifteen seconds.\nFrom scrap. While in a crowd.", SK, 0.4, 3.6),
                     ("And then he just... walked away.\nLike it was nothing.", SK, 3.9, 7.0),
                     ("He's not an obstacle. Not yet. But if we\nleave him alone — he becomes one.", SK, 7.3, 10.6)]),
    # ---- SCENE 9 — KAT SEES HIM ----
    ("S9-01", 6.0, [("Well. That's someone worth knowing.", KT, 2.2, 5.6)]),
    ("S9-02", 7.0, [("He is effectively off-Grid by accident.", BT, 0.4, 2.8),
                    ("How do you know that?", KT, 3.1, 5.0),
                    ("I notice things.", BT, 5.3, 6.7)]),
    # ---- SCENE 10 — THE OFFER ----
    ("S10-01", 4.0, []),
    ("S10-03", 4.0, []),
    ("S10-02", 8.0, [("You can use the storage space upstairs.", KT, 0.6, 3.0),
                     ("I'm not moving in.", LX, 3.4, 5.2),
                     ("Sure, mate.", KT, 5.6, 7.4)]),
    ("S10-04", 5.0, []),
    # ---- SCENE 11 — WORKSHOP CHAOS ----
    ("S11-01", 4.0, []),
    ("S11-02", 4.0, []),
    ("S11-03", 8.0, [("Where's the angled pry?\nI had it literally two minutes ago—", KT, 0.4, 3.4),
                     ("Left side of the second bench.\nIt's been there for three hours.", LX, 3.7, 7.6)]),
    ("S11-04", 11.0, [("Are you tidying my workshop?", KT, 0.4, 2.5),
                      ("I'm organising a system.", LX, 2.8, 4.7),
                      ("I HAD A SYSTEM.", KT, 5.0, 7.0),
                      ("You just asked me where the pry was.", LX, 7.4, 10.6)]),
    ("S11-05", 5.0, [("Don't.", KT, 0.6, 2.0),
                     ("I said nothing.", BT, 2.4, 4.5)]),
    ("S11-06", 6.0, [("Touch the red toolbox and I will\nthrow you back into The Core.", KT, 0.5, 5.4)]),
    # ---- SCENE 12 — VILLAIN TAG ----
    ("S12-01", 6.0, [("He's been invisible on purpose.\nSmart.", SK, 1.0, 5.4)]),
    ("S12-02", 9.0, [("The cascade today was a test. The Grid recovered\nin fifteen seconds because of one person.", SK, 0.4, 4.2),
                     ("Find the place he stopped walking.\nFind the warm light.", SK, 4.6, 8.6)]),
    ("S12-03", 9.0, [("You can't rebuild the world by fixing\none junction at a time, kid.", SK, 0.5, 4.4),
                     ("But I understand the instinct.", SK, 4.8, 8.4)]),
    ("END", 7.0, []),
]

# Music: (cue file, start at this shot's segment, play seconds, linear gain)
MUSIC_PLAN = [
    ("teaser_cue_a_tension.wav", "BLACK",  15.0, 0.9),   # cold open
    ("ep01_cue_c_workshop.wav",  "S3-01",  30.0, 0.7),   # Kat's world
    ("teaser_cue_a_tension.wav", "S4-01",  30.0, 0.8),   # the Static
    ("teaser_cue_a_tension.wav", "S5-01",  26.0, 0.9),   # cascade → activation
    ("teaser_cue_b_theme.wav",   "S6-05",  22.0, 1.0),   # Hyperfocus hit
    ("teaser_cue_a_tension.wav", "S8-02",  23.0, 0.6),   # villains watch
    ("ep01_cue_c_workshop.wav",  "S10-01", 21.0, 0.7),   # the offer
    ("ep01_cue_c_workshop.wav",  "S11-01", 30.0, 0.7),   # workshop comedy
    ("teaser_cue_a_tension.wav", "S12-01", 30.0, 0.8),   # villain tag + end
]


def run(args: list[str]) -> None:
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffmpeg failed:\n{' '.join(str(a) for a in args)}\n{r.stderr[-2000:]}")


def drawtext(tmp: Path, uid: str, text: str, colour: str, start: float,
             end: float, size: int = 44, y: str = "h-240") -> list[str]:
    """One drawtext per line — ffmpeg 8 renders \\n as a tofu glyph."""
    fade = (f"if(lt(t,{start + 0.25}),(t-{start})/0.25,"
            f"if(gt(t,{end - 0.25}),({end}-t)/0.25,1))")
    out = []
    for i, line in enumerate(text.split("\n")):
        tf_path = tmp / f"{uid}_l{i}.txt"
        tf_path.write_text(line, encoding="utf-8", newline="\n")
        tf = str(tf_path).replace("\\", "/").replace(":", r"\:")
        out.append(
            f"drawtext=fontfile='{FONT}':textfile='{tf}':fontsize={size}"
            f":fontcolor={colour}:borderw=2:bordercolor=black@0.85"
            f":shadowx=2:shadowy=2:shadowcolor=black@0.6"
            f":x=(w-text_w)/2:y={y}+{i * (size + 14)}"
            f":alpha='{fade}':enable='between(t,{start},{end})'")
    return out


def build_segment(idx: int, src: str, secs: float, caps: list, tmp: Path) -> Path:
    out = tmp / f"seg{idx:02d}.mp4"
    filters: list[str] = []

    if src in ("BLACK", "END"):
        inputs = ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={secs}"]
        chain = "[0:v]null"
        if src == "END":
            t1 = tmp / "end1.txt"
            t1.write_text("HYPERFOCUS MODE", encoding="utf-8", newline="\n")
            tf1 = str(t1).replace("\\", "/").replace(":", r"\:")
            flicker = "1-0.25*lt(random(1),0.12)"
            filters.append(
                f"drawtext=fontfile='{FONT}':textfile='{tf1}':fontsize=110"
                f":fontcolor=white:borderw=3:bordercolor=0x22D3EE@0.8"
                f":x=(w-text_w)/2:y=(h-text_h)/2-110"
                f":alpha='min((t-0.2)/0.4,1)*({flicker})':enable='gte(t,0.2)'")
            filters.extend(drawtext(
                tmp, "endtag",
                "Episode 1 — \"Overload and Sparks\"", XT, 1.0, secs - 0.1,
                size=44, y="(h/2)+10"))
            filters.extend(drawtext(
                tmp, "endtag2",
                "Being different is not the problem.\nBeing forced to hide it is.",
                XT, 2.2, secs - 0.1, size=36, y="(h/2)+110"))
    else:
        clip = CLIPS / f"{src}.mp4"
        inputs = ["-i", str(clip)]
        if src in PORTRAIT:
            chain = (
                f"[0:v]split=2[bg][fg];"
                f"[bg]scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},boxblur=24:2,eq=brightness=-0.15[bgb];"
                f"[fg]scale=-2:{H}[fgs];[bgb][fgs]overlay=(W-w)/2:0")
        else:
            chain = f"[0:v]scale={W}:{H}"
        # hold last frame when captions need longer than the clip
        chain += (f",tpad=stop_mode=clone:stop_duration={secs}"
                  f",trim=duration={secs},setpts=PTS-STARTPTS")

    for c_idx, (text, colour, start, end) in enumerate(caps):
        filters.extend(drawtext(tmp, f"seg{idx:02d}cap{c_idx}", text,
                                colour, start, end))

    graph = chain + ("," + ",".join(filters) if filters else "")
    graph += f",fps={FPS},format=yuv420p[v]"
    run(["ffmpeg", "-y", *inputs, "-filter_complex", graph, "-map", "[v]",
         "-an", "-t", str(secs), "-c:v", "libx264", "-preset", "medium",
         "-crf", "18", str(out)])
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-audio", action="store_true")
    args = ap.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "hyperfocus_mode_ep01_roughcut.mp4"
    total = sum(s[1] for s in SEQUENCE)

    # segment start times by shot id (first occurrence)
    starts: dict[str, float] = {}
    t = 0.0
    for src, secs, _ in SEQUENCE:
        starts.setdefault(src, t)
        t += secs

    with tempfile.TemporaryDirectory(prefix="ep01_") as td:
        tmp = Path(td)
        parts = [build_segment(i, src, secs, caps, tmp)
                 for i, (src, secs, caps) in enumerate(SEQUENCE)]
        concat = tmp / "concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts),
                          encoding="utf-8", newline="\n")

        plan = [(MUSIC / cue, starts[anchor], dur, gain)
                for cue, anchor, dur, gain in MUSIC_PLAN
                if (MUSIC / cue).exists() and anchor in starts]
        if args.no_audio or not plan:
            if not args.no_audio:
                print("   ⚠️ no music cues found — cutting silent")
            run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i",
                 str(concat), "-c", "copy", str(out)])
        else:
            inputs: list[str] = ["-f", "concat", "-safe", "0", "-i", str(concat)]
            graphs, labels = [], []
            for n, (cue, start, dur, gain) in enumerate(plan, start=1):
                inputs += ["-i", str(cue)]
                d = int(start * 1000)
                graphs.append(
                    f"[{n}:a]atrim=duration={dur},afade=t=in:d=1.2,"
                    f"afade=t=out:st={dur - 2.0}:d=2.0,volume={gain},"
                    f"adelay={d}|{d}[m{n}]")
                labels.append(f"[m{n}]")
            graphs.append(f"{''.join(labels)}amix=inputs={len(labels)}"
                          f":normalize=0,aresample=48000[aud]")
            run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(graphs),
                 "-map", "0:v", "-map", "[aud]", "-c:v", "copy",
                 "-c:a", "aac", "-b:a", "192k", "-t", str(total), str(out)])

    mins, secs_r = divmod(int(total), 60)
    print(f"✅ {out.relative_to(REPO)} ({mins}:{secs_r:02d})")


if __name__ == "__main__":
    main()
