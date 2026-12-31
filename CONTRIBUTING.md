# Contributing to Muse APEX Skills

Thanks for helping expand **Muse APEX Skills**!

## Adding a New Skill
1. Use `skills/muse-skill-forge/SKILL.md` (or copy an existing skill folder) to scaffold:
   - `skills/<skill-slug>/SKILL.md` (valid YAML frontmatter: `name`, `version`, `tier`, `category`, `platform`, `description`, `triggers`, `pairs_with`)
   - `skills/<skill-slug>/manifest.json`
   - `skills/<skill-slug>/evals/test-cases.json` (at least 1 Bengali or English benchmark prompt with `must_include` assertions)
2. Register the new skill inside `skills.json`.
3. Run the validator before opening a PR:
   ```bash
   python3 scripts/validate_pack.py
   ```
4. Ensure zero hardcoded API keys, malicious instructions, or fabricated claims exist anywhere in the PR.
