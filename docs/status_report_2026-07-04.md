# Hyperfocus Mode — Full Repo Audit & Status Report
**Date:** 2026-07-04 · **Auditor:** Claude (full-file sweep) · **Repo:** 154 files · 506 MB · 30+ commits

---

## Executive Summary

Four days ago this repo was **pure pre-production text**. Today it contains a complete, watchable
production: 49 canon-reviewed keyframes, 49 animated clips, a 3-cut scored teaser, and a 4:51
scored Episode 1 rough cut — plus the reusable pipeline that built all of it. Every document in
the repo has been audited and brought in line with reality. One security issue was found and
locked down (never leaked). The project's single most valuable unreleased asset is the **teaser,
finished but not yet posted**.

---

## Inventory — What We've Got

### 🎬 Finished Media (the crown jewels)
| Asset | Location | Size |
|---|---|---|
| Episode 1 rough cut — 4:51, 1080p24, scored | `video/episode_01/hyperfocus_mode_ep01_roughcut.mp4` | 91 MB (repo copy, CRF 23) |
| Episode 1 rough cut — full-quality master | same folder, `*_full.mp4` | 166 MB — **local only, gitignored** |
| Teaser 60s "Find The Warm Light" | `video/teaser/` | 48 MB |
| Teaser 30s social cut | `video/teaser/` | 18 MB |
| Teaser 15s hook | `video/teaser/` | 11 MB |

### 🖼️ Production Assets
| Asset | Count | Notes |
|---|---|---|
| Keyframes (Imagen 4) | **49/49** | `art/generated/episode_01/`, exact shot IDs, all canon-reviewed |
| Animated clips (Veo 3.1 Fast) | **49/49** | `video/clips/episode_01/`, 4–6s each, all probed valid |
| Music cues (MusicGen local) | 3 | tension / hero theme / warm workshop (`audio/music/`) |
| Recorded VO | **0** | ❌ biggest remaining gap — scripts are ready |

### 🛠️ Pipeline Code (all reusable for Episode 2+)
| Script | Role | Battle-tested against |
|---|---|---|
| `production/generate_priority_shots.py` | Imagen keyframe generation, canon anchors baked in (KAT_V1, BOLT, LYDRIX_PLAIN, KING_V1) | prompt-canon violations, garbled prop text |
| `production/animate_teaser_shots.py` | Veo image-to-video with concurrency, 429 backoff (≤30 min), code-8 auto-requeue (≤4×/shot) | a full Veo capacity outage |
| `production/cut_teaser.py` | ffmpeg teaser assembly — 3 cuts, beat-timed music, caption engine | CRLF tofu, drawtext line breaks |
| `production/cut_episode_01.py` | Full-episode assembly — 52 segments, 8-speaker caption palette, 9-placement score, last-frame hold | GitHub 100 MB cap (CRF 23 repo copies) |

### 📖 Writing / Canon (the foundation — all solid)
- `SKILL.md` — master canon bible + 4 production modes (466 lines, the single source of truth)
- `story/` — story bible, full EP1 screenplay (580 lines), world lore, deep-dive recap, opening scene (early draft, superseded by the screenplay but harmless as history)
- `characters/` ×3, `villains/` ×2, `locations/` ×1 — full cast sheets
- `art/episode_01_shot_prompts.md` — all 49 shot prompts · `video/episode_01_motion_notes.md` — motion per shot
- `audio/` — audio guide + 5 voice scripts covering every speaking character

### 📣 Outreach / Business (complete and current)
- `PITCH.md` one-pager · `docs/project_vision.md` · `hyperfocus_mode_funding_plan.md`
- `docs/streamer_pitch_strategy.md` · `marketing/supporter_pitch.md` · `marketing/teaser_trailer_script.md`
- `marketing/social_launch_pack.md` — **ready-to-paste X thread / YouTube / TikTok copy, waiting on you**
- All 6 milestone docs the funding plan called for: ✅ exist

---

## Findings & Fixes (this audit)

### 🔴 F1 — SECURITY: live ecosystem credentials in `.env` (FIXED, no leak)
The repo root held an untracked `.env` containing **HyperCode-ecosystem secrets** (Supabase
service-role key, Meshy API key, Discord webhook, HyperCode API key) — nothing to do with this
project, likely a stray copy. In a public repo, one `git add` away from a serious leak.
**Fixed:** `.env` + `*.env` gitignored; git history verified clean (never committed).
**Recommendation:** move the file out of this repo entirely, and rotate the Supabase
service-role key if its presence here is unexplained.

### 🟡 F2 — Stale status across 4 docs (FIXED)
`README.md`, `docs/project_vision.md`, and `production/pipeline_plan.md` still described
keyframe generation as "up next" and the pilot as future work. All now reflect reality
(everything through the rough cut ✅, Stage 4 Outreach = current). `video/teaser_shotlist.md`
had a stray mid-tracker status line — cleaned.

### 🟡 F3 — `art/images/` false tracker (FIXED with note)
`art/images/README.md` claimed 10 images "✅ Generated" but every folder holds only `.gitkeep` —
those images were made in early Perplexity sessions and never saved. A prominent note now
redirects to `art/generated/episode_01/` and explains the folders are reserved for future
standalone concept art.

### 🟡 F4 — The "39 shots" myth (FIXED earlier, confirmed dead)
Several docs originally said Episode 1 = 39 shots; the shot map has always been **49**. All
references corrected; checklist total updated.

### 🟢 F5 — Legacy/duplicate docs (no action needed, noted for awareness)
- `story/opening_scene.md` — early draft superseded by the full screenplay; harmless history
- `art/generated/*.md` ×2 — Perplexity-era image descriptions; harmless history
- `story/deep_dive_recap.md` — accurate summary of the canon, still consistent

### 🟢 F6 — No LICENSE file (flagged, deliberately not auto-fixed)
The repo is public with no license, which means **all rights reserved by default** — arguably
correct for creative IP you intend to pitch commercially. Worth a conscious decision: keep
as-is (strongest IP position) or add an explicit "no reuse" notice to the README.

---

## Costs to Date (entire visual production)
| Item | Approx |
|---|---|
| Imagen 4 — 49 keyframes + ~8 regens | ~$2–3 |
| Veo 3.1 Fast — 49 clips + 5 retries | ~$25–30 |
| MusicGen — 3 cues | $0 (local CPU) |
| ffmpeg assembly | $0 |
| **Total** | **~$30 for a watchable episode** |

---

## The Gap List (what stands between rough cut and pilot v1)
1. **Post the teaser** — zero work left, `marketing/social_launch_pack.md` is copy-paste ready
2. **Record VO** — 5 scripts in `audio/voice_scripts/`; cut engine swaps captions → voice
3. **Sound design beds** — per `audio/episode_01_audio_guide.md` (ambience, Hyperfocus signature FX, workshop room tone)
4. **Fine cut** — pacing pass, glitch transitions, music timed to VO instead of captions
5. *(Optional)* standalone character sheets for `art/images/` if wanted for pitch decks
6. *(Decision)* LICENSE / rights notice
7. *(Hygiene)* move `.env` out of the repo folder; rotate the Supabase key if unexplained

---

## Bottom Line

**Everything the funding plan asked for exists.** The repo is exactly what it was designed to
be: public proof that this project ships. The next win costs nothing to build because it's
already built — it just needs posting.

*One shot counts. Fifty-two shipped.*
