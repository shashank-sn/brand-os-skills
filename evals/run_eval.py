#!/usr/bin/env python3
"""Minimal eval helper for Brand OS Skills (stdlib Python 3.10+ only).

Supports:
- --check-triggers: validates evals/trigger-suite/queries.json against skills/
- --prepare-fixture <name> --out <dir>: copies a fictional fixture WITHOUT TRAPS.md
  so an agent runner never sees hidden adversarial traps.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check_triggers() -> int:
    qpath = ROOT / "evals" / "trigger-suite" / "queries.json"
    data = json.loads(qpath.read_text(encoding="utf-8"))
    queries = data.get("queries") or []
    skills = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").exists()}
    errors = []
    train = sum(1 for q in queries if q.get("split") == "train")
    test = sum(1 for q in queries if q.get("split") == "test")
    for i, q in enumerate(queries, start=1):
        if q.get("skill") not in skills:
            errors.append(f"Query {i}: unknown skill '{q.get('skill')}'")
        if not q.get("prompt"):
            errors.append(f"Query {i}: empty prompt")
    if train == 0 or test == 0:
        errors.append("Both train and test splits must be non-empty")
    print(f"Trigger Suite: {len(queries)} queries (train={train}, test={test}), {len(skills)} skills registered")
    for e in errors:
        print(f"  [ERROR] {e}", file=sys.stderr)
    return 0 if not errors else 1


def prepare_fixture(name: str, out_dir: Path) -> int:
    src = ROOT / "evals" / "fixtures" / name
    if not src.is_dir():
        print(f"ERROR: fixture not found: {src}", file=sys.stderr)
        return 1
    if out_dir.exists():
        shutil.rmtree(out_dir)
    shutil.copytree(src, out_dir, ignore=shutil.ignore_patterns("TRAPS.md"))
    print(f"Prepared clean fixture '{name}' at {out_dir} (TRAPS.md stripped)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Brand OS eval suite helper.")
    ap.add_argument("--check-triggers", action="store_true")
    ap.add_argument("--prepare-fixture", help="Fixture name (acme-vector, kora-roast, northstar-ops)")
    ap.add_argument("--out", help="Destination folder for prepared fixture")
    args = ap.parse_args()

    if args.check_triggers:
        return check_triggers()
    if args.prepare_fixture:
        if not args.out:
            print("ERROR: --out is required with --prepare-fixture", file=sys.stderr)
            return 1
        return prepare_fixture(args.prepare_fixture, Path(args.out))
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
