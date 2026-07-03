#!/usr/bin/env python3
"""Cut the "Find The Warm Light" teaser from the Veo clips + MusicGen cues.

Usage:
    python production/cut_teaser.py [--cut 60|30|15|all] [--no-audio]

Builds per marketing/teaser_trailer_script.md:
  - 60s full teaser, 30s social cut, 15s hook
  - dialogue as styled captions (VO not recorded yet):
      Static King = cold cyan, Lydrix = white, Kat = warm amber
  - 9:16 shots composited over a blurred darkened fill
  - music: audio/music/teaser_cue_a_tension.wav (build) +
           teaser_cue_b_theme.wav (the 0:32 hit)

Output: video/teaser/hyperfocus_mode_teaser_{60s,30s,15s}.mp4
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CLIPS = REPO / "video" / "clips" / "episode_01"
MUSIC = REPO / "audio" / "music"
OUT_DIR = REPO / "video" / "teaser"

W, H, FPS = 1920, 1080, 24
PORTRAIT = {"S2-02", "S2-03", "S4-04", "S6-01", "S12-03"}

FONTS = [Path(r"C:\Windows\Fonts\bahnschrift.ttf"),
         Path(r"C:\Windows\Fonts\arialbd.ttf")]
FONT = next(str(p) for p in FONTS if p.exists()).replace("\\", "/").replace(":", r"\:")

# Speaker palettes
SK = "0xB0F0FF"    # Static King — cold cyan
LX = "0xFFFFFF"    # Lydrix — white
KT = "0xFFC978"    # Kat — warm amber
TAG = "0xDDDDDD"

# Each segment: (source | "BLACK" | "TITLE", seconds, [captions])
# caption: (text, colour, start, end) — times within the segment.
TEASER_60 = [
    ("BLACK", 3.5, [("Nexus City runs on The Grid.", SK, 0.6, 3.3)]),
    ("S1-01", 4.0, [("The people trust it.", SK, 0.3, 1.8),
                    ("Before we tear it down —\nwe need to know how fast it fights back.", SK, 1.9, 3.9)]),
    ("S2-02", 2.5, [("Eight million people who never think\nabout the systems keeping them alive.", LX, 0.2, 2.4)]),
    ("S2-04", 2.5, [("I think about them constantly.", LX, 0.3, 2.3)]),
    ("S2-03", 2.5, [("It's not a choice.", LX, 0.5, 2.3)]),
    ("S4-01", 2.0, []),
    ("S4-02", 2.5, []),
    ("S4-04", 2.0, []),
    ("S5-01", 2.5, []),
    ("S5-02", 2.5, []),
    ("S6-01", 2.5, [("That's not a glitch. That's a push.", LX, 0.3, 2.4)]),
    ("S6-04", 3.0, []),
    ("S6-05", 6.0, []),                      # ← music hit lands here (t=32.0)
    ("S6-07", 2.5, []),
    ("S10-01", 2.5, []),
    ("S10-02", 6.0, [("You can use the storage space upstairs.", KT, 0.5, 2.5),
                     ("I'm not moving in.", LX, 2.8, 4.2),
                     ("Sure, mate.", KT, 4.5, 5.8)]),
    ("S12-02", 3.0, [("Find the place he stopped walking.", SK, 0.3, 2.8)]),
    ("S12-03", 4.0, [("Find the warm light.", SK, 0.8, 3.5)]),
    ("TITLE", 4.0, []),
]
HIT_60 = 32.0

TEASER_30 = [
    ("BLACK", 2.0, [("Eight million people who never think\nabout the systems keeping them alive.", LX, 0.3, 2.0)]),
    ("S2-03", 2.5, [("I think about them constantly.", LX, 0.2, 2.3)]),
    ("S5-01", 2.5, []),
    ("S6-01", 2.5, [("That's not a glitch. That's a push.", LX, 0.2, 2.4)]),
    ("S6-05", 6.0, []),                      # hit at t=9.5
    ("S6-07", 2.0, []),
    ("S10-02", 6.0, [("You can use the storage space upstairs.", KT, 0.4, 2.4),
                     ("I'm not moving in.", LX, 2.6, 4.0),
                     ("Sure, mate.", KT, 4.3, 5.6)]),
    ("S12-03", 4.0, [("Find the warm light.", SK, 0.6, 3.4)]),
    ("TITLE", 2.5, []),
]
HIT_30 = 9.5

TEASER_15 = [
    ("S2-03", 2.5, [("It's not a choice.", LX, 0.4, 2.3)]),
    ("S6-05", 6.0, []),                      # hit at t=2.5
    ("S12-03", 4.0, [("Find the warm light.", SK, 0.5, 3.4)]),
    ("TITLE", 2.5, []),
]
HIT_15 = 2.5

CUTS = {"60": (TEASER_60, HIT_60), "30": (TEASER_30, HIT_30), "15": (TEASER_15, HIT_15)}


def run(args: list[str]) -> None:
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffmpeg failed:\n{' '.join(args)}\n{r.stderr[-2000:]}")


def drawtext(tmp: Path, uid: str, text: str, colour: str, start: float,
             end: float, size: int = 44, y: str = "h-260") -> list[str]:
    """One drawtext per line — ffmpeg 8 renders \\n itself as a tofu glyph."""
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
    filters = []
    if src == "BLACK":
        inputs = ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={secs}"]
        chain = "[0:v]"
    elif src == "TITLE":
        inputs = ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={secs}"]
        chain = "[0:v]"
        t1 = tmp / "title1.txt"
        t1.write_text("HYPERFOCUS MODE", encoding="utf-8", newline="\n")
        flicker = "1-0.25*lt(random(1),0.12)"
        tf1 = str(t1).replace("\\", "/").replace(":", r"\:")
        filters.append(
            f"drawtext=fontfile='{FONT}':textfile='{tf1}':fontsize=130"
            f":fontcolor=white:borderw=3:bordercolor=0x22D3EE@0.8"
            f":x=(w-text_w)/2:y=(h-text_h)/2-70"
            f":alpha='min((t-0.2)/0.4,1)*({flicker})':enable='gte(t,0.2)'")
        filters.extend(drawtext(
            tmp, f"seg{idx:02d}tag",
            "Being different is not the problem.\n"
            "The world not understanding you is.",
            TAG, min(1.3, secs - 1.2), secs - 0.1, size=40, y="(h/2)+90"))
    else:
        clip = CLIPS / f"{src}.mp4"
        inputs = ["-i", str(clip)]
        if src in PORTRAIT:
            # blurred darkened fill behind the centred portrait clip
            filters_pre = (
                f"[0:v]split=2[bg][fg];"
                f"[bg]scale={W}:{H}:force_original_aspect_ratio=increase,"
                f"crop={W}:{H},boxblur=24:2,eq=brightness=-0.15[bgb];"
                f"[fg]scale=-2:{H}[fgs];[bgb][fgs]overlay=(W-w)/2:0")
            chain = filters_pre + ","
        else:
            chain = f"[0:v]scale={W}:{H},"
        chain += f"trim=duration={secs},setpts=PTS-STARTPTS"
        chain = "[0:v]" + chain[len("[0:v]"):]  # keep label at front
        filters.append("")  # placeholder so join below adds nothing extra

    for c_idx, (text, colour, start, end) in enumerate(caps):
        filters.extend(drawtext(tmp, f"seg{idx:02d}cap{c_idx}", text,
                                colour, start, end))

    graph = chain if src in ("BLACK", "TITLE") else chain
    extra = ",".join(f for f in filters if f)
    if src in ("BLACK", "TITLE"):
        graph = "[0:v]" + (extra if extra else "null")
    else:
        graph = graph + ("," + extra if extra else "")
    graph += f",fps={FPS},format=yuv420p[v]"

    run(["ffmpeg", "-y", *inputs, "-filter_complex", graph, "-map", "[v]",
         "-an", "-t", str(secs), "-c:v", "libx264", "-preset", "medium",
         "-crf", "18", str(out)])
    return out


def build_cut(name: str, segments: list, hit: float, with_audio: bool) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    total = sum(s[1] for s in segments)
    out = OUT_DIR / f"hyperfocus_mode_teaser_{name}s.mp4"
    with tempfile.TemporaryDirectory(prefix=f"teaser{name}_") as td:
        tmp = Path(td)
        parts = [build_segment(i, src, secs, caps, tmp)
                 for i, (src, secs, caps) in enumerate(segments)]
        concat = tmp / "concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts),
                          encoding="utf-8")
        cue_a, cue_b = MUSIC / "teaser_cue_a_tension.wav", MUSIC / "teaser_cue_b_theme.wav"
        if with_audio and cue_a.exists() and cue_b.exists():
            a_start = max(0.0, hit - 30.0)   # cue A is 30s; lead into the hit
            b_len = total - hit
            graph = (
                f"[1:a]atrim=duration={hit - a_start},afade=t=in:d=1.5,"
                f"afade=t=out:st={hit - a_start - 1.0}:d=1.0,"
                f"adelay={int(a_start * 1000)}|{int(a_start * 1000)}[a];"
                f"[2:a]atrim=duration={b_len},afade=t=in:d=0.05,"
                f"afade=t=out:st={b_len - 2.5}:d=2.5,"
                f"adelay={int(hit * 1000)}|{int(hit * 1000)}[b];"
                f"[a][b]amix=inputs=2:normalize=0,aresample=48000[aud]")
            run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
                 "-i", str(cue_a), "-i", str(cue_b),
                 "-filter_complex", graph, "-map", "0:v", "-map", "[aud]",
                 "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                 "-t", str(total), str(out)])
        else:
            if with_audio:
                print("   ⚠️ music cues not found — cutting silent")
            run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
                 "-c", "copy", str(out)])
    print(f"✅ {out.relative_to(REPO)} ({total:.1f}s)")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cut", default="all", choices=["60", "30", "15", "all"])
    ap.add_argument("--no-audio", action="store_true")
    args = ap.parse_args()
    for name in (["60", "30", "15"] if args.cut == "all" else [args.cut]):
        segments, hit = CUTS[name]
        build_cut(name, segments, hit, not args.no_audio)


if __name__ == "__main__":
    main()
