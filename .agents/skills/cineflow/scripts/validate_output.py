#!/usr/bin/env python3
"""Validate a CineFlow JSON production package."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

VERSION = re.compile(r"^v[1-9]\d*$")
REF = re.compile(r"^\{\{(?:Image|Mixed) [1-9]\d*\}\}$")
UNRESOLVED = re.compile(r"\{\{(?!Image [1-9]\d*\}\}|Mixed [1-9]\d*\}\})[^}]+\}\}")

def validate(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict): return ["root must be a JSON object"]
    required = {"version", "project", "references", "assets", "shots", "prompts", "continuity"}
    for key in sorted(required - data.keys()): errors.append(f"missing required field: {key}")
    if not VERSION.fullmatch(str(data.get("version", ""))): errors.append("version must match v1, v2, ...")
    shots = data.get("shots", [])
    ids = [s.get("id") for s in shots if isinstance(s, dict)] if isinstance(shots, list) else []
    if len(ids) != len(set(ids)): errors.append("shot IDs must be unique")
    shot_fields = {"id", "purpose", "duration_seconds", "framing", "camera", "action", "continuity"}
    for i, shot in enumerate(shots if isinstance(shots, list) else []):
        if not isinstance(shot, dict): errors.append(f"shots[{i}] must be an object"); continue
        for key in sorted(shot_fields - shot.keys()): errors.append(f"shots[{i}] missing field: {key}")
        if not isinstance(shot.get("duration_seconds"), (int, float)) or shot.get("duration_seconds", 0) <= 0: errors.append(f"shots[{i}].duration_seconds must be positive")
    prompts = data.get("prompts", {})
    for kind in ("image", "video"):
        value = prompts.get(kind, "") if isinstance(prompts, dict) else ""
        if not isinstance(value, str) or not value.strip(): errors.append(f"prompts.{kind} must not be empty")
    refs = data.get("references", [])
    for i, ref in enumerate(refs if isinstance(refs, list) else []):
        if not isinstance(ref, dict) or not REF.fullmatch(str(ref.get("id", ""))): errors.append(f"references[{i}].id has invalid placeholder format")
        if isinstance(ref, dict) and set(ref.get("controls", [])) & set(ref.get("must_not_control", [])): errors.append(f"references[{i}] has contradictory permissions")
    raw = json.dumps(data, ensure_ascii=False)
    if UNRESOLVED.search(raw): errors.append("unresolved placeholder found")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument("json_file", type=Path); args = parser.parse_args()
    try: data = json.loads(args.json_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc: print(f"ERROR: {exc}", file=sys.stderr); return 2
    errors = validate(data)
    if errors:
        for error in errors: print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: {args.json_file} is a valid CineFlow output")
    return 0
if __name__ == "__main__": raise SystemExit(main())
