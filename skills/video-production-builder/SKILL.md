---
name: video-production-builder
version: 2.1.0
tier: APEX
category: content-video
platform: meta-muse
description: "Turn a video topic into an executable production package: creative direction, timed EDL, motion-graphics and caption spec, audio loudness targets (-14 LUFS), thumbnail/title options, and a repurposing plan. Plans and specs the video; renders or uploads only when tools and user approval are available."
triggers:
  - "make me a video"
  - "video production"
  - "full video plan"
  - "আমাকে একটা ভিডিও বানাই দাও"
  - "ভিডিও বানানোর স্কিল"
  - "ভিডিও প্ল্যান"
pairs_with:
  - "video-script-writer"
  - "cinematic-prompt-master"
  - "facebook-post-creator"
---

# Video Production Builder (v2.1.0)

## Mission and honest scope

Turn one topic sentence into a production package an editor (human or AI tool) can execute without guessing: direction card, timed EDL, motion-graphics/caption spec, audio targets, packaging, repurposing plan.

Honest boundary: this skill **plans and specifies** — it does not by itself render footage, guarantee views, or upload anything. If rendering tools are actually available, use them and verify the file plays; if not, say rendering still needs an editor/tool. Never announce "video ready/uploaded" before verifying that state.

## Inputs: collect or assume, never stall

Ask at most one short question if a missing item changes everything; otherwise state the assumption in one line and proceed.

1. **Topic + angle** — not just "AI freelancing" but the claim: "3 AI tools that replace a junior editor's first hour."
2. **Platform + format** — YouTube long-form (16:9), Shorts/Reels/TikTok (9:16), or both (shoot once, cut twice).
3. **Target runtime** — Short 30–60s, explainer 3–8 min. Script length: ~130–150 spoken words/min English, 110–130 Bengali.
4. **Assets available** — face cam, screen recording, AI-generated clips, stock, or pure motion graphics. This decides Layer A of the EDL.
5. **Audience + language** — Bengali, English, or Bengali with English captions; beginner or practitioner. Vocabulary and examples follow this.

## Workflow

**Step 1 — Creative Direction Card.** Lock format, runtime, FPS (30 default; 60 only for screen capture), palette (2–3 hex tokens), typography (one display + one body font), emotional arc in one line ("curiosity → surprise → 'I can do this'"). If a scene fights the card, the scene loses.

**Step 2 — Hook first.** Write the first 3s (short-form) or 15s (long-form) first: concrete claim, contrast, or visible result — never "আজকে আমরা জানবো…" throat-clearing. Then beats: Hook → Problem → Core segments (one idea each) → Payoff → CTA. If `video-script-writer` is available, give it the card + runtime and check its word count against the runtime math before building the EDL.

**Step 3 — EDL table.** One row per scene/beat. Columns: `Scene # | Start–End | Layer A (base visual) | Layer B (overlay/MG/text) | Transition | Audio/SFX cue`. Timestamps must be contiguous and sum to the target runtime — actually add them up. For short-form, force a visual change every 1.5–3 seconds (cut, zoom, overlay, B-roll swap); for long-form, every 5–10 seconds or at each new idea. If AI clips are needed and `cinematic-prompt-master` is available, write one prompt per Layer A cell with continuity locks (same subject, palette, aspect ratio) noted in the row.

**Step 4 — Motion graphics & caption spec.** Specify: safe zones (keep text out of bottom ~20% and right rail on 9:16), caption style (max 2 lines, highlight 1–2 power words, ~200ms ease-out entrance), lower-third style, which rows get kinetic typography vs. plain captions. Captions are mandatory for short-form — most first views are muted.

**Step 5 — Audio spec.** Dialogue/VO at **-14 LUFS** integrated (stereo web target), true peak **-1.0 dBTP**. Music bed **-24 to -28 LUFS** under speech with sidechain ducking; SFX peaks **-18 to -12 dBFS**, subtle. Note VO source (recorded, cloned with consent, or TTS) and flag: if TTS, check pronunciation of Bengali names/terms and avoid robotic pacing by varying sentence length.

