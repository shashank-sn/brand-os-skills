#!/usr/bin/env python3
"""Compute Ehrenberg-Bass Category Entry Point (CEP) Mental Availability metrics.

Input CSV format:
  respondent_id,brand,<cep_1>,<cep_2>,...   (values: 1/0 or yes/no/true/false)

Formulas (Jenni Romaniuk / LinkedIn B2B Institute):
- Mental Penetration = respondents linking brand to >=1 CEP / total respondents
- Network Size = avg CEPs linked among buyers linking >=1 CEP
- Mental Market Share (MMS) = brand CEP links / total category CEP links
- Expected = (brand_total_links * cep_total_links) / grand_total_links
- Deviation (pp) = (actual - expected) / total_respondents * 100
  >= +5pp => Mental Advantage | <= -5pp => Mental Disadvantage
"""

from __future__ import annotations

import argparse
import collections
import csv
import json
import sys
from pathlib import Path
from typing import Any


def _truthy(val: str | None) -> int:
    return 1 if (val or "").strip().lower() in {"1", "yes", "true", "y"} else 0


def compute_cep_metrics(csv_path: Path) -> dict[str, Any]:
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        if "respondent_id" not in fields or "brand" not in fields:
            raise ValueError("CSV must contain 'respondent_id' and 'brand' columns")
        ceps = [c for c in fields if c not in {"respondent_id", "brand"}]
        if not ceps:
            raise ValueError("CSV must contain at least one CEP column")

        respondents: set[str] = set()
        brand_links: dict[str, collections.Counter[str]] = collections.defaultdict(collections.Counter)
        brand_any: dict[str, set[str]] = collections.defaultdict(set)
        brand_totals: collections.Counter[str] = collections.Counter()
        cep_totals: collections.Counter[str] = collections.Counter()
        grand_total = 0

        for row in reader:
            rid = (row.get("respondent_id") or "").strip()
            brand = (row.get("brand") or "").strip()
            if not rid or not brand:
                continue
            respondents.add(rid)
            linked_any = False
            for c in ceps:
                hit = _truthy(row.get(c))
                if hit:
                    brand_links[brand][c] += 1
                    brand_totals[brand] += 1
                    cep_totals[c] += 1
                    grand_total += 1
                    linked_any = True
            if linked_any:
                brand_any[brand].add(rid)

    n_resp = len(respondents) or 1
    brands_out: list[dict[str, Any]] = []
    for brand in sorted(set(brand_totals) | set(brand_any)):
        b_total = brand_totals[brand]
        aware_count = len(brand_any[brand])
        mp = round(aware_count / n_resp * 100, 1)
        ns = round(b_total / aware_count, 2) if aware_count else 0.0
        mms = round(b_total / max(grand_total, 1) * 100, 1)
        deviations: dict[str, dict[str, Any]] = {}
        for c in ceps:
            actual = brand_links[brand][c]
            expected = (b_total * cep_totals[c] / grand_total) if grand_total else 0.0
            dev_pp = round((actual - expected) / n_resp * 100, 1)
            label = "advantage" if dev_pp >= 5.0 else ("disadvantage" if dev_pp <= -5.0 else "parity")
            deviations[c] = {"actual": actual, "expected": round(expected, 1), "deviation_pp": dev_pp, "status": label}
        brands_out.append({
            "brand": brand,
            "total_links": b_total,
            "mental_penetration_pct": mp,
            "network_size": ns,
            "mental_market_share_pct": mms,
            "ceps": deviations,
        })

    return {
        "respondents": len(respondents),
        "low_sample_warning": len(respondents) < 30,
        "ceps": ceps,
        "grand_total_links": grand_total,
        "brands": brands_out,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Compute CEP Mental Availability metrics from survey CSV.")
    ap.add_argument("csv_file", help="Path to survey CSV")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    try:
        res = compute_cep_metrics(Path(args.csv_file))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"# CEP Mental Availability Report ({res['respondents']} respondents, {res['grand_total_links']} total links)\n")
        if res["low_sample_warning"]:
            print(f"> **LOW SAMPLE WARNING:** `n = {res['respondents']} < 30` — treat ±5pp Mental Advantage/Disadvantage tags as directional hypotheses only. Re-field at `n >= 150` before locking spend.\n")
        print("| Brand | Mental Penetration | Network Size | Mental Market Share |")
        print("| :--- | :---: | :---: | :---: |")
        for b in res["brands"]:
            print(f"| {b['brand']} | {b['mental_penetration_pct']}% | {b['network_size']} | {b['mental_market_share_pct']}% |")
        print("\n## Mental Advantage / Disadvantage (±5pp Threshold)\n")
        for b in res["brands"]:
            adv = [f"`{c}` ({d['deviation_pp']:+.1f}pp)" for c, d in b["ceps"].items() if d["status"] == "advantage"]
            dis = [f"`{c}` ({d['deviation_pp']:+.1f}pp)" for c, d in b["ceps"].items() if d["status"] == "disadvantage"]
            print(f"- **{b['brand']}**: Advantages: {', '.join(adv) or 'none'} | Disadvantages: {', '.join(dis) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
