# Hyperfocus Mode — Teaser Shotlist
## "Find The Warm Light" — the minimum viable asset run

**Purpose:** the 60-second teaser needs only **17 of Episode 1's 39 shots**. This is the smallest production run that yields a publishable proof-of-concept — and the 30s/15s cuts fall out of it for free.

**Sources:** prompts in [`../art/episode_01_shot_prompts.md`](../art/episode_01_shot_prompts.md) · motion in [`../video/episode_01_motion_notes.md`](episode_01_motion_notes.md) · script in [`../marketing/teaser_trailer_script.md`](../marketing/teaser_trailer_script.md) · character anchors in [`../art/character_consistency_pack.md`](../art/character_consistency_pack.md)

---

## The 17 Shots

Generate in this order — priority shots (⭐) first, they gate the style.

| # | Shot ID | Shot | Teaser beat | Used in cut |
|---|---|---|---|---|
| 1 | ⭐ S6-05 | HERO — Hyperfocus Mode activates | 0:32 music hit — THE shot | 60s / 30s / 15s |
| 2 | ⭐ S2-03 | CU Lydrix face — holding it together | "I think about them constantly." | 60s / 30s / 15s |
| 3 | ⭐ S12-03 | CU Static King — final line | "Find the warm light." | 60s / 30s / 15s |
| 4 | ⭐ S10-02 | LS first meeting — Kat in doorway | The offer | 60s / 30s |
| 5 | ⭐ S4-04 | CU Static King — first face reveal | Villain reveal | 60s |
| 6 | S1-01 | EST The Grid — perfect state | Cold open | 60s |
| 7 | S2-02 | MS Lydrix from behind in crowd | Intro Lydrix | 60s |
| 8 | S2-04 | POV tech-sense data auras | The city screaming at him | 60s |
| 9 | S4-01 | EST The Undercroft | Villain base | 60s |
| 10 | S4-02 | MS The Static — full lineup | The crew | 60s |
| 11 | S5-01 | EST cascade begins | Systems failing | 60s / 30s |
| 12 | S5-02 | MS bus trapped, doors locked | Stakes | 60s |
| 13 | S6-01 | MS Lydrix stops — feels the break | "That's not a glitch. That's a push." | 60s / 30s |
| 14 | S6-04 | LS Lydrix at the centre | Before activation | 60s |
| 15 | S6-07 | LS systems restore | City breathes again | 60s / 30s |
| 16 | S10-01 | EST Make It Work exterior — dusk | The warm light | 60s |
| 17 | S12-02 | LS Static King at the city map | He sees the amber light | 60s |

*(S1-03 title card is also a priority generation for Episode 1, but the teaser uses its own HYPERFOCUS MODE title card — build that as a motion-graphics element in Resolve, not an AI shot.)*

---

## Per-Shot Pipeline

For each shot:
1. **Generate** keyframe from its prompt (character anchors + reference images loaded) → `art/generated/episode_01/<ID>.png`
2. **Animate** per its motion note, 24fps, 3–5s → `video/clips/episode_01/<ID>.mp4`
3. **Tick it** in the tracker below

---

## Audio Needed for the Teaser

| Element | Source |
|---|---|
| Lydrix VO pulls | `audio/voice_scripts/episode_01_lydrix_vo.md` — "Eight million people…", "It's not a choice.", "That's not a glitch. That's a push." |
| Kat lines | `audio/voice_scripts/episode_01_kat.md` — "You can use the storage space upstairs." / "Sure, mate." |
| Static King VO | `audio/voice_scripts/episode_01_static_king.md` — Grid intro + "Find the warm light." |
| Music + sound | Music direction table in the teaser script — sub-bass build → Hyperfocus theme hit at 0:32 |

---

## Tracker

- [x] ⭐ S6-05 generated · [x] animated
- [x] ⭐ S2-03 generated · [x] animated
- [x] ⭐ S12-03 generated · [x] animated
- [x] ⭐ S10-02 generated · [x] animated
- [x] ⭐ S4-04 generated · [x] animated
- [x] S1-01 generated · [x] animated
- [x] S2-02 generated · [x] animated
- [x] S2-04 generated · [x] animated
- [x] S4-01 generated · [x] animated
- [x] S4-02 generated · [x] animated
- [x] S5-01 generated · [x] animated
- [x] S5-02 generated · [x] animated
- [x] S6-01 generated · [x] animated
- [x] S6-04 generated · [x] animated
- [x] S6-07 generated · [x] animated
- [x] S10-01 generated · [x] animated
- [x] S12-02 generated · [x] animated

🎉 **17/17 teaser keyframes generated 2026-07-03** — next: animation pass (Veo), VO, music, cut.
- [ ] VO pulls recorded (Lydrix / Kat / Static King)
- [x] Music bed placed (MusicGen cues: audio/music/)
- [x] 60s cut assembled (production/cut_teaser.py — ffmpeg pipeline)
- [x] 30s cut derived
- [x] 15s hook derived
- [ ] Published 🚀

**Quick win rule:** one shot counts.

---

*WelshDog — Hyperfocus Mode Series*
