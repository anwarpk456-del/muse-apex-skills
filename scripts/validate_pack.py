#!/usr/bin/env python3
"""Validate the Muse APEX Skills pack.

Checks structure AND content quality gates:
- skills.json catalog lists all 11 skills
- each SKILL.md has YAML frontmatter with name/description/version matching the catalog
- each SKILL.md is substantive (>= 500 words) with workflow + example sections
- manifest.json valid, version matches, triggers include Bengali and English
- evals/test-cases.json has >= 5 cases, each with input + expected + pass criteria
- trading skill carries the education-only guardrail
"""
import json
import os
import re
import sys

MIN_WORDS = 500
MIN_EVAL_CASES = 5
BENGALI = re.compile(r"[\u0980-\u09FF]")


def fail(errors):
    print("VALIDATION FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)


def parse_frontmatter(content):
    if not content.startswith("---"):
        return None
    end = content.find("\n---", 3)
    if end == -1:
        return None
    fm = {}
    for line in content[3:end].splitlines():
        if ":" in line and not line.startswith((" ", "\t", "-")):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def validate_pack(root_dir="."):
    errors = []
    index_path = os.path.join(root_dir, "skills.json")
    if not os.path.exists(index_path):
        fail(["skills.json missing"])
    with open(index_path, encoding="utf-8") as f:
        index = json.load(f)
    version = index.get("version", "")
    skills = index.get("skills", [])
    if len(skills) != 11:
        errors.append(f"catalog lists {len(skills)} skills, expected 11")

    for s in skills:
        name = s["name"]
        for key in ("path", "manifest", "evals"):
            if not os.path.exists(os.path.join(root_dir, s[key])):
                errors.append(f"{name}: missing {s[key]}")

        md_path = os.path.join(root_dir, s["path"])
        if os.path.exists(md_path):
            content = open(md_path, encoding="utf-8").read()
            fm = parse_frontmatter(content)
            if fm is None:
                errors.append(f"{name}: no YAML frontmatter")
            else:
                if fm.get("name") != name:
                    errors.append(f"{name}: frontmatter name is {fm.get('name')!r}")
                if not fm.get("description"):
                    errors.append(f"{name}: frontmatter description missing")
                if version and fm.get("version") not in (version, None):
                    errors.append(f"{name}: frontmatter version {fm.get('version')} != pack {version}")
            words = len(content.split())
            if words < MIN_WORDS:
                errors.append(f"{name}: SKILL.md only {words} words (< {MIN_WORDS})")
            low = content.lower()
            if "workflow" not in low and "ধাপ" not in content:
                errors.append(f"{name}: no workflow section")
            if "example" not in low and "উদাহরণ" not in content:
                errors.append(f"{name}: no example section")
            if name == "trading-chart-analyst":
                if "not financial advice" not in low and "আর্থিক পরামর্শ নয়" not in content:
                    errors.append("trading-chart-analyst: missing not-financial-advice disclaimer")
                if "education" not in low and "শিক্ষা" not in content:
                    errors.append("trading-chart-analyst: missing education-only framing")

        man_path = os.path.join(root_dir, s["manifest"])
        if os.path.exists(man_path):
            try:
                man = json.load(open(man_path, encoding="utf-8"))
            except json.JSONDecodeError as e:
                errors.append(f"{name}: manifest.json invalid JSON ({e})")
                man = {}
            if version and man.get("version") != version:
                errors.append(f"{name}: manifest version {man.get('version')} != pack {version}")
            triggers = man.get("triggers") or s.get("triggers") or []
            if not any(BENGALI.search(t) for t in triggers):
                errors.append(f"{name}: no Bengali trigger")
            if not any(re.search(r"[A-Za-z]", t) for t in triggers):
                errors.append(f"{name}: no English trigger")

        eval_path = os.path.join(root_dir, s["evals"])
        if os.path.exists(eval_path):
            try:
                data = json.load(open(eval_path, encoding="utf-8"))
            except json.JSONDecodeError as e:
                errors.append(f"{name}: evals invalid JSON ({e})")
                data = {}
            cases = data.get("cases", [])
            if len(cases) < MIN_EVAL_CASES:
                errors.append(f"{name}: only {len(cases)} eval cases (< {MIN_EVAL_CASES})")
            for i, c in enumerate(cases):
                for field in ("input", "expected"):
                    if not (c.get(field) or c.get(field+"_behavior")):
                        errors.append(f"{name}: eval case {i} missing '{field}'")
                if not (c.get("pass_criteria") or c.get("pass") or c.get("criteria")):
                    errors.append(f"{name}: eval case {i} missing pass criteria")

    if errors:
        fail(errors)
    print(f"PASS: All {len(skills)} skills validated (structure, frontmatter, "
          f">= {MIN_WORDS} words, >= {MIN_EVAL_CASES} eval cases each, bilingual triggers).")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    validate_pack(target)
