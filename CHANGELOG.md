# Changelog

## [2.0.0] - 2026-12-31 (APEX Edition)
### Added
- Upgraded all 9 core skills to 3-file pro architecture (`SKILL.md` + `manifest.json` + `evals/test-cases.json`).
- Added adaptive execution modes (`/quick`, `/deep`, `/redteam`, `/debug`, `/audit`).
- Added 2 new Meta-APEX skills: `muse-self-critic-verifier` and `muse-skill-forge`.
- Upgraded `muse-skill-router` to a Neural DAG parallel + sequential orchestrator.
- Added `scripts/validate_pack.py` and GitHub Actions CI workflow (`.github/workflows/validate.yml`).
- Added dual `LICENSE-MIT` + `LICENSE-APACHE` (MIT OR Apache-2.0), `CONTRIBUTING.md`, `SECURITY.md`, and bilingual benchmark `README.md`.

## [1.0.0] - 2026-12-31
- Initial release with 8 core Meta Muse skills and 1 basic skill router.

## [2.1.0] - 2026-12-31
### Changed
- All 11 SKILL.md deepened (201–492 → 1084–1205 words): real workflows, worked examples, output formats, edge cases, guardrails.
- Claims brought to honest size: removed "autonomous multi-skill OS", "Neural DAG parallel fan-out", "benchmark-verified", permanent-memory promises.
- trading-chart-analyst is now education-only: no entry/stop-loss/take-profit commands, disclaimer required.
- Eval cases raised to 6 per skill; validator now checks frontmatter, substance, workflow/example sections, eval fields, bilingual triggers, trading disclaimer.
- README rewritten with honest limits; BENCHMARKS.md records actual tests run.
