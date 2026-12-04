# Pickup Guide — Resume When Funds Are Back
## Hyperfocus Mode — The Anime Build · paused 4 December 2026

> **Working rule still applies:** if stuck, finish one shot. One shot counts.

This is the "where we left off" page. Read this first when you come back.

---

## 1. Where things stand (4 Dec 2026)

| Area | State |
|---|---|
| Episode 1 | ✅ Rough cut done (4:51, scored). Needs real voice-over, sound design, fine cut → pilot v1. |
| Teaser (60/30/15s) | ✅ Done, **not yet posted** |
| Vertical TikTok posts | ✅ 4 made, in `video/tiktok/` (15s hook, 8.5s power shot, 6.5s villain line, ~59s full). **They use placeholder voices.** |
| Episode 2 "Signal Noise" | ✅ Screenplay + 69-shot list drafted. Nothing generated yet. |
| Episode 3 "Dead Zone" | ✅ Screenplay + 73-shot list drafted. Nothing generated yet. |
| Episode 4 "Grid Day" | ✅ Screenplay + 71-shot list drafted. Nothing generated yet. |
| AI image/video generation | ⏸️ **Paused: Google Cloud billing is off** on project `hyperfocus-anime` |
| Voice-over (real) | ⏳ Scripts ready for Episode 1; not recorded |

**Why it's paused:** every Vertex AI call returns `403 — This API method requires billing to be enabled` (checked 4 Dec 2026). Nothing is broken in the code. It needs billing re-linked, which needs funds.

---

## 2. First 30 minutes when funds are back

1. **Re-link billing** on Google Cloud for project `hyperfocus-anime` (Console → Billing). Add a **budget alert** (e.g. £20) so a mistake can't run away.
2. **Run the model check** (generates nothing, costs about nothing):
   ```
   python production/probe_vertex_models.py
   ```
   - `LIVE` / `200` → use that model.
   - `404` → retired. Move to the next candidate in the list.
3. **If Imagen 4 is gone:** edit the `MODELS` list at the top of `production/generate_priority_shots.py` to a model the probe shows as live (Google is moving image generation to its Gemini-native image models). Likewise `MODELS` in `production/animate_teaser_shots.py` for Veo. The probe lists the candidates.
4. **Generate character sheets before anything else.** Wren, Overclock and Pryce are new and appear across several episodes. Their prompts are in the "Before you generate" part of each shot list. Lock their look first (bump the consistency pack to v1.1 when you approve them).
5. **Do ONE shot** from Episode 2 and check it against the anchors. Then continue.

**Rough budget:** `docs/vertex_ai_mcp_setup.md` estimated all of Episode 1 at about $10–20. Episodes 2–4 have about 45% more shots each, so expect roughly **$15–30 per episode**. These are estimates; check current Google pricing before a big run.

---

## 3. What you can do without funds

- **Post the teaser.** The vertical files are ready in `video/tiktok/` and the launch pack is in `marketing/social_launch_pack.md`. Start with `tiktok_1_hook_15s.mp4`. (Remember the voices in those cuts are placeholders.)
- **Record the real voices.** `python production/record_vo.py`. Scripts are in `audio/voice_scripts/`. Start with Lydrix's teaser lines ("It's not a choice.", "I think about them constantly."), then the Static King's.
- **Try the free video tools** on one existing keyframe (see section 6).
- **Review the three screenplay drafts.** Each ends with "Writer's notes" listing the decisions only you can make (see section 5).
- **Sound design** for Episode 1 (beds, the Hyperfocus signature effect) per `audio/episode_01_audio_guide.md`.

---

## 4. Re-running the tools I built

**Vertical TikTok cuts**
```
python production/cut_tiktok.py        # rebuilds all four posts into video/tiktok/
```
Needs ffmpeg on PATH, the Episode 1 clips in `video/clips/episode_01/` and the 15s teaser in `video/teaser/`.

