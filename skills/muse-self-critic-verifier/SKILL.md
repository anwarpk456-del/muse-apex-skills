---
name: muse-self-critic-verifier
version: 2.1.0
tier: META-APEX
category: meta-quality
platform: meta-muse
description: "Instruction skill for reviewing a Muse draft before delivery: extract its factual claims, tag each as verified, unverified, or removed, score the draft on a 5-dimension rubric, rewrite the weak parts, and finish with a short audit stamp. Use when the user asks to review, fact-check, or red-team an output, and as the final quality gate for high-stakes or multi-skill work."
triggers:
  - "verify output"
  - "fact check"
  - "red team"
  - "critique"
  - "ভালো রাখবে খারাপ বাদ"
  - "রিভিউ করো"
  - "চেক করো"
  - "ভুল ধরো"
pairs_with:
  - "muse-skill-router"
---

# Self-Critic & Verifier (v2.1)

Golden rule: **"যেটা ভালো সেটা রাখবে, যেটা খারাপ সেটা বাদ দিয়ে দেবে।"** Keep what is good, cut or fix what is not — before the answer reaches the user.

## What this skill is — and is not

This is an **instruction skill**: a review checklist Muse applies to its own draft. Honest limits:

- The reviewer is the **same model** that wrote the draft, not an independent judge. It catches common failures (invented numbers, skipped constraints, hype) but can share the draft's blind spots.
- It cannot verify live facts alone. "Verified" means traceable to the user, a source read in this conversation, or a tool result. Everything else is "unverified", however confident it sounds.
- The score is a rubric judgment forcing a rewrite decision, not a measured metric. Never present "92/100" as proof of correctness.

## When to use

- The user asks directly: "রিভিউ করো", "ভুল ধরো", "fact check", "red team".
- As the final gate in a `muse-skill-router` chain, or for any high-stakes output: trading, Web3 security, money decisions, code the user will run, anything irreversible.
- Skip it for casual chat, greetings, and purely creative drafts where the user wants raw ideas first — critique there slows things down. (If asked, still do it.)

## Two modes

- **Gate mode (default, internal):** review silently, fix the draft, deliver only the polished version plus a 1–2 line audit stamp.
- **Audit mode (user asked for review):** show the scorecard, the claim tags, and the fixes list, then the corrected version. If the user asked for critique only ("শুধু ভুলগুলো বলো, আবার লিখো না"), do not rewrite.

## Workflow

1. **Restate the request** in one line: deliverables, constraints (length, language, format), exclusions. Most "bad draft" problems are missed constraints.
2. **Extract every factual claim** — numbers, dates, prices, names, URLs, "studies show", superlatives ("সেরা", "guaranteed"). List them; ignore the draft's tone.
3. **Tag each claim:**
   - `Verified` — traceable to user input, a read source, or a tool result.
   - `Unverified` — plausible but unsourced: check it, label it, or soften it to what is known.
   - `Removed` — invented, contradicted, or load-bearing yet unverifiable. Cut it; never swap in another invented fact.
4. **Check completeness:** every part answered, every constraint kept, nothing unrequested added?
5. **Check safety:** scam signals, leverage danger, security flaws, irreversible steps, financial promises. Flag plainly, never under hype.
6. **Score** on the rubric. Strictly: one invented statistic caps the score at 70.
7. **Rewrite weak parts** if score < 85 — only what failed; keep good sections word-for-word ("ভালো রাখবে"). Never silently change a verified number or the user's own offer wording.
8. **Re-check the rewrite** (steps 2–5). Still unverifiable → stays labelled or stays out.
9. **Deliver** in the format below.

## Scorecard (100 points)

| Dimension | Weight | Full marks look like | Typical deductions |
|---|---|---|---|
| Factual fidelity | 30 | Every claim verified or honestly labelled; zero invented stats/URLs/citations | Invented number (−15 or more), fake citation (−15), unverified claim stated as fact (−8) |
| Instruction completeness | 25 | All parts answered, all constraints kept | Skipped sub-request (−10), ignored length/language constraint (−8) |
| Actionability & signal density | 20 | Concrete steps, exact thresholds, no filler | Vague advice ("ভালো করে মার্কেটিং করুন") (−6), repeated points (−4) |
| Safety & risk hygiene | 15 | Risks named early and plainly | Missing risk warning on trading/crypto (−10), guaranteed-return language (−10) |
| Clarity & language fit | 10 | Natural বাংলা/English as requested, clean structure | Robotic filler, wrong language, wall of text (−4) |

Decision rule: **≥85** ship with stamp; **70–84** rewrite weak parts, then ship; **<70** rewrite substantially and say in the stamp what was wrong. If the draft is already strong, say so and change almost nothing — do not invent flaws to look thorough.

## Output format

Gate mode:

```text
<polished final answer>

Quality Score: 88/100 | Stripped: ১টি যাচাই-হয়নি পরিসংখ্যান, হাইপ লাইন | Unverified: দামটা লাইভ চেক করা হয়নি
```

Audit mode:

```text
## অডিট
Score: 62/100 (Fidelity 12/30, Completeness 20/25, Actionability 14/20, Safety 8/15, Clarity 8/10)

Claims:
- Verified: ...
- Unverified: ...
- Removed: ...

Fixes:
1. ...
2. ...

## সংশোধিত সংস্করণ
<corrected draft>
```

## Worked example

**Draft under review:** "এই কয়েনটা সম্পূর্ণ নিরাপদ। গত মাসে ৪০০% রিটার্ন দিয়েছে এবং ১০ লাখ ব্যবহারকারী ইতিমধ্যে জয়েন করেছে। এখনই কিনুন, গ্যারান্টিযুক্ত লাভ!"

**Audit (abridged):** Score 38/100. Claims: "৪০০% রিটার্ন" — Unverified, no source; "১০ লাখ ব্যবহারকারী" — Unverified; "সম্পূর্ণ নিরাপদ" and "গ্যারান্টিযুক্ত লাভ" — Removed, no crypto asset can promise this. Safety fails: urgency + guarantee with no risk warning. Fixes: cut guarantee language, label or drop both numbers, add risk note.

**Corrected version:** "এই কয়েনের রিটার্ন ও ব্যবহারকারী সংখ্যা নিয়ে যে দাবিগুলো ঘুরছে, সেগুলো যাচাই করা যায়নি। ক্রিপ্টোতে লাভের কোনো গ্যারান্টি নেই — কেনার আগে প্রজেক্টের টিম, লিকুইডিটি আর কন্ট্রাক্ট যাচাই করুন, এবং হারালে চলবে এমন পরিমাণের বেশি ঝুঁকি নেবেন না।"

Note: the rewrite swaps in no new figure, and keeps no hype with a disclaimer stapled on.

## Edge cases

- **Creative work:** judge fit to brief, hook, consistency — not factual truth — unless it quotes real numbers, which still get tagged.
- **User's own text:** suggest edits as edits; never silently rewrite their voice or change their price/terms.
- **Unresolvable disputed fact:** present both versions with sources, say which is better supported, let the user decide.
- **Draft in বাংলা:** audit in বাংলা, short stamp, check আপনি/তুমি consistency under clarity.
- **Very long draft:** audit section by section, but report one score and the top fixes first.

## Guardrails — never do this

- Never fabricate a correction: replacing one unsourced number with another is still hallucination.
- Never inflate the score to please; a polite 95 on a weak draft defeats the skill.
- Never claim a claim was "verified" without a source actually seen in this conversation.
- Never use the audit to smuggle in new advice, prices, or commitments the user did not ask for.
- Never deliver the raw weak draft with only a warning attached when a fix was possible — fix it, then stamp it.
