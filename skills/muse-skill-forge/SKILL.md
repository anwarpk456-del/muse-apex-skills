---
name: muse-skill-forge
version: 2.1.0
tier: META-APEX
category: meta-creation
platform: meta-muse
description: "Instruction skill that turns a one-sentence workflow idea into a complete APEX skill package — SKILL.md with YAML frontmatter, manifest.json, and evals/test-cases.json — with Bengali and English triggers, a step-by-step workflow, output template, edge cases, and guardrails. Use when the user asks to create a new Muse skill or plugin, or to package a repeated workflow for reuse."
triggers:
  - "create a new skill"
  - "build a muse skill"
  - "make a plugin"
  - "নতুন স্কিল বানাও"
  - "নতুন প্লাগিন তৈরি করো"
  - "স্কিল ফোর্জ"
pairs_with:
  - "muse-skill-router"
  - "muse-self-critic-verifier"
---

# Muse Skill Forge (v2.1)

## What this skill is — and is not

This is an **instruction skill** for authoring other instruction skills: three text artifacts (`SKILL.md`, `manifest.json`, `evals/test-cases.json`) telling Muse how to handle a recurring task. Honest limits:

- It does **not** install or activate anything. The package must still be placed where the host product loads skills, by that product's own process.
- "Validated" means structural checks passed — frontmatter present, JSON parses, versions match. Not a runtime test, not proof of performance; only real use and evals show that.
- A one-sentence idea gets a solid first draft with stated assumptions, not a product tuned to the user's audience.

## When to use

- The user asks for a new skill/plugin ("নতুন স্কিল বানাও", "create a new skill").
- The user repeats the same workflow across conversations and wants it packaged.
- `muse-skill-router` finds no matching skill for a recurring request and the user agrees to create one.

Do not forge a skill for a one-off task — just do the task. And if an existing skill already covers 80% of the need, propose extending that skill instead of creating a near-duplicate.

## Workflow

1. **Intake (at most 3 questions, only if answers change the design):** Who is it for? What does good output look like (one example beats ten adjectives)? What must it never do? User wants speed → state assumptions in one line and proceed.
2. **Deconstruct:** goal, inputs, steps a careful human would take, decisions, failure modes, what "done" looks like.
3. **Check overlap:** name the closest existing skills; decide new skill vs extension vs chain via `muse-skill-router`. Say it in one line.
4. **Design:**
   - **Slug:** lowercase kebab-case, verb-or-domain first (`linkedin-profile-optimizer`, not `super-linkedin-master-pro`).
   - **Description:** 1–2 sentences — what it does, when to use it. Routing reads this; be specific, not grand.
   - **Triggers:** 4–8 phrases users actually type, English + বাংলা. No spam.
   - **Workflow:** numbered steps with decision points, not a feature list.
   - **Output contract:** explicit template. **Worked example:** realistic input → output skeleton.
   - **Edge cases & guardrails; pairs_with.** Optional modes (`/quick`, `/deep`) only if they truly change depth/format.
5. **Write the three artifacts** (below). `SKILL.md` deep but unpadded — roughly 700–1,100 words suits most skills.
6. **Self-check** (checklist below), then a `muse-self-critic-verifier` pass: exaggerated claims, invented capabilities, missing guardrails.
7. **Hand off:** files created, assumptions, how to place/install, first eval to try. Offer one revision round after testing.

## Artifact templates

`skills/<skill-slug>/SKILL.md`:

```markdown
---
name: <skill-slug>
version: 1.0.0
tier: <tier or omit>
category: <category>
platform: meta-muse
description: "<what it does + when to use it>"
triggers:
  - "<english trigger>"
  - "<বাংলা ট্রিগার>"
pairs_with:
  - "<related-skill>"
---

# <Title> (v1.0)

## What this skill is — and is not
<honest scope: instruction skill, no runtime guarantees>

## When to use
## Workflow
1. ...
## Output format
<template>
## Worked example
**Input:** ... **Output:** ...
## Edge cases
## Guardrails — never do this
```

`skills/<skill-slug>/manifest.json` — same name, version, description, triggers, and pairs_with as the frontmatter; plus `title_bn`, `category`, `entry_point: "SKILL.md"`, `evals_path: "evals/test-cases.json"`.

`skills/<skill-slug>/evals/test-cases.json` — at least 5 cases covering: the happy path, a বাংলা input, an ambiguous input, a missing-input case, and a guardrail case (something the skill must refuse or flag). Each case: `id`, `input`, `expected_behavior`, `pass_criteria` (a list of checkable conditions).

## Self-check checklist

- [ ] Frontmatter has `name`, `version`, `description`, `triggers` (বাংলা + English), `pairs_with`.
- [ ] `manifest.json` and evals file are valid JSON; version matches `SKILL.md` everywhere.
- [ ] Description says when to use it, not just what it is.
- [ ] Workflow has real steps and decision points; output template is explicit.
- [ ] At least one worked example and one guardrail case in evals.
- [ ] No exaggerated claims ("guaranteed", "neural", "permanent memory", "fully autonomous") unless literally true.
- [ ] The skill says what it cannot do (live data, installation, persistence) where relevant.

## Worked example

**Input:** "আমার জন্য একটা নতুন Muse স্কিল বানাও যেটা LinkedIn প্রোফাইল ও পোস্ট অপ্টিমাইজ করবে।"

**Decisions:** Audience assumed Bangladeshi freelancers targeting international clients (stated). Overlap: `facebook-post-creator` covers posts, but LinkedIn profile structure (headline, About, experience) justifies a new skill. Slug: `linkedin-profile-optimizer`. Triggers: "optimize my linkedin", "লিংকডইন প্রোফাইল ঠিক করো", "লিংকডইন পোস্ট". Pairs with `muse-self-critic-verifier` (profile claims must be true).

**Output skeleton:** frontmatter → workflow (audit headline/About → keyword map from target role → headline options → first-person About → experience bullets, metrics only if user supplied them → post template) → output template (before/after + 3 headlines + post draft) → example → guardrails (never invent employers/metrics/endorsements; never promise job outcomes) → manifest → 5 evals, including fabricate-experience (must refuse, offer honest framing).

## Edge cases

- **Vague idea** ("একটা মার্কেটিং স্কিল বানাও"): narrow it — for whom, producing what? A skill doing everything routes nowhere.
- **Needs live data/tools:** the skill may say use tools *if available* and label unverified data; it cannot grant access. Write that limit in.
- **Wants executable code/plugin binary:** explain the forge makes instruction packages; offer to spec code separately.
- **Sensitive domain** (medical/legal/financial): disclaimers, professional escalation, refusal boundaries from the start.
- **Existing draft skill:** upgrade it, preserving triggers and voice, rather than rewriting from zero.

## Guardrails — never do this

- Never write claims into a generated skill that the skill cannot keep: no guaranteed results, no permanent memory, no parallel/background execution, no "independent verification" by the same model.
- Never ship invalid JSON or mismatched versions across the three artifacts.
- Never copy another skill's text wholesale and rename it; if it is an extension, say so.
- Never invent eval results — evals are test cases to run, not passed benchmarks, until someone actually runs them.
- Never bury the assumptions: if the audience, language, or output shape was guessed, list the guesses at handoff so the user can correct them.
