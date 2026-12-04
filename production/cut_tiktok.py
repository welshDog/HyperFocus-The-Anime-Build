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
from cut_teaser import CLIPS, FONT, KT, LX, REPO, SK, TAG, drawtext, run  # noqa: E402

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
    if src == "BLACK":
        inputs = ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={secs}"]
        chain = "[0:v]"
    elif src == "TITLE":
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
    if src in ("TITLE", "BLACK"):
        graph = "[0:v]" + (extra if extra else "null")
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
                  f"alimiter=limit=0.89:level=disabled[aud]")
        run(["ffmpeg", "-y", *inputs, "-filter_complex", graph,
             "-map", "0:v", "-map", "[aud]", "-c:v", "copy", "-c:a", "aac",
             "-b:a", "192k", "-movflags", "+faststart", "-t", str(total), str(out)])
    print(f"OK {out.relative_to(REPO)} ({total:.1f}s)"
          + (f" + {len(vo)} temp VO line(s)" if vo else ""))


CLIP_SECS = {}


def clip_len(src):
    """Length of a source clip in seconds (cached); 99 for generated BLACK/TITLE."""
    if src in ("BLACK", "TITLE"):
        return 99.0
    if src not in CLIP_SECS:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", str(CLIPS / f"{src}.mp4")],
                           capture_output=True, text=True)
        CLIP_SECS[src] = float(r.stdout.strip())
    return CLIP_SECS[src]


# 60s cut: (source, shortest duration, [(voice line id, wanted offset in shot)]).
# Shots stretch to fit their voice lines (up to the clip's own length); a line that
# still runs over carries on across the next cut, like a film voice-over.
TIMELINE_60 = [
    ("BLACK", 2.0, [("SK_runs_on_grid", 0.3)]),
    ("S1-01", 4.0, [("SK_people_trust", 0.2), ("SK_tear_down", 1.6)]),
    ("S2-02", 2.5, [("LX_eight_million", 0.2)]),
    ("S2-04", 2.5, [("LX_think_constantly", 0.3)]),
    ("S2-03", 2.5, [("LX_not_a_choice", 0.5)]),
    ("S4-01", 2.0, []), ("S4-02", 2.0, []), ("S4-04", 1.5, []),
    ("S5-01", 2.0, []), ("S5-02", 2.0, []),
    ("S6-01", 2.5, [("LX_push", 0.3)]),
    ("S6-04", 2.0, []),
    ("S6-05", 6.0, []),          # the music hit lands on the cut to this shot
    ("S6-07", 2.5, []), ("S10-01", 2.0, []),
    ("S10-02", 6.0, [("KT_storage", 0.4), ("LX_not_moving_in", 2.8),
                     ("KT_sure_mate", 4.5)]),
    ("S12-02", 3.0, [("SK_stopped_walking", 0.3)]),
    ("S12-03", 4.0, [("SK_warm_light", 0.8)]),
    ("TITLE", 4.0, []),
]
SPEAKER_COLOUR = {"LX": LX, "SK": SK, "KT": KT}


def schedule(timeline):
    """Place voice lines and size each shot. Returns (segs, vo, words, hit, total)."""
    t, vo_end = 0.0, 0.0
    segs, vo, words, hit = [], [], [], None
    for src, min_dur, lines in timeline:
        if src == "S6-05":
            hit = t
        end_of_lines = t
        for lid, hint in lines:
            at = max(t + hint, vo_end + 0.2)
            v = VO[lid]
            vo.append((lid, at))
            vo_end = at + v["end"]
            end_of_lines = max(end_of_lines, vo_end)
            colour = SPEAKER_COLOUR[v["speaker"]]
            for i, w in enumerate(v["words"]):
                start = at + w["start"] - 0.03
                nxt = (at + v["words"][i + 1]["start"] - 0.03
                       if i + 1 < len(v["words"]) else at + v["end"] + 0.35)
                words.append((w["w"].upper().rstrip(".,!?"), colour, start, nxt))
        dur = min(max(min_dur, end_of_lines + 0.25 - t), clip_len(src))
        segs.append((src, round(dur, 2), []))
        t += round(dur, 2)
    words.sort(key=lambda w: w[2])
    # one word on screen at a time: never let a word run into the next one
    words = [(w, c, s, min(e, words[i + 1][2]) if i + 1 < len(words) else e)
             for i, (w, c, s, e) in enumerate(words)]
    return segs, vo, words, hit, t


