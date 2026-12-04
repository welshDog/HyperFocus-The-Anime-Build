# Hyperfocus Mode — Production Pipeline Plan
## How this anime gets built in stages — no studio required on day one

**Strategy:** small production units → teaser → pilot proof-of-concept → outreach. Every stage produces something shippable on its own.

---

## The Stack

| Stage | Tool | What it does |
|---|---|---|
| Keyframe generation | Vertex AI Imagen (via MCP) — or Midjourney / Leonardo | Stills from `art/episode_01_shot_prompts.md` |
| Animation | Vertex AI Veo (image-to-video) — or Picsart Flow / ComfyUI | Keyframes → 3–5s clips using `video/episode_01_motion_notes.md` |
| Voice | Local recording + alt takes | Scripts in `audio/voice_scripts/` |
| Sound + music | Per `audio/episode_01_audio_guide.md` | Ambience beds, Hyperfocus signature effect, temp cues |
| Finishing | DaVinci Resolve / Fusion | Assembly, glitch transitions, grade, export |

Setup for the AI generation layer: [`../docs/vertex_ai_mcp_setup.md`](../docs/vertex_ai_mcp_setup.md) — estimated full Episode 1 generation run: **~$10–20**.

---

## The Stages

### Stage 0 — Lock the look ✅ DONE (via anchor prompts)
- Canon anchor prompts in [`../art/character_consistency_pack.md`](../art/character_consistency_pack.md) + versioned anchors baked into `generate_priority_shots.py` (KAT_V1, BOLT, LYDRIX_PLAIN, KING_V1)
- *Standalone character sheets in `art/images/characters/` remain optional — anchors proved sufficient in production*
- **Gate passed:** consistent cast across all 49 shots

### Stage 1 — Prove the style (6 shots) ✅ DONE 2026-07-03
- 6 priority keyframes generated + canon-reviewed (S1-03, S2-03, S4-04, S6-05, S10-02, S12-03)
- **Gate passed:** all 6 look like the same show

### Stage 2 — Teaser run (17 shots) ✅ DONE 2026-07-04
- All 17 shots generated + animated; teaser cut via `cut_teaser.py` (ffmpeg, not Resolve)
- Dialogue as styled captions (VO pass pending); temp score via MusicGen
- 60s/30s/15s cuts in `video/teaser/` — **publish = next action** ([launch pack](../marketing/social_launch_pack.md))

### Stage 3 — Full Episode 1 (49 shots) ✅ ROUGH CUT DONE 2026-07-04
- All 49 keyframes (Imagen 4) + all 49 clips (Veo 3.1 Fast)
- 4:51 scored rough cut via `cut_episode_01.py` → `video/episode_01/`
- **Remaining for pilot v1:** VO recording, sound design beds, fine cut
- Track progress in [`episode_01_finish_checklist.md`](episode_01_finish_checklist.md)

### Stage 3b — Vertical cuts ✅ DONE 2026-12-04
- Four 1080×1920 posts via `cut_tiktok.py` → `video/tiktok/` (15s, 8.5s, 6.5s, ~59s)
- Placeholder voices (`make_vo.py`, Kokoro) + word-by-word captions timed with Whisper
- Episodes 2–4 written (screenplays + shot lists) ready for generation

### ⏸️ PAUSED — generation needs funds
- Google billing is off. Resume with [`../docs/PICKUP_WHEN_FUNDED.md`](../docs/PICKUP_WHEN_FUNDED.md)

### Stage 4 — Outreach 🔨 CURRENT STAGE
- Festivals, grants, community, then streamers — per [`../hyperfocus_mode_funding_plan.md`](../hyperfocus_mode_funding_plan.md) and [`../docs/streamer_pitch_strategy.md`](../docs/streamer_pitch_strategy.md)

---

## File Discipline

```text
art/images/characters/        ← character sheets (Stage 0)
art/generated/episode_01/     ← keyframes, named by shot ID (S1-01.png …)
video/clips/episode_01/       ← animated clips (S1-01.mp4 …)
audio/voice/episode_01/       ← recorded VO
project/                      ← Resolve timeline files
```

Exact shot IDs everywhere. A shot isn't done until the file is named and in the right folder.

---

## ND-Friendly Working Rules

- **One shot counts.** If stuck, finish one shot.
- Every stage has a gate — stop and celebrate at gates, don't blur into the next stage.
- Batch same-type work (all generations, then all reviews) — fewer context switches.
- Publish behind-the-scenes notes at each gate: the public build IS the marketing.

---

*WelshDog — Hyperfocus Mode Series*
