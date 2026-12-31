#!/usr/bin/env python3
"""Zero-LLM stylometry analyzer for real brand writing samples.

Reads 2-20 plain-text/Markdown writing samples and outputs objective,
countable baseline metrics to seed brand/voice.yaml without adjective soup.
"""

from __future__ import annotations

import argparse
import collections
import json
import math
import re
import statistics
import sys
from pathlib import Path
from typing import Any

STOPWORDS = {
    "the", "and", "to", "of", "a", "in", "that", "is", "for", "it", "on", "with",
    "as", "are", "this", "be", "or", "by", "at", "from", "an", "not", "but", "have",
    "was", "were", "can", "will", "if", "so", "no", "do", "does", "did", "has", "had",
}


def _percentile(sorted_vals: list[float], p: float) -> float:
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * p
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return round(sorted_vals[int(k)], 1)
    return round(sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f), 1)


def analyze_files(paths: list[Path]) -> dict[str, Any]:
    sent_lengths: list[int] = []
    neighbor_deltas: list[int] = []
    para_lengths: list[int] = []
    openings: collections.Counter[str] = collections.Counter()
    content_words: collections.Counter[str] = collections.Counter()
    total_words = 0
    total_questions = 0
    total_exclamations = 0
    total_emdashes = 0
    first_person = second_person = third_person = 0
    headings: list[str] = []

    for p in paths:
        raw = p.read_text(encoding="utf-8")
        raw = re.sub(r"^---\n.*?\n---\n", "", raw, flags=re.DOTALL)
        for line in raw.splitlines():
            m = re.match(r"^#{1,4}\s+(.*)$", line.strip())
            if m:
                headings.append(m.group(1).strip())
        clean = re.sub(r"```.*?```", "", raw, flags=re.DOTALL)
        clean = re.sub(r"https?://\S+", "", clean)
        paras = [blk.strip() for blk in re.split(r"\n\s*\n", clean) if blk.strip() and not blk.strip().startswith("#")]
        for para in paras:
            pw = re.findall(r"\b[\w'-]+\b", para)
            if pw:
                para_lengths.append(len(pw))
            sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", para) if s.strip()]
            prev_len: int | None = None
            for s in sents:
                words = re.findall(r"\b[\w'-]+\b", s)
                if len(words) < 2:
                    continue
                sent_lengths.append(len(words))
                total_words += len(words)
                if prev_len is not None:
                    neighbor_deltas.append(abs(len(words) - prev_len))
                prev_len = len(words)
                if s.endswith("?"):
                    total_questions += 1
                if s.endswith("!"):
                    total_exclamations += 1
                total_emdashes += s.count("—") + s.count("--")
                openings[" ".join(w.lower() for w in words[:2])] += 1
                for w in words:
                    lw = w.lower()
                    if lw in {"i", "we", "our", "my", "us"}:
                        first_person += 1
                    elif lw in {"you", "your", "yours"}:
                        second_person += 1
                    elif lw in {"they", "their", "them", "he", "she", "it", "its"}:
                        third_person += 1
                    if lw not in STOPWORDS and len(lw) >= 4:
                        content_words[lw] += 1

    sorted_lens = sorted(float(x) for x in sent_lengths)
    total_pov = first_person + second_person + third_person or 1
    case_style = "sentence_case"
    if headings:
        lower_ratio = sum(1 for h in headings if h == h.lower()) / len(headings)
        title_ratio = sum(1 for h in headings if h == h.title()) / len(headings)
        if lower_ratio >= 0.7:
            case_style = "lowercase"
        elif title_ratio >= 0.7:
            case_style = "title_case"

    confidence = "high" if total_words >= 3000 else ("medium" if total_words >= 800 else "low")
    return {
        "sample_count": len(paths),
        "total_words": total_words,
        "confidence": confidence,
        "stylometry": {
            "sentence_length_mean": round(statistics.mean(sent_lengths), 1) if sent_lengths else 0.0,
            "sentence_length_std": round(statistics.pstdev(sent_lengths), 1) if len(sent_lengths) > 1 else 0.0,
            "sentence_length_p10": _percentile(sorted_lens, 0.10),
            "sentence_length_p50": _percentile(sorted_lens, 0.50),
            "sentence_length_p90": _percentile(sorted_lens, 0.90),
            "rhythm_neighbor_delta": round(statistics.mean(neighbor_deltas), 1) if neighbor_deltas else 0.0,
            "paragraph_words_mean": round(statistics.mean(para_lengths), 1) if para_lengths else 0.0,
            "question_rate": round(total_questions / max(len(sent_lengths), 1), 3),
            "exclamation_per_1k": round(total_exclamations / max(total_words, 1) * 1000, 1),
            "emdash_per_1k": round(total_emdashes / max(total_words, 1) * 1000, 1),
            "lexical_density": round(sum(content_words.values()) / max(total_words, 1), 3),
            "heading_case": case_style,
            "pov_ratios": {
                "first_person": round(first_person / total_pov, 2),
                "second_person": round(second_person / total_pov, 2),
                "third_person": round(third_person / total_pov, 2),
            },
            "top_openings": [k for k, _ in openings.most_common(6)],
            "top_content_words": [k for k, _ in content_words.most_common(12)],
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Analyze 2-20 brand writing samples into starter stylometry metrics.")
    ap.add_argument("target", help="Directory containing .md/.txt samples or a single file")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    t = Path(args.target)
    if t.is_dir():
        paths = sorted(p for p in t.iterdir() if p.suffix.lower() in {".md", ".txt"})
    elif t.is_file():
        paths = [t]
    else:
        print(f"ERROR: target not found: {t}", file=sys.stderr)
        return 1
    if not paths:
        print(f"ERROR: no .md/.txt samples found in {t}", file=sys.stderr)
        return 1

    res = analyze_files(paths)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        s = res["stylometry"]
        print(f"# Voice Sample Analysis ({res['sample_count']} files, {res['total_words']} words, confidence: {res['confidence']})")
        print("stylometry:")
        print(f"  sentence_length_mean: {s['sentence_length_mean']}")
        print(f"  sentence_length_std: {s['sentence_length_std']}")
        print(f"  sentence_length_p10: {s['sentence_length_p10']}")
        print(f"  sentence_length_p50: {s['sentence_length_p50']}")
        print(f"  sentence_length_p90: {s['sentence_length_p90']}")
        print(f"  rhythm_neighbor_delta: {s['rhythm_neighbor_delta']}")
        print(f"  paragraph_words_mean: {s['paragraph_words_mean']}")
        print(f"  question_rate: {s['question_rate']}")
        print(f"  emdash_per_1k: {s['emdash_per_1k']}")
        print(f"  lexical_density: {s['lexical_density']}")
        print(f"  heading_case: {s['heading_case']}")
        print(f"  pov_first_second_third: [{s['pov_ratios']['first_person']}, {s['pov_ratios']['second_person']}, {s['pov_ratios']['third_person']}]")
        print(f"  top_openings: {s['top_openings']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
