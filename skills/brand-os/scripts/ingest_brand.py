#!/usr/bin/env python3
"""Ingest local brand assets (Markdown, HTML, TXT) and report terminology drift & surface signals.

Works 100% offline with zero external dependencies.
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
FONT_RE = re.compile(r"font-family\s*:\s*([^;\"'}\n]+)", re.IGNORECASE)
STOP = {
    "the", "and", "for", "with", "that", "this", "your", "from", "have", "will", "what",
    "when", "where", "which", "about", "into", "more", "than", "their", "they", "them",
    "you", "our", "are", "was", "were", "can", "all", "but", "not", "one", "out", "who",
    "how", "its", "has", "been", "just", "also", "get", "make", "like", "very", "here",
}


class _SimpleHTMLText(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._skip = False
        self.headings: list[str] = []
        self.ctas: list[str] = []
        self.texts: list[str] = []
        self._cur_tag = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"script", "style"}:
            self._skip = True
        self._cur_tag = tag

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style"}:
            self._skip = False
        self._cur_tag = ""

    def handle_data(self, data: str) -> None:
        if self._skip:
            return
        t = data.strip()
        if not t:
            return
        self.texts.append(t)
        if self._cur_tag in {"h1", "h2", "h3"}:
            self.headings.append(t)
        elif self._cur_tag in {"button", "a"} and len(t) <= 45:
            self.ctas.append(t)


def ingest_dir(target: Path) -> dict[str, Any]:
    files = sorted(p for p in target.rglob("*") if p.is_file() and p.suffix.lower() in {".md", ".txt", ".html", ".htm", ".css"})
    if not files:
        raise ValueError(f"No .md/.txt/.html/.css files found under {target}")

    surfaces: list[dict[str, Any]] = []
    global_terms: collections.Counter[str] = collections.Counter()
    colors: collections.Counter[str] = collections.Counter()
    fonts: collections.Counter[str] = collections.Counter()
    term_by_surface: dict[str, set[str]] = collections.defaultdict(set)

    for p in files:
        raw = p.read_text(encoding="utf-8", errors="ignore")
        rel = str(p.relative_to(target))
        headings: list[str] = []
        ctas: list[str] = []
        plain = raw

        if p.suffix.lower() in {".html", ".htm"}:
            parser = _SimpleHTMLText()
            parser.feed(raw)
            headings = parser.headings[:15]
            ctas = list(dict.fromkeys(parser.ctas))[:12]
            plain = "\n".join(parser.texts)
        elif p.suffix.lower() == ".md":
            headings = [m.group(1).strip() for m in re.finditer(r"^#{1,3}\s+(.+)$", raw, flags=re.MULTILINE)][:15]
            ctas = [m.group(1).strip() for m in re.finditer(r"\[([^\]]{2,40})\]\([^)]+\)", raw)][:12]

        for hx in HEX_RE.findall(raw):
            colors[hx.lower()] += 1
        for fm in FONT_RE.findall(raw):
            fonts[fm.strip().split(",")[0].strip(" '\"")] += 1

        words = [w.lower() for w in re.findall(r"\b[a-zA-Z]{4,}\b", plain) if w.lower() not in STOP]
        for w in words:
            global_terms[w] += 1
            term_by_surface[w].add(rel)

        surfaces.append({
            "file": rel,
            "word_count": len(plain.split()),
            "headings": headings,
            "ctas": ctas,
        })

    # Detect potential terminology drift (frequent terms appearing on only 1 of multiple surfaces)
    single_surface = [
        {"term": t, "count": c, "only_in": next(iter(term_by_surface[t]))}
        for t, c in global_terms.most_common(60)
        if len(files) >= 2 and c >= 3 and len(term_by_surface[t]) == 1
    ]

    return {
        "files_scanned": len(files),
        "surfaces": surfaces,
        "top_terms": [{"term": t, "count": c, "surfaces": len(term_by_surface[t])} for t, c in global_terms.most_common(20)],
        "potential_terminology_drift": single_surface[:15],
        "colors_detected": [{"hex": h, "count": c} for h, c in colors.most_common(12)],
        "fonts_detected": [{"font": fn, "count": c} for fn, c in fonts.most_common(8)],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Ingest local brand assets and extract surface inventory & drift signals.")
    ap.add_argument("target_dir", help="Folder containing exported brand docs/HTML/CSS")
    ap.add_argument("--out", help="Optional JSON output path")
    ap.add_argument("--json", action="store_true", help="Print JSON to stdout")
    args = ap.parse_args()

    try:
        res = ingest_dir(Path(args.target_dir))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(res, indent=2), encoding="utf-8")

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"# Ingested Brand Inventory ({res['files_scanned']} files)")
        print(f"- Colors found: {', '.join(c['hex'] for c in res['colors_detected'][:8]) or 'none'}")
        print(f"- Fonts found: {', '.join(f['font'] for f in res['fonts_detected'][:5]) or 'none'}")
        print(f"- Top shared terms: {', '.join(t['term'] for t in res['top_terms'][:10])}")
        if res["potential_terminology_drift"]:
            print("- Potential surface-only terminology drift:")
            for d in res["potential_terminology_drift"][:8]:
                print(f"  - `{d['term']}` ({d['count']}x, only in `{d['only_in']}`)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
