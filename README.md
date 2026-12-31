<div align="center">

# ⚡ Muse APEX Skills (`v2.1.0`)

**11 bilingual (বাংলা + English) instruction skills for Meta Muse — research, content, video, business, coding, and meta skills that route, verify, and create new skills.**

[![Skills](https://img.shields.io/badge/Skills-11-0064FF?style=for-the-badge)](skills.json)
[![Validation](https://img.shields.io/badge/Validator-11%2F11%20PASS-10B981?style=for-the-badge)](scripts/validate_pack.py)
[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-FFD166?style=for-the-badge)](LICENSE-MIT)

Built by **Mohammad Anwar Zahid** • **Tech It Easy**

</div>

---

## What this pack is — honestly

Each skill is a structured instruction file (`SKILL.md`) with a step-by-step workflow, worked examples, an output format, guardrails, and eval cases. Installed into Muse, they make answers more consistent and checkable in their domain.

What they are **not**: they do not turn Muse into an autonomous operating system, they do not guarantee parallel execution, permanent memory, viral reach, income, or trading profit. Where a skill scores or grades, that is structured judgment, not a measured probability. Live facts still need live sources.

## ✅ Successfully tested

This pack was installed into Muse and every skill was run with real inputs before release:

- **Validator: PASS 11/11** — structure, frontmatter, bilingual triggers, eval cases, and guardrails checked for all 11 skills.
- **Scam guard** flagged a seed-phrase-requesting token as **CRITICAL DANGER, 0/100** and refused to proceed.
- **Verifier** scored a "guaranteed 1 lakh/month" draft **35/100**, removed the guarantee, and produced an honest version.
- **Trading analyst** refused a direct entry command and taught zones/scenarios instead (education-only).
- **Coding assistant** email validator passed **9/9 tests** actually executed.
- Router, script writer, cinematic prompt, video production, Facebook post, business idea, and skill forge all produced complete, format-correct outputs.

Full results: [BENCHMARKS.md](BENCHMARKS.md).

## The 11 skills

| # | Skill | What it does |
|---|---|---|
| 01 | `web3-research-scam-guard` | 100-point rubric audit of a crypto/Web3 project; kill-switches for honeypots, seed-phrase requests, guaranteed-return claims. Never invents missing data. |
| 02 | `trading-chart-analyst` | **Education-only** chart-reading coach: structure, support/resistance, candlesticks, SMC/ICT concepts, risk basics. No buy/sell or entry/stop-loss/take-profit commands. Not financial advice. |
| 03 | `video-script-writer` | Shorts/Reels/YouTube scripts with hook options, retention beats, and Bengali/English pacing. |
| 04 | `cinematic-prompt-master` | Image/video generation prompts with camera, lens, lighting, and continuity anchors. |
| 05 | `video-production-builder` | Production plan for one video: shot list/EDL, motion-graphics spec, audio targets, repurposing. |
| 06 | `business-idea-strategist` | Business/micro-SaaS ideas with unit-economics sanity check and a cheap validation test. No income guarantees. |
| 07 | `facebook-post-creator` | Facebook posts/captions with hook frameworks and an anti-hype pass. No fake engagement. |
| 08 | `coding-assistant` | Write, debug, refactor, and review code with tests and a security check. |
| 09 | `muse-self-critic-verifier` | Red-team review of a draft/output: claim tagging, scorecard, corrected version. Same model reviewing — not an independent judge. |
| 10 | `muse-skill-forge` | Draft a new skill in this pack's format (SKILL.md + manifest + evals). Draft only; does not install anything. |
| 11 | `muse-skill-router` | Pick the right skill or a short chain (2–4) for a request, order by dependency, carry verified facts between steps. |

Every skill triggers in both English and Bengali (e.g. "write video script" / "ভিডিও স্ক্রিপ্ট লেখো", "is this crypto a scam" / "স্ক্যাম নাকি ভালো").

## Install

**Option A — Muse custom skills:** copy any `skills/<name>/SKILL.md` into your custom-skills folder as `<name>/SKILL.md`.

**Option B — paste into a Muse chat:** open a `SKILL.md`, paste its full content, and ask Muse to follow it for matching requests. Note: whether Muse keeps it across sessions depends on the product's memory — this pack cannot guarantee permanent retention. Install `muse-skill-router` and `muse-self-critic-verifier` alongside the domain skills for chaining and a review pass.

### বাংলায় ব্যবহার

যেকোনো `skills/<name>/SKILL.md` ফাইল Muse-এর custom-skills ফোল্ডারে কপি করুন, অথবা চ্যাটে পেস্ট করে বলুন এই নিয়মে কাজ করতে। বাংলা বা English — দুই ভাষাতেই trigger কাজ করে।

## Structure

```text
muse-apex-skills/
├── skills.json                  # catalog: 11 skills, triggers, pairs_with
├── scripts/validate_pack.py     # structure + quality-gate validator
├── BENCHMARKS.md                # what was actually tested, with results
├── skills/<name>/
│   ├── SKILL.md                 # workflow, examples, output format, guardrails
│   ├── manifest.json            # metadata, triggers, version
│   └── evals/test-cases.json    # 6 eval cases per skill
├── LICENSE-MIT
├── LICENSE-APACHE
├── CONTRIBUTING.md
├── SECURITY.md
└── CHANGELOG.md
```

## Validate

```bash
python3 scripts/validate_pack.py
# PASS: All 11 skills validated (structure, frontmatter, >= 500 words,
# >= 5 eval cases each, bilingual triggers).
```

The validator checks file structure, frontmatter/catalog consistency, minimum substance, workflow + example sections, eval-case count and fields, bilingual triggers, and the trading skill's education-only disclaimer. It does not run the skills or grade output quality — see [BENCHMARKS.md](BENCHMARKS.md) for the demo runs that were actually performed.

## License

Dual-licensed under **MIT OR Apache-2.0** — choose either license.

- [MIT License](LICENSE-MIT)
- [Apache License 2.0](LICENSE-APACHE)

© 2026 **Mohammad Anwar Zahid (Tech It Easy)**.
