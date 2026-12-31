#!/usr/bin/env python3
"""Check W3C DTCG brand/tokens.json structure and WCAG 2.1 contrast ratios.

Expects W3C DTCG-style tokens with `$value` and optional `$type`, plus an optional
`$extensions["brand-os"].contrastPairs` list of {name, fg, bg, minRatio}.
Token references use `{color.semantic.ink}` syntax.

Exit codes: 0 = PASS (all pairs meet threshold), 1 = FAIL
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def _resolve_ref(val: str, root: dict[str, Any], seen: set[str] | None = None) -> str:
    val = val.strip()
    if not (val.startswith("{") and val.endswith("}")):
        return val
    ref = val[1:-1]
    seen = seen or set()
    if ref in seen:
        raise ValueError(f"Circular token reference: {ref}")
    seen.add(ref)
    cur: Any = root
    for part in ref.split("."):
        if not isinstance(cur, dict) or part not in cur:
            raise ValueError(f"Unresolved token reference: {{{ref}}}")
        cur = cur[part]
    if isinstance(cur, dict) and "$value" in cur:
        return _resolve_ref(str(cur["$value"]), root, seen)
    raise ValueError(f"Token {{{ref}}} has no $value")


def _hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    m = HEX_RE.match(hex_color.strip())
    if not m:
        raise ValueError(f"Unsupported color format (use #RGB or #RRGGBB): {hex_color}")
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _rel_luminance(rgb: tuple[int, int, int]) -> float:
    def ch(v: int) -> float:
        s = v / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1 = _rel_luminance(_hex_to_rgb(fg_hex))
    l2 = _rel_luminance(_hex_to_rgb(bg_hex))
    lighter, darker = max(l1, l2), min(l1, l2)
    return round((lighter + 0.05) / (darker + 0.05), 2)


def audit_tokens(data: dict[str, Any]) -> dict[str, Any]:
    ext = (data.get("$extensions") or {}).get("brand-os") or {}
    pairs = ext.get("contrastPairs") or []
    results: list[dict[str, Any]] = []
    errors: list[str] = []

    if not pairs:
        errors.append("No $extensions.brand-os.contrastPairs defined to verify")

    for pair in pairs:
        name = str(pair.get("name") or "unnamed")
        min_ratio = float(pair.get("minRatio", 4.5))
        try:
            fg = _resolve_ref(str(pair["fg"]), data)
            bg = _resolve_ref(str(pair["bg"]), data)
            ratio = contrast_ratio(fg, bg)
            passed = ratio >= min_ratio
            level = "AAA" if ratio >= 7.0 else ("AA" if ratio >= 4.5 else ("AA-Large" if ratio >= 3.0 else "FAIL"))
            results.append({"name": name, "fg": fg, "bg": bg, "ratio": ratio, "minRatio": min_ratio, "level": level, "pass": passed})
            if not passed:
                errors.append(f"Pair '{name}' ({fg} on {bg}) ratio {ratio}:1 < required {min_ratio}:1")
        except Exception as exc:
            errors.append(f"Pair '{name}': {exc}")
            results.append({"name": name, "pass": False, "error": str(exc)})

    return {"status": "PASS" if not errors else "FAIL", "pairs": results, "errors": errors}


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate W3C DTCG tokens.json contrast ratios.")
    ap.add_argument("tokens_file", help="Path to brand/tokens.json")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    try:
        data = json.loads(Path(args.tokens_file).read_text(encoding="utf-8"))
        res = audit_tokens(data)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"# Token Contrast Audit — {res['status']}\n")
        print("| Pair | FG | BG | Ratio | Required | Level | Status |")
        print("| :--- | :---: | :---: | :---: | :---: | :---: | :---: |")
        for p in res["pairs"]:
            if "error" in p:
                print(f"| {p['name']} | - | - | - | - | - | FAIL ({p['error']}) |")
            else:
                st = "PASS" if p["pass"] else "FAIL"
                print(f"| {p['name']} | `{p['fg']}` | `{p['bg']}` | {p['ratio']}:1 | {p['minRatio']}:1 | {p['level']} | {st} |")
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
