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

### Stage 0 — Lock the look ✅ ready to run
- Generate character sheets from [`../art/character_consistency_pack.md`](../art/character_consistency_pack.md)
- Save to `art/images/characters/` — these are the reference images for everything after
- **Gate:** Lydrix, Kat, Bolt, Static King each have an approved sheet

### Stage 1 — Prove the style (6 shots)
- Generate the 6 priority keyframes: **S1-03, S2-03, S4-04, S6-05, S10-02, S12-03**
- Review against canon; adjust anchor prompts if needed, bump pack version
- **Gate:** all 6 look like the same show

### Stage 2 — Teaser run (~17 shots)
- Generate + animate only the shots in [`../video/teaser_shotlist.md`](../video/teaser_shotlist.md)
- Record teaser VO pulls (Lydrix, Kat, Static King)
- Cut the **60-second teaser** in Resolve, then derive the 30s and 15s cuts
- **Gate:** teaser published — this is the first public proof-of-concept and the funding asset

### Stage 3 — Full Episode 1 (39 shots)
- Generate remaining keyframes → animate all clips → full VO → sound design
- Assemble per [`episode_01_assembly_guide.md`](episode_01_assembly_guide.md)
- Track progress in [`episode_01_finish_checklist.md`](episode_01_finish_checklist.md)
- **Gate:** pilot proof-of-concept exported

### Stage 4 — Outreach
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
