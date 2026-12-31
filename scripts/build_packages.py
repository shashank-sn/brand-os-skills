#!/usr/bin/env python3
"""Verify and package Brand OS Skills into .plugin and per-skill .skill ZIP archives.

Checks:
1. All 14 skills exist with valid YAML frontmatter (name matches dir, description <= 1024 chars)
2. Two-tier enforcement: Tier A has NO disable-model-invocation; Tier B MUST set disable-model-invocation: true
3. Line budget: every SKILL.md <= 350 lines
4. agents/openai.yaml exists for every skill
5. PUBLIC_DENYLIST scan across the whole repo confirming zero private repo names,
   internal agency/client names, proprietary Ellora metrics/internals, or local paths.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
DIST_DIR = ROOT / "dist"

TIER_A = {"brand-os", "brand-grill", "brand-unslop", "brand-glossary"}
TIER_B = {
    "brand-wayfinder",
    "brand-discover-audit",
    "brand-foundation",
    "brand-research",
    "brand-positioning",
    "brand-messaging",
    "brand-voice",
    "brand-visual-identity",
    "brand-dogfood-review",
    "brand-gtm-governance",
}

# Strictly forbidden in this public OSS repository (case-insensitive regexes)
PUBLIC_DENYLIST: list[tuple[str, str]] = [
    ("private_repo", r"\bpositioning-bridge\b"),
    ("private_repo", r"\bholdyourvoice\b"),
    ("private_repo", r"\bstand-the-fuck-out\b"),
    ("private_repo", r"\bposition-cli\b"),
    ("private_repo", r"shashank-sn/vault"),
    ("private_repo", r"\bbrand-roi\b"),
    ("private_repo", r"\bplatform-skills-run\b"),
    ("private_repo", r"\bskills-taste\b"),
    ("private_repo", r"\bstupidpreneur-newsletter\b"),
    ("private_repo", r"\btwo-paise-club\b"),
    ("internal_name", r"\bmokita-skills\b|\bmokita\b"),
    ("internal_name", r"\bkeel\b"),
    ("internal_name", r"\barrian\b"),
    ("internal_name", r"jay'?s standard"),
    ("internal_name", r"\bsign[uü]ll\b"),
    ("internal_client", r"\bstitchflow\b|\bcedana\b|\bqapita\b|\boodle\b|\bshuttlebase\b|\bverr\b"),
    ("internal_client", r"\bsayaboutus\b|\bel mejor\b|\bhappy beginnings\b|\bguvi\b|\binfinite engineers\b"),
    ("hyv_acronym", r"\bhyv\b"),
    ("ellora_proprietary", r"ellora_(?:session|review|profile|brief|context|positioning)"),
    ("ellora_proprietary", r"api\.getellora\.com"),
    ("ellora_proprietary", r"220-pattern|391 pattern|432 checks|183 rules|864-trial|62[–-]72%|PPP\s*=\s*81"),
    ("ellora_proprietary", r"13[- ]element\s+voicedna|13\s+voicedna"),
    ("local_path", r"/Users/shasha"),
]


def _parse_frontmatter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if line.startswith((" ", "\t")) or ":" not in line:
            continue
        k, v = line.split(":", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def verify_repo() -> list[str]:
    errors: list[str] = []
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    found = {p.name for p in skill_dirs}
    expected = TIER_A | TIER_B
    if found != expected:
        errors.append(f"Skill set mismatch: missing={sorted(expected - found)}, extra={sorted(found - expected)}")

    for sd in skill_dirs:
        sm = sd / "SKILL.md"
        if not sm.exists():
            errors.append(f"{sd.name}: missing SKILL.md")
            continue
        text = sm.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > 350:
            errors.append(f"{sd.name}: SKILL.md has {len(lines)} lines (limit 350)")
        fm = _parse_frontmatter(text)
        if fm.get("name") != sd.name:
            errors.append(f"{sd.name}: frontmatter name '{fm.get('name')}' != folder name")
        desc = fm.get("description", "")
        if not desc or len(desc) > 1024:
            errors.append(f"{sd.name}: description missing or > 1024 chars ({len(desc)})")
        dmi = fm.get("disable-model-invocation", "").lower()
        if sd.name in TIER_A and dmi == "true":
            errors.append(f"{sd.name}: Tier A primitive must NOT set disable-model-invocation: true")
        if sd.name in TIER_B and dmi != "true":
            errors.append(f"{sd.name}: Tier B workflow MUST set disable-model-invocation: true")
        if not (sd / "agents" / "openai.yaml").exists():
            errors.append(f"{sd.name}: missing agents/openai.yaml")

    # PUBLIC_DENYLIST scan across all text files (excluding this script & .git & dist)
    compiled = [(cat, re.compile(pat, re.IGNORECASE)) for cat, pat in PUBLIC_DENYLIST]
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if rel.parts[0] in {".git", "dist", "__pycache__", ".research"} or rel == Path("scripts/build_packages.py"):
            continue
        if path.suffix.lower() not in {".md", ".yaml", ".yml", ".json", ".csv", ".py", ".txt", ".html", ".css", ""}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for cat, rx in compiled:
            m = rx.search(content)
            if m:
                errors.append(f"DENYLIST [{cat}] in {rel}: matched '{m.group(0)}'")
    return errors


def build_archives() -> list[str]:
    built: list[str] = []
    (DIST_DIR / "skills").mkdir(parents=True, exist_ok=True)

    # Full .plugin archive
    plugin_zip = DIST_DIR / "brand-os-skills.plugin"
    with zipfile.ZipFile(plugin_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in ("README.md", "LICENSE", "docs/STANDARD.md", "docs/OWNERS.csv", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "gemini-extension.json"):
            p = ROOT / rel
            if p.exists():
                zf.write(p, arcname=rel)
        for p in sorted(SKILLS_DIR.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                zf.write(p, arcname=str(p.relative_to(ROOT)))
    built.append(str(plugin_zip.relative_to(ROOT)))

    # Individual .skill archives
    for sd in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        sz = DIST_DIR / "skills" / f"{sd.name}.skill"
        with zipfile.ZipFile(sz, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(sd.rglob("*")):
                if p.is_file() and "__pycache__" not in p.parts:
                    zf.write(p, arcname=f"{sd.name}/{p.relative_to(sd)}")
        built.append(str(sz.relative_to(ROOT)))
    return built


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify and package Brand OS Skills.")
    ap.add_argument("--verify", action="store_true", help="Run all structural and denylist checks")
    ap.add_argument("--build", action="store_true", help="Build .plugin and .skill archives")
    args = ap.parse_args()

    if not args.verify and not args.build:
        args.verify = True

    if args.verify:
        errs = verify_repo()
        if errs:
            print(f"VERIFY FAILED ({len(errs)} issues):", file=sys.stderr)
            for e in errs:
                print(f"  - {e}", file=sys.stderr)
            return 1
        print(f"VERIFY PASSED: {len(TIER_A)} Tier A + {len(TIER_B)} Tier B = {len(TIER_A | TIER_B)} skills clean, 0 denylist hits.")

    if args.build:
        built = build_archives()
        print(f"BUILT {len(built)} archives: {built[0]} + {len(built) - 1} individual .skill ZIPs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