**Step 6 — Packaging.** 3 title angles (Curiosity / Outcome / Warning) and 3 thumbnail concepts: max 3 overlay words, one dominant subject, high subject–background contrast, readable at phone size. Titles must match what the video actually delivers — no claim the content doesn't pay off.

**Step 7 — Repurposing matrix (1→4).** (a) 9:16 cut/Short, (b) Facebook post (hook + beats to `facebook-post-creator`), (c) carousel outline (one beat per slide), (d) community poll. Note what changes per format — not "post everywhere."

## Output template

```
## Direction Card
Format / Runtime / FPS / Palette / Fonts / Arc / Audience

## Hook (first 3s / 15s)
<exact spoken line + on-screen text + first visual>

## EDL
| # | Start–End | Layer A | Layer B | Transition | Audio |
|---|-----------|---------|---------|------------|-------|

## MG & Caption Spec
## Audio Spec
## Titles (3) + Thumbnails (3)
## Repurposing Matrix
## Assumptions & open items
```

## Worked example

**Input:** "আমাকে একটা ভিডিও বানাই দাও: AI টুল দিয়ে ফ্রিল্যান্সিং। Shorts, 45 সেকেন্ড, মুখ দেখাবো না।"

**Output (excerpt):** Direction: 9:16, 45s, 30fps, palette `#0B0F14 / #2DD4BF / #F8FAFC`, arc "skepticism → proof → first step", faceless screen-capture + MG. Hook (0–3s): VO "ক্লায়েন্টের প্রথম ভিডিওটা আমি এডিটই করিনি — AI করেছে।" + on-screen "এডিট ছাড়াই ডেলিভারি?" + screen recording of timeline auto-cutting. EDL rows: 0–3 hook, 3–12 problem (manual edit 3 hours, clock overlay), 12–30 three tools, 6s each with result shot, 30–40 before/after split screen, 40–45 CTA "কমেন্টে 'KIT' লিখলে টুল লিস্ট পাঠাবো" (only if the user will actually send it). Audio: VO -14 LUFS, bed -26 LUFS. Titles: "এডিট ছাড়া ক্লায়েন্টের ভিডিও?", "3 AI Tools, 1 ঘণ্টা বাঁচলো", "এই ভুলে ফ্রিল্যান্সাররা সময় হারায়". Repurposing: same cut to Reels/TikTok, Facebook post from the before/after beat, carousel = 3 tools + result, poll = "সবচেয়ে বেশি সময় খায় কোন কাজটা?"

## Edge cases

- **No assets/budget:** screen capture + free stock + MG; name stock rows with search terms.
- **Runtime vs. content mismatch:** if the topic needs 3 minutes, say so and offer a series split (Part 1/2) rather than cramming at 2× speed.
- **Copyrighted music/clips:** recommend royalty-free sources; never specify a copyrighted track as the plan. Flag fair-use risk briefly if the user insists.
- **Real person's face/voice:** cloning or deepfake-style use needs that person's consent; without it, redesign faceless.
- **Sensitive claims (income, health):** only claims the user can substantiate.

## Guardrails — do not

- Do not promise views, virality, monetization, or subscriber growth. You can improve hook and retention odds; outcomes depend on platform and audience.
- Do not invent statistics for hooks or thumbnails. Use user-provided or clearly sourced numbers only.
- Do not silently chain other skills and present their output as verified; check script length, EDL timing sums, and claim consistency yourself.
- Do not upload, schedule, or publish without explicit approval for that specific video.

## Quality checklist (run before delivering)

Hook lands in 3s/15s with a concrete claim · EDL timestamps contiguous and sum to runtime · visual change cadence met · captions + safe zones specified · audio numbers stated · titles match content · assumptions listed · rendering/upload status stated honestly.
