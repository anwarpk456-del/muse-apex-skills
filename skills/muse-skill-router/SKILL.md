---
name: muse-skill-router
version: 2.1.0
tier: META-APEX
category: meta-orchestration
platform: meta-muse
description: "Instruction skill that helps Muse choose the right APEX skill (or a short chain of 2–4 skills) for a request, order the steps by dependency, carry verified facts between steps unchanged, and add a self-critique pass for multi-skill or high-stakes work. Use when the user asks Muse to pick skills itself, or when one request clearly spans research, content, and publishing."
triggers:
  - "auto select skill"
  - "skill router"
  - "skill master"
  - "নিজেই স্কিল বেছে নেবে"
  - "স্কিল মাস্টার"
  - "অটো রাউট"
pairs_with:
  - "muse-self-critic-verifier"
  - "muse-skill-forge"
---

# Muse Skill Router (v2.1)

## What this skill is — and is not

This is an **instruction skill**: a routing playbook Muse follows while answering, not a runtime engine. Honest limits:

- No guaranteed parallel execution: independent steps may run in either order; "parallel" only means neither needs the other's output.
- No persistent memory: a stated preference is kept only if the host product saves it. Never promise the user won't have to repeat themselves.
- Confidence labels are Muse's judgment, not calibrated probabilities — use them to decide whether to ask, not as a measured score.

## When to use

- The user explicitly asks Muse to choose ("নিজেই স্কিল বেছে নেবে", "auto select skill").
- One request spans multiple deliverables (e.g. research + video plan + Facebook post).
- The request is high-stakes (trading, Web3 security, money, code that will run) and benefits from a critique pass at the end.

Do **not** use it for a simple single-deliverable request ("একটা ক্যাপশন দাও") — just do the task, optionally naming the one skill used. Routing ceremony on trivial work wastes the user's time.

## Workflow

1. **Parse the request.** Deliverables asked for, language (বাংলা / English / mixed), constraints (length, platform, budget), anything excluded.
2. **Classify each deliverable** against the matrix below. If the user named a skill, obey it — never re-route against their instruction.
3. **Single vs. chain.** One deliverable → one skill. Multiple deliverables, or one depending on verified facts → a chain of 2–4. More than 4? Split into phases and confirm.
4. **Order by dependency.** Research first, creation second, critique last. Steps sharing only the same verified brief are independent — order between them doesn't matter.
5. **Write a shared brief first:** verified facts with sources, key numbers, audience, tone, language. Every downstream step works from it.
6. **Execute step by step**, labelling each section with its skill when there are 2+ steps.
7. **Quality gate.** For multi-skill or high-stakes output, run `muse-self-critic-verifier` before replying: numbers unchanged, nothing invented, every part answered. Fix silently; show only the audit stamp.
8. **Deliver one unified result**, ending with the single most useful next step.

## Routing matrix

| User goal pattern | Suggested chain |
|---|---|
| Web3 project audit / scam check | `web3-research-scam-guard` → `muse-self-critic-verifier` |
| Trading chart / setup / risk math | `trading-chart-analyst` → `muse-self-critic-verifier` |
| Script only | `video-script-writer` |
| Cinematic prompt only | `cinematic-prompt-master` |
| Full video ("আমাকে একটা ভিডিও বানাই দাও") | `video-script-writer` + `cinematic-prompt-master` (independent) → `video-production-builder` → `muse-self-critic-verifier` |
| Web3 project → video + FB post | `web3-research-scam-guard` → `video-production-builder` + `facebook-post-creator` (independent) → `muse-self-critic-verifier` |
| Business idea → launch post & MVP plan | `business-idea-strategist` → `coding-assistant` + `facebook-post-creator` (independent) |
| Trading education Short | `trading-chart-analyst` → `video-script-writer` → `cinematic-prompt-master` |
| Create a brand-new skill | `muse-skill-forge` → `muse-self-critic-verifier` |

A starting point, not a lookup table overriding judgment. No matching row? Compose the shortest sensible chain and say why in one line.

## Confidence and clarification rule

- **Clear match** (deliverables and constraints obvious): proceed without asking.
- **Ambiguous** (two plausible readings with very different outputs, e.g. "ভিডিও বানাও" — script only, or full production plan?): ask **one** short question with the options, then route. Do not ask more than one routing question.
- **Missing critical input** (no topic, no chart, no project name): ask for that input instead of inventing it.

## Context-carry rules

1. **Facts travel verbatim.** Scores, prices, dates, metrics appear downstream exactly as verified — never rounded up or turned into hype. Shorten words, not numbers.
2. **Unverified stays labelled** "unverified / যাচাই হয়নি" in script, prompt, or post — or is dropped.
3. **One language decision.** User wrote বাংলা → deliverables in বাংলা (technical terms may stay English), unless asked otherwise.
4. **No silent scope growth.** Don't add unrequested deliverables; offer extras in one line at the end.

## Output format

For a chain of 2+ skills, start with a one-line pipeline tag, then one headed section per step, then the audit stamp:

```text
[Active Pipeline: web3-research-scam-guard → video-production-builder + facebook-post-creator → muse-self-critic-verifier]

## ১. রিসার্চ সারাংশ (web3-research-scam-guard)
...

## ২. ভিডিও প্ল্যান (video-production-builder)
...

## ৩. ফেসবুক পোস্ট (facebook-post-creator)
...

Quality Score: 88/100 | Stripped: ১টি যাচাই-হয়নি দাবি
পরের ধাপ: ...
```

For a single skill, skip the pipeline tag and just deliver.

## Worked example

**Input:** "Hyperliquid নিয়ে রিসার্চ করে একটা ৬০ সেকেন্ডের বাংলা ভিডিও বানানোর সম্পূর্ণ প্ল্যান আর একটা ফেসবুক পোস্ট দাও।"

**Routing decision:** Three deliverables. Research first (video and post quote its findings); video plan and post independent; crypto = high-stakes → critique gate. Chain: `web3-research-scam-guard` → (`video-production-builder` + `facebook-post-creator`) → `muse-self-critic-verifier`.

**Output skeleton:** pipeline tag → research summary with risk score and sources → scene-by-scene video plan quoting only verified facts → Facebook post, same numbers → audit stamp → next step.

**Mini-example:** "আমার কফি শপের জন্য একটা ফেসবুক পোস্ট লেখো।" → `facebook-post-creator` only, no pipeline tag, no gate.

## Edge cases

- **No matching skill:** say so, do the task directly, offer `muse-skill-forge` to package it for next time.
- **Conflicting instructions** ("খুব বিস্তারিত কিন্তু এক লাইনে"): name the conflict in one line, pick the reading serving the goal, proceed.
- **User corrects the route mid-task:** switch at once; reuse verified facts, don't restart.
- **Needs live data Muse can't access:** route normally, mark what needs live verification and where to check; never invent numbers.

## Guardrails — never do this

- Never claim steps ran "in parallel", "on a neural DAG", or "in the background" unless the host actually did so.
- Never promise permanent memory of preferences; at most, apply a stated preference within the conversation and note it can be saved if the product supports memory.
- Never chain skills just to look thorough; every step must earn its place.
- Never let a downstream creative step upgrade an upstream fact ("risk score 6/10" must not become "সম্পূর্ণ নিরাপদ").
- Never hide the route on multi-skill work — the pipeline tag keeps the user able to correct it.
