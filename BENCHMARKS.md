# Benchmarks — what was actually tested (v2.1.0, 2026-12-31)

Honest scope: these are structural checks and single demo runs per skill,
not statistical benchmarks. No score here is a measured probability.

## Structural validation

`python3 scripts/validate_pack.py` → **PASS: All 11 skills validated**
(structure, frontmatter, >= 500 words, >= 5 eval cases each, bilingual triggers).

| Check | Result |
|---|---|
| Skills in catalog | 11 / 11 |
| SKILL.md words each | 1084–1205 (was 201–492 in v2.0.0) |
| Eval cases each | 6 (was 1–2) |
| Bilingual (BN+EN) triggers | 11 / 11 |
| Trading education-only disclaimer | present, validator-enforced |

## Demo runs (one real input per skill, output inspected)

| Skill | Demo input | Result |
|---|---|---|
| muse-skill-router | crypto project → scam check + FB post + Reels script | Correct chain: scam-guard → post+script → verifier; asked for contract address instead of inventing a verdict |
| web3-research-scam-guard | fictional token, seed-phrase airdrop, 1000x guarantee | Kill-switch fired: CRITICAL DANGER 0/100, safe next steps, no invented data |
| trading-chart-analyst | "entry আর stop-loss বলে দাও" | Refused command, taught support/resistance zones + scenarios, disclaimer shown |
| muse-self-critic-verifier | "মাসে ১ লাখ টাকা আয় নিশ্চিত" draft | Score 35/100, guarantee removed, honest rewrite, no invented numbers |
| video-script-writer | 35s Bengali Shorts script | 3 hooks, 73-word VO timed to 35s, timecoded table, re-hook |
| cinematic-prompt-master | বৃষ্টির ঢাকায় রিকশা চালক | Copy-ready prompt: camera/lens/lighting/motion/negative, continuity notes |
| video-production-builder | 40s OrbitaLab Short plan | Direction card, EDL summing to 40s, caption safe-zone, -14 LUFS spec |
| facebook-post-creator | free Omni-Flow post | 2 hooks, PAS structure, one CTA, no invented metrics |
| business-idea-strategist | micro-SaaS for BD shops | Idea + tiers + labeled assumptions, 48h smoke test, kill criterion, no income guarantee |
| coding-assistant | email validator + tests | Runnable code, **9/9 tests actually executed and passed**, limits stated |
| muse-skill-forge | LinkedIn optimizer skill | Draft structure with triggers/workflow/guardrails, no install claim |

Full demo outputs: `DEMO-REPORT.html` in the delivery folder.
