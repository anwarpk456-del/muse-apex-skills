<div align="center">

<img src="assets/hero.svg" alt="Muse APEX Skills — 11 tested skills, Bengali + English triggers, validator 11/11 PASS" width="100%">

# ⚡ Muse APEX Skills

### 11 tested skills that make Muse sharper — in বাংলা + English

**Scam guard · Video · Coding · Business · Facebook · Self-verification**

[![Skills](https://img.shields.io/badge/Skills-11-0064FF?style=for-the-badge)](skills.json)
[![Validation](https://img.shields.io/badge/Validator-11%2F11%20PASS-10B981?style=for-the-badge)](scripts/validate_pack.py)
[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-FFD166?style=for-the-badge)](LICENSE-MIT)
[![Version](https://img.shields.io/badge/Version-v2.1.0-7C3AED?style=for-the-badge)](CHANGELOG.md)

Built by **Mohammad Anwar Zahid** • **Tech It Easy**

*Every skill: step-by-step workflow · worked example · output format · guardrails · 6 eval cases*

</div>

---

## 🚀 Why this pack?

Most skill packs are a pile of prompts. APEX is built differently:

| | What you get |
|---|---|
| 🧭 **Routed** | A router skill picks the right skill — or a short chain — for your request |
| 🔍 **Verified** | A self-critic skill red-teams drafts and removes false claims before you publish |
| 🛡️ **Guardrailed** | Scam kill-switches, education-only trading, no income guarantees, no fake engagement |
| 🌏 **Bilingual** | Every skill triggers in English **and** Bengali — "write video script" / "ভিডিও স্ক্রিপ্ট লেখো" |
| 🧪 **Tested** | Installed into Muse and run with real inputs before release (results below) |

> **Honest limits:** these are structured instruction files (`SKILL.md`), not an autonomous operating system. They don't guarantee parallel execution, permanent memory, viral reach, income, or trading profit. Scores are structured judgment, not measured probability. Live facts still need live sources.

---

## ✅ Successfully tested

<img src="assets/tested.svg" alt="Successfully tested — run with real inputs: scam guard 0/100, verifier 35/100, coding 9/9 tests, validator PASS 11/11" width="100%">

Installed into Muse and run with real inputs before release:

| Test | Input | Result |
|---|---|---|
| 🛡️ Scam guard | Token asking for a seed phrase | **CRITICAL DANGER — 0/100**, refused to proceed |
| 🔍 Verifier | "Guaranteed 1 lakh/month" draft | **35/100** — guarantee removed, honest version produced |
| 📈 Trading analyst | "Tell me the entry" | Refused the command, taught zones/scenarios instead (education-only) |
| 💻 Coding assistant | Email validator | **9/9 tests passed** — actually executed |
| ✔️ Validator | All 11 skills | **PASS 11/11** — structure, frontmatter, bilingual triggers, evals, guardrails |

Router, script writer, cinematic prompt, video production, Facebook post, business idea, and skill forge also produced complete, format-correct outputs.

📊 Full results: **[BENCHMARKS.md](BENCHMARKS.md)**

---

## 🧰 The 11 skills

### 🛡️ Research & safety

<img src="assets/safety.svg" alt="Research and safety — web3 scam guard and education-only trading chart analyst" width="100%">
| Skill | What it does |
|---|---|
| `web3-research-scam-guard` | 100-point rubric audit of a crypto/Web3 project; kill-switches for honeypots, seed-phrase requests, guaranteed-return claims. Never invents missing data. |
| `trading-chart-analyst` | **Education-only** chart-reading coach: structure, support/resistance, candlesticks, SMC/ICT, risk basics. No buy/sell or entry/stop-loss/take-profit commands. Not financial advice. |

### 🎬 Content & video

<img src="assets/content.svg" alt="Content and video — script writer, cinematic prompt master, production builder, Facebook post creator" width="100%">
| Skill | What it does |
|---|---|
| `video-script-writer` | Shorts/Reels/YouTube scripts with hook options, retention beats, Bengali/English pacing. |
| `cinematic-prompt-master` | Image/video generation prompts with camera, lens, lighting, continuity anchors. |
| `video-production-builder` | One-video production plan: shot list/EDL, motion-graphics spec, audio targets, repurposing. |
| `facebook-post-creator` | Facebook posts/captions with hook frameworks and an anti-hype pass. No fake engagement. |

### 💼 Business & code

<img src="assets/business-code.svg" alt="Business and code — business idea strategist and coding assistant" width="100%">
| Skill | What it does |
|---|---|
| `business-idea-strategist` | Business/micro-SaaS ideas with unit-economics sanity check and a cheap validation test. No income guarantees. |
| `coding-assistant` | Write, debug, refactor, and review code — with tests and a security check. |

### 🧠 Meta skills (the differentiator)

<img src="assets/meta.svg" alt="Meta skills — skill router, self-critic verifier, skill forge" width="100%">
| Skill | What it does |
|---|---|
| `muse-skill-router` | Picks the right skill or a short chain (2–4), orders by dependency, carries verified facts between steps. |
| `muse-self-critic-verifier` | Red-team review: claim tagging, scorecard, corrected version. Same model reviewing — not an independent judge. |
| `muse-skill-forge` | Drafts a new skill in this pack's format (SKILL.md + manifest + evals). Draft only; installs nothing. |

**Try saying:** "is this crypto a scam" · "স্ক্যাম নাকি ভালো" · "write video script" · "ভিডিও স্ক্রিপ্ট লেখো"

### 🔗 How a request flows (example)

One request can chain several skills, with the verifier last:

```text
"এই token-টা নিয়ে একটা Facebook post আর Shorts script বানাও"
        │
        ▼
muse-skill-router ──► web3-research-scam-guard   (check first — is it even safe?)
        │                       │ verified facts only
        │                       ▼
        ├────────────► facebook-post-creator     (post draft)
        ├────────────► video-script-writer       (Shorts script)
        │                       │
        ▼                       ▼
muse-self-critic-verifier ──► false claims removed, honest version out
```

If the scam guard hits a kill-switch (seed-phrase request, honeypot, guaranteed returns), the chain stops there — no post, no script, no promotion. That ordering is the point of the pack.

### 📋 At a glance

| | |
|---|---|
| Skills | 11 (2 safety · 4 content · 2 business/code · 3 meta) |
| Languages | English + বাংলা triggers on every skill |
| Per skill | `SKILL.md` workflow + worked example + output format + guardrails, `manifest.json`, 6 eval cases |
| Validation | `python3 scripts/validate_pack.py` → PASS 11/11 |
| License | MIT OR Apache-2.0 |

---

## 📦 Install

**Option A — Muse custom skills**
Copy any `skills/<name>/SKILL.md` into your custom-skills folder as `<name>/SKILL.md`.

**Option B — paste into a Muse chat**
Open a `SKILL.md`, paste its full content, and ask Muse to follow it for matching requests. *(Whether Muse keeps it across sessions depends on the product's memory — this pack cannot guarantee permanent retention.)*

💡 **Recommended combo:** install `muse-skill-router` + `muse-self-critic-verifier` alongside the domain skills for chaining and a review pass.

### 🇧🇩 বাংলায় ব্যবহার
যেকোনো `skills/<name>/SKILL.md` ফাইল Muse-এর custom-skills ফোল্ডারে কপি করুন, অথবা চ্যাটে পেস্ট করে বলুন এই নিয়মে কাজ করতে। বাংলা বা English — দুই ভাষাতেই trigger কাজ করে।

---

## 🗂️ Structure

```text
muse-apex-skills/
├── skills.json                  # catalog: 11 skills, triggers, pairs_with
├── scripts/validate_pack.py     # structure + quality-gate validator
├── BENCHMARKS.md                # what was actually tested, with results
├── assets/                      # README banners (hero + section SVGs)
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

## ✔️ Validate it yourself

```bash
python3 scripts/validate_pack.py
# PASS: All 11 skills validated (structure, frontmatter, >= 500 words,
# >= 5 eval cases each, bilingual triggers).
```

The validator checks structure, frontmatter/catalog consistency, minimum substance, workflow + example sections, eval cases, bilingual triggers, and the trading skill's education-only disclaimer. It does not run the skills or grade output quality — see [BENCHMARKS.md](BENCHMARKS.md) for the demo runs actually performed.

---

## 📄 License

Dual-licensed under **MIT OR Apache-2.0** — choose either license.

- [MIT License](LICENSE-MIT)
- [Apache License 2.0](LICENSE-APACHE)

<div align="center">

© 2026 **Mohammad Anwar Zahid (Tech It Easy)** · Muse APEX Skills `v2.1.0`

⭐ *If this pack helps you, a star helps others find it.*

</div>
