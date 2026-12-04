#!/usr/bin/env python3
"""Cut the 15s hook teaser into vertical 1080x1920 TikTok / Reels / Shorts posts.

Usage:
    python production/cut_tiktok.py

Needs the 15s teaser (for its scored audio) and the Episode 1 clips.
Outputs to video/tiktok/:
  tiktok_1_hook_15s.mp4     full 15s hook
  tiktok_2_power_8_5s.mp4     the Hyperfocus activation moment + title
  tiktok_3_warm_light_6_5s.mp4  Static King's line + title

Captions sit around 70% down the frame, clear of TikTok's bottom UI.
Reuses fonts, palettes and caption fades from cut_teaser.py.
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cut_teaser import CLIPS, FONT, LX, REPO, SK, TAG, drawtext, run  # noqa: E402

W, H, FPS = 1080, 1920, 24
SRC_15 = REPO / "video" / "teaser" / "hyperfocus_mode_teaser_15s.mp4"
OUT_DIR = REPO / "video" / "tiktok"
CAP_Y = "1330"
VO_DIR = REPO / "audio" / "voice_temp"   # made by production/make_vo.py
VO = (json.loads((VO_DIR / "captions.json").read_text(encoding="utf-8"))
      if (VO_DIR / "captions.json").exists() else {})


def vo_caption(lid, at, seg_offset, colour, seg_secs):
    """Word-by-word captions for temp VO `lid` placed at absolute time `at`.
    Returns [(WORD, colour, start, end)] relative to the segment: one word on
    screen at a time, each lasting until the next word starts."""
    if lid not in VO:
        text = {"LX_not_a_choice": "It's not a choice.",
                "SK_warm_light": "Find the warm light."}[lid]
        return [(text.upper().rstrip("."), colour, max(at - seg_offset, 0.0),
                 min(at + 2.5 - seg_offset, seg_secs - 0.1))]
    words = VO[lid]["words"]
    caps = []
    for i, w in enumerate(words):
        start = at + w["start"] - 0.03
        end = (at + words[i + 1]["start"] - 0.03 if i + 1 < len(words)
               else at + VO[lid]["end"] + 0.35)
        caps.append((w["w"].upper().rstrip(".,!?"), colour,
                     max(start - seg_offset, 0.0),
                     min(end - seg_offset, seg_secs - 0.1)))
    return caps


def pop_word(tmp, uid, text, colour, start, end, size=118, y="1290"):
    """One big outlined word that snaps in (0.06s fade) and holds until `end`."""
    tf_path = tmp / f"{uid}.txt"
    tf_path.write_text(text, encoding="utf-8")
    tf = str(tf_path).replace("\\", "/").replace(":", r"\:")
    fade = f"min((t-{start})/0.06,1)"
    return (f"drawtext=fontfile='{FONT}':textfile='{tf}':fontsize={size}"
            f":fontcolor={colour}:borderw=7:bordercolor=black@0.95"
            f":shadowx=3:shadowy=3:shadowcolor=black@0.6"
            f":x=(w-text_w)/2:y={y}:alpha='{fade}'"
            f":enable='between(t,{start},{end})'")


def segment(idx, src, secs, caps, tmp):
    """Render one silent 1080x1920 segment."""
    out = tmp / f"seg{idx:02d}.mp4"
    filters = []
    if src == "TITLE":
        inputs = ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={secs}"]
        chain = "[0:v]"
        t1 = tmp / "title1.txt"
        t1.write_text("HYPERFOCUS MODE", encoding="utf-8", newline="\n")
        tf1 = str(t1).replace("\\", "/").replace(":", r"\:")
        flicker = "1-0.25*lt(random(1),0.12)"
        filters.append(
            f"drawtext=fontfile='{FONT}':textfile='{tf1}':fontsize=100"
            f":fontcolor=white:borderw=3:bordercolor=0x22D3EE@0.8"
            f":x=(w-text_w)/2:y=(h-text_h)/2-110"
            f":alpha='min((t-0.2)/0.4,1)*({flicker})':enable='gte(t,0.2)'")
        filters.extend(drawtext(
            tmp, f"s{idx}tag",
            "Being different is not the problem.\n"
            "The world not understanding you is.",
            TAG, min(1.3, secs - 1.2), secs - 0.1, size=44, y="(h/2)+30"))
    else:
        inputs = ["-i", str(CLIPS / f"{src}.mp4")]
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height", "-of", "csv=p=0",
             str(CLIPS / f"{src}.mp4")], capture_output=True, text=True).stdout
        w, h = (int(x) for x in probe.strip().split(","))
        if h > w:   # portrait clip: fill the frame
            chain = f"[0:v]scale={W}:{H}:flags=lanczos,"
        else:       # landscape clip: 4:3 window with a slow push-in, over a blurred fill
            box_h = 810
            chain = (f"[0:v]split=2[bg][fg];[bg]scale={W}:{H}:"
                     f"force_original_aspect_ratio=increase,crop={W}:{H},"
                     f"boxblur=30:3,eq=brightness=-0.2[bgb];"
                     # start 1440px wide (75% of the frame), push in to ~1.35x
                     f"[fg]scale=w='1440*(1+0.35*t/{secs})':h=-2:eval=frame:flags=bicubic,"
                     f"crop={W}:{box_h}:x='(iw-ow)/2':y='(ih-oh)*0.4'[fgs];"
                     f"[bgb][fgs]overlay=0:({H}-{box_h})/2,")
        chain += f"trim=duration={secs},setpts=PTS-STARTPTS"
    for c_idx, (text, colour, start, end) in enumerate(caps):
        filters.append(pop_word(tmp, f"s{idx}c{c_idx}", text, colour, start, end))
    extra = ",".join(filters)
    if src == "TITLE":
        graph = "[0:v]" + extra
    else:
        graph = chain + ("," + extra if extra else "")
    graph += f",fps={FPS},format=yuv420p[v]"
    run(["ffmpeg", "-y", *inputs, "-filter_complex", graph, "-map", "[v]",
         "-an", "-t", str(secs), "-c:v", "libx264", "-preset", "medium",
         "-crf", "17", str(out)])
    return out


def build(name, segs, audio_ranges, vo=()):
    """segs: [(src, secs, caps)]; audio_ranges: [(start, end)] cut from the 15s cut;
    vo: [(voice_id, at_seconds)] temp voice-over laid over the music (music ducks)."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / name
    total = sum(s[1] for s in segs)
    vo = [(lid, at) for lid, at in vo if (VO_DIR / f"{lid}.wav").exists()]
    with tempfile.TemporaryDirectory(prefix="tiktok_") as td:
        tmp = Path(td)
        parts = [segment(i, *s, tmp) for i, s in enumerate(segs)]
        concat = tmp / "concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'" + chr(10) for p in parts),
                          encoding="utf-8")
        vid = tmp / "video.mp4"
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
             "-c", "copy", str(vid)])
        labels, trims = [], []
        for i, (a, b) in enumerate(audio_ranges):
            trims.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]")
            labels.append(f"[a{i}]")
        graph = (";".join(trims) + ";" + "".join(labels) +
                 f"concat=n={len(labels)}:v=0:a=1,aresample=48000[mus]")
        inputs = ["-i", str(vid), "-i", str(SRC_15)]
        if vo:
            vparts = []
            for i, (lid, at) in enumerate(vo):
                inputs += ["-i", str(VO_DIR / f"{lid}.wav")]
                ms = int(at * 1000)
                vparts.append(f"[{i + 2}:a]aresample=48000,volume=1.6,"
                              f"adelay={ms}|{ms}[v{i}]")
            graph += ";" + ";".join(vparts) + ";" + "".join(
                f"[v{i}]" for i in range(len(vo))) +                 f"amix=inputs={len(vo)}:normalize=0,apad=whole_dur={total}[vo];"                 f"[vo]asplit=2[vsc][vmix];"                 f"[mus][vsc]sidechaincompress=threshold=0.02:ratio=10:"                 f"attack=15:release=350[duck];"                 f"[duck][vmix]amix=inputs=2:normalize=0,"
        else:
            graph += ";[mus]"
        graph += (f"afade=t=in:d=0.1,afade=t=out:st={total - 1.0}:d=1.0,"
                  f"alimiter=limit=0.95[aud]")
        run(["ffmpeg", "-y", *inputs, "-filter_complex", graph,
             "-map", "0:v", "-map", "[aud]", "-c:v", "copy", "-c:a", "aac",
             "-b:a", "192k", "-movflags", "+faststart", "-t", str(total), str(out)])
    print(f"OK {out.relative_to(REPO)} ({total:.1f}s)"
          + (f" + {len(vo)} temp VO line(s)" if vo else ""))


def main():
    if not SRC_15.exists():
        sys.exit(f"missing {SRC_15}")
    if not VO:
        print("no temp VO found - run production/make_vo.py first; cutting without voices")
    build("tiktok_1_hook_15s.mp4", [
        ("S2-03", 2.5, vo_caption("LX_not_a_choice", 0.35, 0, LX, 2.5)),
        ("S6-05", 6.0, []),
        ("S12-03", 4.0, vo_caption("SK_warm_light", 9.0, 8.5, SK, 4.0)),
        ("TITLE", 2.5, []),
    ], [(0, 15)], vo=[("LX_not_a_choice", 0.35), ("SK_warm_light", 9.0)])
    build("tiktok_2_power_8_5s.mp4", [
        ("S6-05", 6.0, []),
        ("TITLE", 2.5, []),
    ], [(2.5, 8.5), (12.5, 15)])
    build("tiktok_3_warm_light_6_5s.mp4", [
        ("S12-03", 4.0, vo_caption("SK_warm_light", 0.5, 0, SK, 4.0)),
        ("TITLE", 2.5, []),
    ], [(8.5, 15)], vo=[("SK_warm_light", 0.5)])


if __name__ == "__main__":
    main()
