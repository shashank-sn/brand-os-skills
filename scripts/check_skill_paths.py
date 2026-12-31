#!/usr/bin/env python3
"""Guard against repo-root skill paths that break when skills are installed individually.

When Brand OS skills are installed into `.claude/skills/<name>/`, `.agents/skills/<name>/`,
or another agent directory, sibling scripts live at `../brand-os/scripts/<script>.py`
(and `scripts/<script>.py` from inside `brand-os/`).

Fails (exit 1) if:
1. Any text file in the repo references a repo-root `skills/brand-os/` path.
2. Any file under `skills/` references a repo-root `skills/brand-<name>/` or `skills/<...>` path.
3. Any `../brand-os/scripts/<name>.py` or `scripts/<name>.py` reference under `skills/`
   points to a script that does not exist in `skills/brand-os/scripts/`.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT_BRAND_OS_RE = re.compile(r"(?<!\.\./)skills/brand-os/")
REPO_ROOT_SIBLING_RE = re.compile(r"(?<!\.\./)skills/(?:brand-[a-z0-9-]+|<[^>]+>)/")
SCRIPT_REF_RE = re.compile(r"(?:\.\./brand-os/)?scripts/([a-zA-Z0-9_-]+\.py)")

SKIP_DIRS = {".git", ".research", "dist", "__pycache__"}
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".json", ".csv", ".py", ".txt", ".html", ".css", ".svg", ""}


def check_paths(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    scripts_dir = root / "skills" / "brand-os" / "scripts"
    available_scripts = {p.name for p in scripts_dir.glob("*.py")} if scripts_dir.is_dir() else set()
    self_path = Path(__file__).resolve()

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.resolve() == self_path:
            continue
        if rel == Path("tests/test_scripts.py"):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        in_skills = rel.parts[0] == "skills"
        for ln, line in enumerate(text.splitlines(), start=1):
            if REPO_ROOT_BRAND_OS_RE.search(line):
                errors.append(f"{rel}:{ln}: repo-root 'skills/brand-os/' path found (use '../brand-os/scripts/...' or 'brand-os/scripts/...')")
            if in_skills and REPO_ROOT_SIBLING_RE.search(line):
                errors.append(f"{rel}:{ln}: repo-root 'skills/...' path found inside skills/ (use '../<skill>/...')")
            if in_skills:
                for m in SCRIPT_REF_RE.finditer(line):
                    script_name = m.group(1)
                    if available_scripts and script_name not in available_scripts:
                        errors.append(f"{rel}:{ln}: missing script reference '{m.group(0)}' (not in skills/brand-os/scripts/)")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify all skill/script references use skill-relative paths.")
    ap.add_argument("--root", help="Optional repository root to scan (defaults to this repo)")
    args = ap.parse_args()

    target = Path(args.root).resolve() if args.root else ROOT
    errors = check_paths(target)
    if errors:
        print(f"SKILL PATH CHECK FAILED ({len(errors)} issues):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("SKILL PATH CHECK PASSED: 0 repo-root skill paths, all script references resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