**Temporary voices + word-by-word caption timings**
```
C:\Users\Lyndz\tools\hf-voice\venv\Scripts\python.exe production\make_vo.py
```
This runs in its own environment (outside the repo) holding Kokoro TTS and faster-whisper, plus the model files in `C:\Users\Lyndz\tools\hf-voice\models\`. It writes `audio/voice_temp/` (voices + `captions.json`). Then re-run `cut_tiktok.py`.

**Swapping in your real voice later:** record the lines, then replace the matching files in `audio/voice_temp/` (same file names, e.g. `LX_not_a_choice.wav`) and re-run the Whisper step to get fresh caption timings. *(Today `make_vo.py` regenerates the Kokoro voices every run, so a small `--from-wav` option would be needed to keep your recordings. That's a ~20-minute change.)*

---

## 5. Decisions waiting for you

Each draft's last section has the full list. The short version:

**Episode 2 — "Signal Noise"**
- Keep **Inspector Pryce** (new, not a villain)?
- Keep the **double tap** and **ten-minute timer** as canon (Kat's ND supports shown as tools)?
- Is it OK that Lydrix's voice reveals a technopath to Grid Watch?

**Episode 3 — "Dead Zone"**
- **Wren**: keep her as a late-teens "Listener" (hears what machines want)?
- Keep **Tram 4** (can't be killed because it was already dead)?
- Is **Pryce writing "unoccupied"** too fast a turn?
- Want a **harder fight**? The two villains cancel each other out.

**Episode 4 — "Grid Day"**
- Is **Lydrix saying his name on air** too early?
- Is **Wren stopping Overclock by empathy** too strong too fast?
- Want **Nexus** harder (it isn't the villain here)?
- Pryce has turned twice in one episode. Soften one?

> Nothing in the Episode 2–4 drafts is canon until you say so. Wren, Pryce, Voss, Tomos, Idris, Cai and Mrs. Hughes are all marked v0.1.

---

## 6. Free video tools to try while waiting

Findings from 4 Dec 2026 web research (numbers move often; check each site):

| Tool | Reported free allowance | Note |
|---|---|---|
| Dreamina / Seedance | ~100–120 credits/day, mostly no watermark | Best for anime with audio |
| Kling | ~66 credits/day, watermarked, 720p | Best for action and motion |
| Google Flow (Veo 3.1 Lite) | ~50 credits/day, ~5 clips | Same model family you already use |
| PixVerse | ~30/day + 60 at sign-up | Anime specialist |

**Test plan:** one keyframe (e.g. Kat or the Static King), the same motion prompt in each tool, compare against the existing Veo 3.1 Fast clip. Judge on **staying on-model** and whether the glitch effects survive.

⚠️ **Not checked:** whether free-tier output may be used commercially (matters if the series is monetised). Read each tool's terms first.

**Running models locally isn't an option on this laptop.** It has Intel integrated graphics and about 8 GB of RAM. A rented cloud GPU would be the route for open models like Wan 2.2.

---

## 7. Deadlines and loose ends

- **Meshy 7 retires on 31 Dec 2026** for image-to-3D (per Meshy's API changelog; Meshy 7.1 is the newer model). The Bolt figurine pipeline script is **not in this repo**, so find where it lives and check which model it calls before then. The `MESHY_API_KEY` sits in the git-ignored `.env`, which also holds other ecosystem credentials, so it should never be committed.
- **Imagen deprecation:** official dates conflict between sources (30 Jun 2026 in Google's notes; a third-party blog says 17 Aug 2026 for the Gemini API). The probe settles it.
- **`production/__pycache__/`** is now in `.gitignore`.
- **Launch pack** still lists the old 16:9 teaser for TikTok. It now points at the vertical files.

---

## 8. What was added in this session (for the record)

| File | What |
|---|---|
| `production/cut_tiktok.py` | Builds the 4 vertical posts (push-in on the power shot, ducked music, word-by-word captions, retimed 60s cut) |
| `production/make_vo.py` | Placeholder voices (Kokoro) + Whisper word timings, stretched to the real speech |
| `production/probe_vertex_models.py` | Free check of which Imagen/Veo model IDs work |
| `video/tiktok/` | The 4 vertical posts |
| `audio/voice_temp/` | Placeholder voice lines + `captions.json` |
| `story/episode_02_draft.md`, `episode_03_draft.md`, `episode_04_draft.md` | Screenplay drafts |
| `art/episode_02_shot_prompts.md`, `episode_03_…`, `episode_04_…` | Shot lists (69 + 73 + 71 shots) |

---

*Paused with love. Pick up the first shot, and one shot counts.*
