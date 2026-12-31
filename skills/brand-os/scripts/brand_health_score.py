#!/usr/bin/env python3
"""Compute Brand Strength Index (BSI), Invisibility (/60), and Foundation (/100) summaries.

Fixed remediation priority order for BSI:
  1. Clarity -> 2. Differentiation -> 3. Trust -> 4. Awareness -> 5. Preference
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
from validate_brand_pack import load_data  # noqa: E402

PRIORITY_ORDER = ["clarity", "differentiation", "trust", "awareness", "preference"]


def _bsi_band(score: float) -> str:
    if score < 3.5:
        return "Brand Emergency"
    if score < 5.5:
        return "Brand Neutral"
    if score < 7.5:
        return "Brand Asset"
    if score < 9.0:
        return "Brand Advantage"
    return "Category Benchmark"


def _invisibility_band(score: float) -> tuple[str, str]:
    if score <= 23:
        return ("Invisible", "brand-positioning (Order Winners & Differentiation)")
    if score <= 35:
        return ("Blending In", "brand-positioning (Blue Ocean Perceptual Map)")
    if score <= 47:
        return ("Fragile", "brand-positioning (Anti-Positioning & Exclusion Stack)")
    return ("Stand Out", "brand-gtm-governance (Quarterly Health Check)")


def compute_scores(data: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    bsi = data.get("bsi")
    if isinstance(bsi, dict):
        vals: dict[str, float] = {}
        unverified: list[str] = []
        for k in PRIORITY_ORDER:
            v = bsi.get(k)
            if v is None or (isinstance(v, str) and v.strip().lower() in {"", "null", "unverified", "pending", "n/a"}):
                unverified.append(k)
                continue
            if not isinstance(v, (int, float)) or not (0 <= float(v) <= 10):
                raise ValueError(f"bsi.{k} must be a number between 0 and 10, null, or 'unverified'")
            vals[k] = float(v)
        if not vals:
            raise ValueError("bsi must include at least one numeric dimension between 0 and 10")
        avg = round(sum(vals.values()) / len(vals), 2)
        bottleneck = next((k for k in PRIORITY_ORDER if k in vals and vals[k] < 6.0), min(vals, key=lambda k: vals[k]))
        out["bsi"] = {
            "score": avg,
            "band": _bsi_band(avg),
            "dimensions": vals,
            "measured_count": len(vals),
            "total_dimensions": len(PRIORITY_ORDER),
            "unverified_dimensions": unverified,
            "fix_first": bottleneck,
            "priority_order": PRIORITY_ORDER,
        }

    inv = data.get("invisibility")
    if isinstance(inv, dict):
        dims = {}
        for k in ("messaging", "visual", "strategy"):
            v = inv.get(k)
            if not isinstance(v, (int, float)) or not (0 <= float(v) <= 20):
                raise ValueError(f"invisibility.{k} must be a number between 0 and 20")
            dims[k] = float(v)
        total = round(sum(dims.values()), 1)
        band, next_step = _invisibility_band(total)
        out["invisibility"] = {"score": total, "max": 60, "band": band, "dimensions": dims, "recommended_next": next_step}

    fnd = data.get("foundation")
    if isinstance(fnd, dict):
        dims = {}
        for k in ("positioning_clarity", "messaging_consistency", "market_perception", "differentiation_defensibility"):
            v = fnd.get(k)
            if not isinstance(v, (int, float)) or not (0 <= float(v) <= 25):
                raise ValueError(f"foundation.{k} must be a number between 0 and 25")
            dims[k] = float(v)
        total = round(sum(dims.values()), 1)
        weakest = min(dims, key=lambda k: dims[k])
        out["foundation"] = {"score": total, "max": 100, "dimensions": dims, "weakest_module": weakest}

    if not out:
        raise ValueError("Input must contain at least one of: bsi, invisibility, foundation")
    return out


def main() -> int:
    epilog = (
        "Expected JSON/YAML input schema (include one or more top-level sections):\n"
        "  {\n"
        '    "bsi": {"clarity": 4, "differentiation": 5, "trust": 6, "awareness": "unverified", "preference": null},\n'
        '    "invisibility": {"messaging": 8, "visual": 10, "strategy": 9},\n'
        '    "foundation": {"positioning_clarity": 12, "messaging_consistency": 10, "market_perception": 15, "differentiation_defensibility": 11}\n'
        "  }\n"
        'Note: unmeasured BSI dimensions accept null or "unverified" and are excluded from the average.'
    )
    ap = argparse.ArgumentParser(
        description="Compute Brand OS diagnostic health scores.",
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("input_file", help="Path to JSON or YAML score file")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    try:
        res = compute_scores(load_data(Path(args.input_file)))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print("# Brand Health Scorecard\n")
        if "bsi" in res:
            b = res["bsi"]
            unv = f" | Unverified: {', '.join(b['unverified_dimensions'])}" if b["unverified_dimensions"] else ""
            print(f"- **BSI:** **{b['score']} / 10** (`{b['band']}`, {b['measured_count']}/{b['total_dimensions']} dimensions measured{unv}) — Fix first: `{b['fix_first']}`")
        if "invisibility" in res:
            i = res["invisibility"]
            print(f"- **Invisibility Audit:** **{i['score']} / 60** (`{i['band']}`) — Next: `{i['recommended_next']}`")
        if "foundation" in res:
            f = res["foundation"]
            print(f"- **Foundation Audit:** **{f['score']} / 100** — Weakest module: `{f['weakest_module']}`")
    return 0


if __name__ == "__main__":
    sys.exit(main())
