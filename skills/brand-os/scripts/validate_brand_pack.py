#!/usr/bin/env python3
"""Validate a brand/ directory pack using Python 3.10+ standard library only.

Checks:
- brand.yaml / brand.json required keys & confidence enum
- positioning.yaml / positioning.json schema v1 structure, cross-refs, & expired sources
- facts.csv required columns & allowed confidence/clearance values
- Optional Markdown confidence tags & placeholder leaks ([INSERT], TODO, TBD)

Exit codes: 0 = PASS, 1 = BLOCK
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any

CONFIDENCE_VALUES = {"validated", "researched", "assumed"}
CLAIM_KINDS = {"fact", "comparison", "superlative", "customer", "roadmap"}
CLAIM_STATUSES = {"approved", "review_required", "prohibited"}
ENFORCEMENTS = {"block", "warn", "suggest"}
SOURCE_STATUSES = {"approved", "draft", "deprecated"}
PILLAR_LEVELS = {"must", "should", "opportunity"}
RULE_TYPES = {"contradiction", "prohibited_language", "required_disclosure", "campaign_drift"}
PLACEHOLDER_RE = re.compile(r"\[INSERT[^\]]*\]|\bTODO\b|\bTBD\b|<<[^>]+>>", re.IGNORECASE)
ABS_USER_PATH_RE = re.compile(r"(?:/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/)")
TMP_PATH_RE = re.compile(r"/tmp/[A-Za-z0-9._-]+")
WRITING_BRIEF_FORMATS = {"general", "social", "deck", "outreach", "blog", "audit", "website"}


def _strip_inline_comment(line: str) -> str:
    in_s = False
    in_d = False
    for i, ch in enumerate(line):
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s:
            in_d = not in_d
        elif ch == "#" and not in_s and not in_d:
            if i == 0 or line[i - 1].isspace():
                return line[:i].rstrip()
    return line.rstrip()


def _parse_scalar(val: str) -> Any:
    val = val.strip()
    if val in ("", "null", "None", "~"):
        return None
    if val == "true":
        return True
    if val == "false":
        return False
    if val == "[]":
        return []
    if val == "{}":
        return {}
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(p) for p in _split_csv_brackets(inner)]
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        return val[1:-1]
    if re.fullmatch(r"-?\d+", val):
        return int(val)
    if re.fullmatch(r"-?\d+\.\d+", val):
        return float(val)
    return val


def _split_csv_brackets(text: str) -> list[str]:
    parts, buf = [], []
    in_s = in_d = False
    for ch in text:
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s:
            in_d = not in_d
        if ch == "," and not in_s and not in_d:
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        parts.append("".join(buf).strip())
    return parts


def parse_simple_yaml(text: str) -> Any:
    """Parse a clean subset of YAML (nested dicts, lists, scalars, inline arrays)."""
    lines = []
    for raw in text.splitlines():
        cleaned = _strip_inline_comment(raw)
        if not cleaned.strip():
            continue
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        lines.append((indent, cleaned.strip()))
    if not lines:
        return {}
    idx = 0

    def parse_block(min_indent: int) -> Any:
        nonlocal idx
        if idx >= len(lines):
            return {}
        if lines[idx][1].startswith("- "):
            arr: list[Any] = []
            while idx < len(lines) and lines[idx][0] == min_indent and lines[idx][1].startswith("- "):
                item_str = lines[idx][1][2:].strip()
                idx += 1
                if not item_str:
                    arr.append(parse_block(lines[idx][0]) if idx < len(lines) and lines[idx][0] > min_indent else None)
                elif ":" in item_str and not item_str.startswith(('"', "'")):
                    k, v = item_str.split(":", 1)
                    obj: dict[str, Any] = {}
                    v = v.strip()
                    if v == "":
                        obj[k.strip()] = parse_block(lines[idx][0]) if idx < len(lines) and lines[idx][0] > min_indent else {}
                    else:
                        obj[k.strip()] = _parse_scalar(v)
                    while idx < len(lines) and lines[idx][0] > min_indent and not lines[idx][1].startswith("- "):
                        sub_indent, sub_content = lines[idx]
                        if ":" not in sub_content:
                            idx += 1
                            continue
                        sk, sv = sub_content.split(":", 1)
                        idx += 1
                        sv = sv.strip()
                        if sv == "":
                            obj[sk.strip()] = parse_block(lines[idx][0]) if idx < len(lines) and lines[idx][0] > sub_indent else []
                        else:
                            obj[sk.strip()] = _parse_scalar(sv)
                    arr.append(obj)
                else:
                    arr.append(_parse_scalar(item_str))
            return arr
        mapping: dict[str, Any] = {}
        while idx < len(lines) and lines[idx][0] == min_indent and not lines[idx][1].startswith("- "):
            content = lines[idx][1]
            if ":" not in content:
                idx += 1
                continue
            key, val = content.split(":", 1)
            idx += 1
            val = val.strip()
            if val == "":
                if idx < len(lines) and lines[idx][0] > min_indent:
                    mapping[key.strip()] = parse_block(lines[idx][0])
                else:
                    mapping[key.strip()] = {}
            else:
                mapping[key.strip()] = _parse_scalar(val)
        return mapping

    return parse_block(lines[0][0])


def load_data(path: Path) -> Any:
    raw = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(raw)
    return parse_simple_yaml(raw)


def _today() -> dt.date:
    return dt.date.today()


def _check_date(val: Any) -> dt.date | None:
    if not isinstance(val, str):
        return None
    try:
        return dt.date.fromisoformat(val[:10])
    except ValueError:
        return None


def validate_positioning(path: Path, data: Any, errors: list[dict[str, str]], warnings: list[dict[str, str]], as_of: dt.date | None = None) -> None:
    loc = str(path.name)
    if not isinstance(data, dict):
        errors.append({"file": loc, "code": "schema", "message": "positioning pack must be a mapping"})
        return
    if str(data.get("schemaVersion")) != "1":
        errors.append({"file": loc, "code": "schemaVersion", "message": "schemaVersion must be '1'"})
    for req in ("id", "name", "version", "defaultLocale"):
        if not data.get(req):
            errors.append({"file": loc, "code": "missing_field", "message": f"Missing required field: {req}"})

    sources = data.get("sources") or []
    source_ids: dict[str, dict[str, Any]] = {}
    today = as_of or _today()
    if isinstance(sources, list):
        for s in sources:
            if not isinstance(s, dict) or not s.get("id"):
                errors.append({"file": loc, "code": "source", "message": "Each source requires an id"})
                continue
            sid = str(s["id"])
            source_ids[sid] = s
            status = s.get("status")
            if status not in SOURCE_STATUSES:
                errors.append({"file": loc, "code": "source_status", "message": f"Source '{sid}' invalid status: {status}"})
            exp = _check_date(s.get("expiresAt"))
            if exp and exp < today and status != "deprecated":
                warnings.append({"file": loc, "code": "stale_evidence", "message": f"Source '{sid}' ({status}) expired on {exp.isoformat()}"})

    competitors = data.get("competitors") or []
    comp_ids = {str(c.get("id")) for c in competitors if isinstance(c, dict) and c.get("id")}

    pillars = data.get("pillars") or []
    if isinstance(pillars, list):
        for p in pillars:
            if not isinstance(p, dict) or not p.get("id"):
                errors.append({"file": loc, "code": "pillar", "message": "Each pillar requires an id"})
                continue
            pid = str(p["id"])
            for sid in (p.get("sourceIds") or []):
                if sid not in source_ids:
                    errors.append({"file": loc, "code": "bad_ref", "message": f"Pillar '{pid}' references unknown sourceId '{sid}'"})
            lvl = p.get("requirement", {}).get("level") if isinstance(p.get("requirement"), dict) else None
            if lvl and lvl not in PILLAR_LEVELS:
                errors.append({"file": loc, "code": "pillar_level", "message": f"Pillar '{pid}' invalid requirement.level: {lvl}"})

    claims = data.get("claims") or []
    if isinstance(claims, list):
        for c in claims:
            if not isinstance(c, dict) or not c.get("id"):
                errors.append({"file": loc, "code": "claim", "message": "Each claim requires an id"})
                continue
            cid = str(c["id"])
            if c.get("kind") not in CLAIM_KINDS:
                errors.append({"file": loc, "code": "claim_kind", "message": f"Claim '{cid}' invalid kind: {c.get('kind')}"})
            if c.get("status") not in CLAIM_STATUSES:
                errors.append({"file": loc, "code": "claim_status", "message": f"Claim '{cid}' invalid status: {c.get('status')}"})
            if c.get("enforcement") not in ENFORCEMENTS:
                errors.append({"file": loc, "code": "claim_enforcement", "message": f"Claim '{cid}' invalid enforcement: {c.get('enforcement')}"})
            comp_ref = c.get("competitorId")
            if comp_ref and str(comp_ref) not in comp_ids:
                errors.append({"file": loc, "code": "bad_ref", "message": f"Claim '{cid}' references unknown competitorId '{comp_ref}'"})
            for sid in (c.get("sourceIds") or []):
                if sid not in source_ids:
                    errors.append({"file": loc, "code": "bad_ref", "message": f"Claim '{cid}' references unknown sourceId '{sid}'"})
                elif c.get("status") == "approved" and source_ids[sid].get("status") != "approved":
                    errors.append({"file": loc, "code": "unapproved_source", "message": f"Approved claim '{cid}' cites non-approved source '{sid}'"})
            exp = _check_date(c.get("expiresAt"))
            if exp and exp < today and c.get("status") == "approved":
                warnings.append({"file": loc, "code": "stale_claim", "message": f"Approved claim '{cid}' expired on {exp.isoformat()}"})

    rules = data.get("rules") or []
    if isinstance(rules, list):
        for r in rules:
            if not isinstance(r, dict) or not r.get("id"):
                errors.append({"file": loc, "code": "rule", "message": "Each rule requires an id"})
                continue
            rid = str(r["id"])
            if r.get("type") not in RULE_TYPES:
                errors.append({"file": loc, "code": "rule_type", "message": f"Rule '{rid}' invalid type: {r.get('type')}"})
            if r.get("enforcement") not in ENFORCEMENTS:
                errors.append({"file": loc, "code": "rule_enforcement", "message": f"Rule '{rid}' invalid enforcement: {r.get('enforcement')}"})


def validate_facts_csv(path: Path, errors: list[dict[str, str]], warnings: list[dict[str, str]]) -> None:
    required = {"fact_id", "claim", "source", "verified_date", "confidence", "clearance"}
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        cols = set(reader.fieldnames or [])
        missing = required - cols
        if missing:
            errors.append({"file": path.name, "code": "csv_columns", "message": f"Missing columns: {sorted(missing)}"})
            return
        seen_ids: set[str] = set()
        for line_no, row in enumerate(reader, start=2):
            fid = (row.get("fact_id") or "").strip()
            if not fid:
                errors.append({"file": f"{path.name}:{line_no}", "code": "fact_id", "message": "Empty fact_id"})
                continue
            if fid in seen_ids:
                errors.append({"file": f"{path.name}:{line_no}", "code": "duplicate_id", "message": f"Duplicate fact_id '{fid}'"})
            seen_ids.add(fid)
            conf = (row.get("confidence") or "").strip().lower()
            if conf not in CONFIDENCE_VALUES:
                errors.append({"file": f"{path.name}:{line_no}", "code": "confidence", "message": f"Invalid confidence '{conf}'"})
            clearance = (row.get("clearance") or "").strip().lower()
            if clearance not in {"public", "internal", "restricted", "pending"}:
                warnings.append({"file": f"{path.name}:{line_no}", "code": "clearance", "message": f"Unusual clearance '{clearance}'"})


def validate_voice(path: Path, data: Any, errors: list[dict[str, str]], warnings: list[dict[str, str]]) -> None:
    loc = path.name
    if not isinstance(data, dict):
        errors.append({"file": loc, "code": "schema", "message": "voice.yaml must be a mapping"})
        return
    conf = data.get("confidence")
    if conf is not None and str(conf) not in CONFIDENCE_VALUES:
        warnings.append({"file": loc, "code": "confidence", "message": f"Non-standard confidence '{conf}' (expected validated | researched | assumed)"})
    axes = data.get("axes")
    if isinstance(axes, dict):
        for k, v in axes.items():
            if not isinstance(v, (int, float)) or not (1 <= float(v) <= 5):
                warnings.append({"file": loc, "code": "voice_axis", "message": f"Axis '{k}' value '{v}' outside NN/g 1-5 scale"})


def validate_lexicon(path: Path, data: Any, errors: list[dict[str, str]], warnings: list[dict[str, str]]) -> None:
    loc = path.name
    if not isinstance(data, dict):
        errors.append({"file": loc, "code": "schema", "message": "lexicon.yaml must be a mapping"})
        return
    for key in ("preferred", "banned", "substitutions"):
        val = data.get(key)
        if val is not None and not isinstance(val, list):
            errors.append({"file": loc, "code": "schema", "message": f"lexicon.{key} must be a list"})


def validate_writing_brief(path: Path, data: Any, errors: list[dict[str, str]]) -> None:
    loc = path.name
    if not isinstance(data, dict):
        errors.append({"file": loc, "code": "schema", "message": "writing-brief.json must be a mapping"})
        return
    if str(data.get("version", "")) != "1":
        errors.append({"file": loc, "code": "version", "message": "writing-brief.json version must be '1'"})
    fmt = data.get("format")
    if fmt is not None and str(fmt) not in WRITING_BRIEF_FORMATS:
        errors.append({"file": loc, "code": "format", "message": f"Invalid format '{fmt}' (allowed: {sorted(WRITING_BRIEF_FORMATS)})"})


def validate_brand_dir(brand_dir: Path, as_of: dt.date | None = None) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    checked: list[str] = []

    if not brand_dir.is_dir():
        return {"status": "FAIL", "checked": [], "errors": [{"file": str(brand_dir), "code": "missing_dir", "message": "Brand directory does not exist"}], "warnings": []}

    registered_files: set[str] = set()
    brand_meta = brand_dir / "brand.yaml"
    if not brand_meta.exists():
        brand_meta = brand_dir / "brand.json"
    if brand_meta.exists():
        checked.append(brand_meta.name)
        data = load_data(brand_meta)
        if not isinstance(data, dict):
            errors.append({"file": brand_meta.name, "code": "schema", "message": "brand metadata must be a mapping"})
        else:
            for req in ("name", "business_model", "stage"):
                if not data.get(req):
                    errors.append({"file": brand_meta.name, "code": "missing_field", "message": f"Missing required field: {req}"})
            conf = data.get("confidence")
            if conf and str(conf) not in CONFIDENCE_VALUES:
                errors.append({"file": brand_meta.name, "code": "confidence", "message": f"Invalid confidence: {conf}"})
            artifacts = data.get("artifacts")
            if isinstance(artifacts, dict):
                for key, rel in artifacts.items():
                    if not isinstance(rel, str):
                        continue
                    fname = Path(rel).name
                    registered_files.add(fname)
                    if not (brand_dir / fname).exists():
                        errors.append({"file": brand_meta.name, "code": "broken_artifact_ref", "message": f"artifacts.{key} points to missing file '{fname}'"})
                # Check for unregistered files in brand/
                ignored = {brand_meta.name}
                for p in sorted(brand_dir.iterdir()):
                    if p.is_file() and p.name not in ignored and p.name not in registered_files:
                        warnings.append({"file": brand_meta.name, "code": "unregistered_artifact", "message": f"File '{p.name}' is not listed under artifacts:"})
    else:
        warnings.append({"file": "brand.yaml", "code": "missing_file", "message": "No brand.yaml or brand.json found"})

    pos_path = brand_dir / "positioning.yaml"
    if not pos_path.exists():
        pos_path = brand_dir / "positioning.json"
    if pos_path.exists():
        checked.append(pos_path.name)
        validate_positioning(pos_path, load_data(pos_path), errors, warnings, as_of=as_of)

    voice_path = brand_dir / "voice.yaml"
    if voice_path.exists():
        checked.append(voice_path.name)
        validate_voice(voice_path, load_data(voice_path), errors, warnings)

    lex_path = brand_dir / "lexicon.yaml"
    if lex_path.exists():
        checked.append(lex_path.name)
        validate_lexicon(lex_path, load_data(lex_path), errors, warnings)

    wb_path = brand_dir / "writing-brief.json"
    if wb_path.exists():
        checked.append(wb_path.name)
        try:
            validate_writing_brief(wb_path, load_data(wb_path), errors)
        except json.JSONDecodeError as exc:
            errors.append({"file": wb_path.name, "code": "json", "message": f"Invalid JSON: {exc}"})

    tok_path = brand_dir / "tokens.json"
    if tok_path.exists():
        checked.append(tok_path.name)
        try:
            tdata = json.loads(tok_path.read_text(encoding="utf-8"))
            if not isinstance(tdata, dict):
                errors.append({"file": tok_path.name, "code": "schema", "message": "tokens.json must be a JSON object"})
        except json.JSONDecodeError as exc:
            errors.append({"file": tok_path.name, "code": "json", "message": f"Invalid JSON: {exc}"})

    facts_path = brand_dir / "facts.csv"
    if facts_path.exists():
        checked.append(facts_path.name)
        validate_facts_csv(facts_path, errors, warnings)

    for text_file in sorted(p for p in brand_dir.iterdir() if p.is_file() and p.suffix.lower() in {".md", ".yaml", ".yml", ".json"}):
        if text_file.suffix.lower() == ".md":
            checked.append(text_file.name)
        text = text_file.read_text(encoding="utf-8")
        for ln, line in enumerate(text.splitlines(), start=1):
            if text_file.suffix.lower() == ".md" and PLACEHOLDER_RE.search(line):
                errors.append({"file": f"{text_file.name}:{ln}", "code": "placeholder", "message": f"Unresolved placeholder: {line.strip()[:80]}"})
            if ABS_USER_PATH_RE.search(line):
                errors.append({"file": f"{text_file.name}:{ln}", "code": "local_path_leak", "message": f"Absolute user path leaked: {line.strip()[:80]}"})
            elif TMP_PATH_RE.search(line):
                warnings.append({"file": f"{text_file.name}:{ln}", "code": "tmp_path_leak", "message": f"Temporary /tmp path reference: {line.strip()[:80]}"})

    status = "PASS" if not errors else "FAIL"
    return {"status": status, "checked": checked, "errors": errors, "warnings": warnings}


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate a Brand OS brand/ directory pack.")
    ap.add_argument("brand_dir", help="Path to brand/ directory")
    ap.add_argument("--as-of", help="Reference date (YYYY-MM-DD) for expiry checks (defaults to today)")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    as_of_date = None
    if args.as_of:
        try:
            as_of_date = dt.date.fromisoformat(args.as_of)
        except ValueError:
            print(f"ERROR: invalid --as-of date '{args.as_of}' (use YYYY-MM-DD)", file=sys.stderr)
            return 1

    result = validate_brand_dir(Path(args.brand_dir), as_of=as_of_date)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Brand Pack Validation: {result['status']} ({len(result['checked'])} files checked)")
        for e in result["errors"]:
            print(f"  [BLOCK] {e['file']} ({e['code']}): {e['message']}")
        for w in result["warnings"]:
            print(f"  [WARN]  {w['file']} ({w['code']}): {w['message']}")
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