def build_long(name, timeline):
    """Full-length cut with continuous music (hit on S6-05), ducked temp VO, and
    word-by-word captions drawn across the whole timeline (they can span cuts)."""
    segs, vo, words, hit, total = schedule(timeline)
    print(f"{name}: {total:.1f}s, music hit at {hit:.1f}s, {len(vo)} voice lines")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / name
    cue_a = REPO / "audio" / "music" / "teaser_cue_a_tension.wav"
    cue_b = REPO / "audio" / "music" / "teaser_cue_b_theme.wav"
    with tempfile.TemporaryDirectory(prefix="tiktok60_") as td:
        tmp = Path(td)
        parts = [segment(i, *s, tmp) for i, s in enumerate(segs)]
        concat = tmp / "concat.txt"
        concat.write_text("".join(f"file '{p.as_posix()}'" + chr(10) for p in parts),
                          encoding="utf-8")
        joined = tmp / "joined.mp4"
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
             "-c", "copy", str(joined)])
        caps = tmp / "captioned.mp4"
        chain = ",".join(pop_word(tmp, f"w{i}", *w, y="1385") for i, w in enumerate(words))
        run(["ffmpeg", "-y", "-i", str(joined), "-vf", chain + ",format=yuv420p",
             "-c:v", "libx264", "-preset", "medium", "-crf", "17", str(caps)])
        # music: cue A leads into the hit, cue B (theme) carries on after it
        a_start = max(0.0, hit - 30.0)
        b_len = total - hit
        graph = (
            f"[1:a]atrim=duration={hit - a_start},afade=t=in:d=1.5,"
            f"afade=t=out:st={hit - a_start - 1.0}:d=1.0,"
            f"adelay={int(a_start * 1000)}|{int(a_start * 1000)}[a];"
            f"[2:a]atrim=duration={b_len},afade=t=in:d=0.05,"
            f"afade=t=out:st={b_len - 2.5}:d=2.5,"
            f"adelay={int(hit * 1000)}|{int(hit * 1000)}[b];"
            f"[a][b]amix=inputs=2:normalize=0,aresample=48000[mus]")
        inputs = ["-i", str(caps), "-i", str(cue_a), "-i", str(cue_b)]
        vparts = []
        for i, (lid, at) in enumerate(vo):
            inputs += ["-i", str(VO_DIR / f"{lid}.wav")]
            ms = int(at * 1000)
            vparts.append(f"[{i + 3}:a]aresample=48000,volume=1.6,"
                          f"adelay={ms}|{ms}[v{i}]")
        graph += (";" + ";".join(vparts) + ";" +
                  "".join(f"[v{i}]" for i in range(len(vo))) +
                  f"amix=inputs={len(vo)}:normalize=0,apad=whole_dur={total}[vo];"
                  f"[vo]asplit=2[vsc][vmix];"
                  f"[mus][vsc]sidechaincompress=threshold=0.02:ratio=10:"
                  f"attack=15:release=350[duck];"
                  f"[duck][vmix]amix=inputs=2:normalize=0,"
                  f"afade=t=in:d=0.1,afade=t=out:st={total - 1.0}:d=1.0,"
                  f"alimiter=limit=0.89:level=disabled[aud]")
        run(["ffmpeg", "-y", *inputs, "-filter_complex", graph, "-map", "0:v",
             "-map", "[aud]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-movflags", "+faststart", "-t", str(total), str(out)])
    print(f"OK {out.relative_to(REPO)} ({total:.1f}s)")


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
    if all(lid in VO for _, _, ls in TIMELINE_60 for lid, _ in ls):
        build_long("tiktok_4_full_60s.mp4", TIMELINE_60)
    else:
        print("60s cut skipped - run production/make_vo.py to make all voice lines")


if __name__ == "__main__":
    main()
