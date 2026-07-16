#!/usr/bin/env python3
"""Validate the CineFlow repository and Skill structure."""
from __future__ import annotations
import re, sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = SKILL_ROOT.parents[2]
REQUIRED_DIRS = ["references", "scripts", "assets"]
REQUIRED_REFS = ["workflow-stages.md", "reference-image-policy.md", "cinematography-language.md", "continuity-checklist.md", "prompt-compiler-rules.md", "output-schemas.md"]

def validate() -> list[str]:
    errors: list[str] = []; skill = SKILL_ROOT / "SKILL.md"
    if not skill.is_file(): return [f"missing {skill}"]
    text = skill.read_text(encoding="utf-8"); match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match: errors.append("SKILL.md must start with valid YAML front matter")
    else:
        front = match.group(1)
        if not re.search(r"^name:\s*\S+", front, re.M): errors.append("front matter missing name")
        if not re.search(r"^description:\s*\S+", front, re.M): errors.append("front matter missing description")
    for name in REQUIRED_DIRS:
        if not (SKILL_ROOT / name).is_dir(): errors.append(f"missing directory: {name}")
    for name in REQUIRED_REFS:
        if not (SKILL_ROOT / "references" / name).is_file(): errors.append(f"missing reference: {name}")
    for path in [REPO_ROOT / "README.md", REPO_ROOT / "examples/input/desert-caravan-brief.md", REPO_ROOT / "examples/output/production-output.json"]:
        if not path.is_file(): errors.append(f"missing repository file: {path.relative_to(REPO_ROOT)}")
    return errors

if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems: print(f"ERROR: {problem}", file=sys.stderr)
        raise SystemExit(1)
    print("OK: CineFlow Skill structure is valid")
