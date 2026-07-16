#!/usr/bin/env python3
"""Print or copy the bundled desert-caravan demo JSON."""
import argparse, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / "examples/output/production-output.json"
parser = argparse.ArgumentParser(description=__doc__); parser.add_argument("output", nargs="?", type=Path); args = parser.parse_args()
if args.output: shutil.copyfile(SOURCE, args.output); print(f"Wrote {args.output}")
else: print(SOURCE.read_text(encoding="utf-8"))
