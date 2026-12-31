#!/usr/bin/env python3
"""Deterministic, zero-dependency Brand OS prose linter.

Emits SEPARATE, UN-AVERAGED sections:
1. Scaffolding Words (5 categories)
2. AI-Slop & Structural Patterns
3. Vagueness & Generic Onlyness Checks
4. Canonical Lexicon Drift (against brand/lexicon.yaml)
5. Sentence Rhythm Bars & Voice Range Drift (against brand/voice.yaml)
6. Positioning Policy Drift (against brand/positioning.yaml blocked/prohibited claims)

Exit codes: 0 = no blocking (Red) hits, 1 = Red hits present.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path
from typing import Any

# Reuse clean YAML parser from sibling script
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
from validate_brand_pack import load_data  # noqa: E402

SCAFFOLDING_WORDS: dict[str, list[str]] = {
    "trust_me": ["proven", "best-in-class", "world-class", "revolutionary", "groundbreaking", "trusted by", "industry-leading", "award-winning"],
    "vague_problem": ["unlock your full potential", "scale with ease", "take it to the next level", "transform your business", "future-proof", "unleash"],
    "hidden_pitch": ["clarity call", "synergy session", "discovery chat", "value-packed", "no-brainer"],
    "corporate_brochure": ["robust", "seamless", "holistic", "turnkey", "end-to-end", "cutting-edge", "state-of-the-art", "synergy", "leverage", "utilize"],
    "ai_buzzwords": ["delve", "tapestry", "realm", "landscape", "supercharge", "empower", "elevate", "optimize", "maximize", "amplify", "synergize", "game-changing", "next-generation", "ai-powered"],
}

STRUCTURAL_PATTERNS: list[tuple[str, str, str, re.Pattern[str]]] = [
    ("R10", "Red", "Contrast trap ('not just X, it's Y')", re.compile(r"\bnot\s+(?:just|only|merely)\b[^.!?\n]{1,60},?\s+(?:it'?s|they'?re|but)\b", re.IGNORECASE)),
    ("R11", "Red", "Cliché AI opener", re.compile(r"\b(in today'?s fast-paced|in an ever-evolving|gone are the days|let'?s be honest|here'?s the thing|the truth is|at the end of the day)\b", re.IGNORECASE)),
    ("R12", "Yellow", "Colon/question reveal cliché", re.compile(r"\b(the best part\?|the secret\?|what if i told you|sounds impossible\?)\b", re.IGNORECASE)),
    ("R13", "Yellow", "Tricolon headline spam ('Fast. Simple. Secure.')", re.compile(r"\b[A-Z][a-z]+\.\s+[A-Z][a-z]+\.\s+[A-Z][a-z]+\.")),
    ("R14", "Yellow", "Generic 'Welcome to' / 'Meet ...' opener", re.compile(r"^\s*(welcome to|meet [a-z0-9_-]+[:,])", re.IGNORECASE)),
    ("R15", "Blue", "Heavy adverb stacking (3+ -ly words in one sentence)", re.compile(r"\b\w+ly\b[^.!?]*\b\w+ly\b[^.!?]*\b\w+ly\b", re.IGNORECASE)),
]

VAGUE_AUDIENCE_RE = re.compile(r"\b(for everyone|for anyone|all businesses|every company|modern teams everywhere)\b", re.IGNORECASE)
GENERIC_ONLYNESS_WORDS = {"best", "quality", "great", "good", "fast", "cheap", "easy", "better", "innovative", "amazing"}


def _mask_markdown(text: str) -> list[tuple[int, str]]:
    """Return (line_no, masked_line) skipping frontmatter, code blocks, lint-ignore lines, and DON'T cells."""
    lines = text.splitlines()
    out: list[tuple[int, str]] = []
    in_code = False
    in_frontmatter = False
    dont_cols: set[int] = set()
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if "lint-ignore" in stripped:
            continue
        # Detect Markdown table header columns representing anti-examples (DON'T / Avoid / Never Say)
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) or c == "" for c in cells):
                out.append((idx, stripped))
                continue
            header_like = any(re.search(r"^(?:don'?t|avoid|never\s+say|legacy|bad\s+example|before|rejected|exact\s+quote|quoted|anti[- ]?example|offending|current\s+copy|old\s+copy|what\s+we\s+don'?t\s+mean)\b", c, re.IGNORECASE) for c in cells)
            if header_like and not dont_cols:
                dont_cols = {
                    ci for ci, c in enumerate(cells)
                    if re.search(r"^(?:don'?t|avoid|never\s+say|legacy|bad\s+example|before|rejected|exact\s+quote|quoted|anti[- ]?example|offending|current\s+copy|old\s+copy|what\s+we\s+don'?t\s+mean)\b", c, re.IGNORECASE)
                }
                continue
            if dont_cols:
                kept = [c for ci, c in enumerate(cells) if ci not in dont_cols]
                clean = "| " + " | ".join(kept) + " |"
                clean = re.sub(r"`[^`]*`", "", clean)
                clean = re.sub(r"https?://\S+", "", clean)
                out.append((idx, clean))
                continue
        else:
            dont_cols = set()
        # Remove inline code & URLs before linting prose
        clean = re.sub(r"`[^`]*`", "", line)
        clean = re.sub(r"https?://\S+", "", clean)
        out.append((idx, clean))
    return out


def _split_prose_sentences(masked_lines: list[tuple[int, str]]) -> list[tuple[int, str, bool]]:
    """Extract (line_no, sentence, is_paragraph_prose) from masked lines.

    Resets staccato streak context across headings, tables, blank lines, and bullet lists
    so table cells and compact bullet specs do not trigger false R16 warnings.
    """
    out: list[tuple[int, str, bool]] = []
    for ln, line in masked_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "|")):
            out.append((ln, "", False))
            continue
        is_bullet = bool(re.match(r"^(?:[-*+]|\d+[.)])\s+", stripped))
        is_quote = stripped.startswith(">")
        body = re.sub(r"^(?:>\s*)+", "", stripped)
        body = re.sub(r"^(?:[-*+]|\d+[.)])\s+", "", body)
        body = re.sub(r"^\*\*[^*]+:\*\*\s*", "", body).strip()
        parts = re.split(r"(?<=[.!?])\s+", body)
        for p in parts:
            s = p.strip()
            if _word_count(s) >= 2:
                # Track staccato streaks only on continuous paragraph prose (non-bullet, non-quote)
                out.append((ln, s, not is_bullet and not is_quote))
    return out


def _word_count(sentence: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", sentence))


def lint_text(
    text: str,
    lexicon_path: Path | None = None,
    voice_path: Path | None = None,
    positioning_path: Path | None = None,
) -> dict[str, Any]:
    lines = _mask_markdown(text)
    scaffolding_hits: list[dict[str, Any]] = []
    slop_hits: list[dict[str, Any]] = []
    vagueness_hits: list[dict[str, Any]] = []
    lexicon_hits: list[dict[str, Any]] = []
    voice_cues: list[dict[str, Any]] = []
    positioning_hits: list[dict[str, Any]] = []

    for ln, line in lines:
        low = line.lower()
        for cat, terms in SCAFFOLDING_WORDS.items():
            for term in terms:
                if re.search(rf"\b{re.escape(term)}\b", low):
                    sev = "Red" if cat == "ai_buzzwords" else "Yellow"
                    scaffolding_hits.append({"line": ln, "severity": sev, "category": cat, "term": term, "excerpt": line.strip()[:100]})

        for rule_id, sev, label, pat in STRUCTURAL_PATTERNS:
            if pat.search(line):
                slop_hits.append({"line": ln, "rule": rule_id, "severity": sev, "pattern": label, "excerpt": line.strip()[:100]})

        if VAGUE_AUDIENCE_RE.search(line):
            vagueness_hits.append({"line": ln, "severity": "Red", "rule": "V01", "issue": "Over-broad target audience", "excerpt": line.strip()[:100]})

        if re.search(r"\bwe(?:'re| are) the only\b", low):
            words = set(re.findall(r"[a-z]+", low))
            generic_found = sorted(words & GENERIC_ONLYNESS_WORDS)
            if len(generic_found) >= 2:
                vagueness_hits.append({"line": ln, "severity": "Yellow", "rule": "V02", "issue": f"Generic adjectives in Onlyness claim: {generic_found}", "excerpt": line.strip()[:100]})

    # Canonical Lexicon Drift
    if lexicon_path and lexicon_path.exists():
        lex = load_data(lexicon_path)
        if isinstance(lex, dict):
            banned = lex.get("banned") or []
            if isinstance(banned, list):
                for ln, line in lines:
                    low = line.lower()
                    for b in banned:
                        if isinstance(b, str) and re.search(rf"\b{re.escape(b.lower())}\b", low):
                            lexicon_hits.append({"line": ln, "severity": "Red", "type": "banned_term", "found": b, "replace_with": None})
            subs = lex.get("substitutions") or []
            if isinstance(subs, list):
                for ln, line in lines:
                    low = line.lower()
                    for item in subs:
                        if isinstance(item, dict) and item.get("avoid"):
                            avoid = str(item["avoid"])
                            if re.search(rf"\b{re.escape(avoid.lower())}\b", low):
                                lexicon_hits.append({"line": ln, "severity": "Yellow", "type": "substitution", "found": avoid, "replace_with": item.get("use")})

    # Sentence Rhythm & Voice Drift (never blindly flag em-dashes alone)
    prose_items = _split_prose_sentences(lines)
    lengths: list[int] = []
    staccato_streak = 0
    for ln, s, is_para_prose in prose_items:
        if not s:
            staccato_streak = 0
            continue
        s_len = _word_count(s)
        lengths.append(s_len)
        if is_para_prose and s_len < 6:
            staccato_streak += 1
            if staccato_streak == 3:
                slop_hits.append({"line": ln, "rule": "R16", "severity": "Yellow", "pattern": "3+ consecutive staccato sentences (<6 words)", "excerpt": s[:100]})
        else:
            staccato_streak = 0
        if s_len > 35:
            slop_hits.append({"line": ln, "rule": "R17", "severity": "Blue", "pattern": f"Long sentence ({s_len}w > 35w ceiling)", "excerpt": s[:100]})

    rhythm = {"sentences": len(lengths), "mean_words": 0.0, "std_words": 0.0, "punch_3_7": 0, "default_8_18": 0, "coil_22_35": 0, "over_35": 0}
    if lengths:
        rhythm["mean_words"] = round(statistics.mean(lengths), 1)
        rhythm["std_words"] = round(statistics.pstdev(lengths), 1) if len(lengths) > 1 else 0.0
        for n in lengths:
            if n <= 7:
                rhythm["punch_3_7"] += 1
            elif n <= 18:
                rhythm["default_8_18"] += 1
            elif n <= 35:
                rhythm["coil_22_35"] += 1
            else:
                rhythm["over_35"] += 1

    if voice_path and voice_path.exists():
        voice = load_data(voice_path)
        if isinstance(voice, dict):
            stylo = voice.get("stylometry") or {}
            if isinstance(stylo, dict) and lengths:
                target_mean = stylo.get("sentence_length_mean")
                target_std = stylo.get("sentence_length_std") or 5.0
                if isinstance(target_mean, (int, float)):
                    allowed_delta = max(5.0, min(8.0, 1.5 * float(target_std)))
                    actual_delta = abs(rhythm["mean_words"] - float(target_mean))
                    if actual_delta > allowed_delta:
                        voice_cues.append({
                            "severity": "Yellow",
                            "metric": "sentence_length_mean",
                            "actual": rhythm["mean_words"],
                            "target": target_mean,
                            "note": f"Drift {actual_delta:.1f}w exceeds allowed band ±{allowed_delta:.1f}w",
                        })
                if stylo.get("emdash_per_1k") == 0:
                    emdash_count = sum(line.count("—") for _, line in lines)
                    if emdash_count >= 3:
                        voice_cues.append({
                            "severity": "Yellow",
                            "metric": "emdash_drift",
                            "actual": emdash_count,
                            "target": 0,
                            "note": f"Found {emdash_count} em-dashes vs measured baseline 0.0 per 1k words",
                        })
            avoid_phrases = voice.get("avoid_phrases") or []
            if isinstance(avoid_phrases, list):
                for ln, line in lines:
                    low = line.lower()
                    for ph in avoid_phrases:
                        if isinstance(ph, str) and ph.strip() and re.search(rf"\b{re.escape(ph.strip().lower())}\b", low):
                            voice_cues.append({"severity": "Red", "metric": "avoid_phrase", "line": ln, "phrase": ph, "note": "Explicit voice avoid-list match"})

    # Positioning Policy Drift (prohibited or enforcement=block claims)
    if positioning_path and positioning_path.exists():
        pos = load_data(positioning_path)
        if isinstance(pos, dict):
            claims = pos.get("claims") or []
            if isinstance(claims, list):
                for claim in claims:
                    if not isinstance(claim, dict):
                        continue
                    c_status = str(claim.get("status") or "").lower()
                    c_enf = str(claim.get("enforcement") or "").lower()
                    if c_status != "prohibited" and c_enf != "block":
                        continue
                    raw_name = str(claim.get("name") or "")
                    phrase = re.sub(r"\s*\[[^\]]*\]", "", raw_name).strip().strip("\"'")
                    if len(phrase) < 8 or len(phrase.split()) < 2:
                        continue
                    pat = re.compile(rf"\b{re.escape(phrase.lower())}\b")
                    for ln, line in lines:
                        if pat.search(line.lower()):
                            positioning_hits.append({
                                "line": ln,
                                "severity": "Red",
                                "claim_id": claim.get("id") or "unknown",
                                "phrase": phrase,
                                "note": f"Matches blocked positioning claim ({c_status or 'unspecified'}/{c_enf or 'unspecified'})",
                            })

    red_count = (
        sum(1 for h in scaffolding_hits if h["severity"] == "Red")
        + sum(1 for h in slop_hits if h["severity"] == "Red")
        + sum(1 for h in vagueness_hits if h["severity"] == "Red")
        + sum(1 for h in lexicon_hits if h["severity"] == "Red")
        + sum(1 for h in voice_cues if h["severity"] == "Red")
        + sum(1 for h in positioning_hits if h["severity"] == "Red")
    )

    return {
        "status": "PASS" if red_count == 0 else "FAIL",
        "red_findings": red_count,
        "scaffolding_words": scaffolding_hits,
        "ai_slop_patterns": slop_hits,
        "vagueness_and_onlyness": vagueness_hits,
        "lexicon_drift": lexicon_hits,
        "voice_drift_cues": voice_cues,
        "positioning_policy_drift": positioning_hits,
        "rhythm": rhythm,
    }


def format_markdown(report: dict[str, Any], target: str) -> str:
    r = report["rhythm"]
    lines = [
        f"# Brand Lint Report — `{target}`",
        f"**Status:** `{report['status']}` | **Blocking (Red) Findings:** {report['red_findings']}",
        "",
        "*(Sections are intentionally reported separately — never averaged into one score.)*",
        "",
        "## 1. Scaffolding Words",
    ]
    lines += [f"- [{h['severity']}] L{h['line']} ({h['category']}): `{h['term']}`" for h in report["scaffolding_words"]] or ["- None"]
    lines += ["", "## 2. AI-Slop & Structural Patterns"]
    lines += [f"- [{h['severity']}] L{h['line']} ({h['rule']}): {h['pattern']}" for h in report["ai_slop_patterns"]] or ["- None"]
    lines += ["", "## 3. Vagueness & Onlyness"]
    lines += [f"- [{h['severity']}] L{h['line']} ({h['rule']}): {h['issue']}" for h in report["vagueness_and_onlyness"]] or ["- None"]
    lines += ["", "## 4. Canonical Lexicon Drift"]
    lines += [f"- [{h['severity']}] L{h['line']} ({h['type']}): `{h['found']}` -> `{h['replace_with'] or 'REMOVE'}`" for h in report["lexicon_drift"]] or ["- None"]
    lines += ["", "## 5. Voice Drift & Sentence Rhythm"]
    lines.append(f"- Sentences: **{r['sentences']}** | Mean: **{r['mean_words']}w** | Std: **{r['std_words']}w** | Punch (3–7w): {r['punch_3_7']} | Default (8–18w): {r['default_8_18']} | Coil (22–35w): {r['coil_22_35']} | Over 35w: {r['over_35']}")
    lines += [f"- [{h['severity']}] {h['metric']}: {h['note']}" for h in report["voice_drift_cues"]] or ["- No voice drift cues"]
    lines += ["", "## 6. Positioning Policy Drift"]
    lines += [f"- [{h['severity']}] L{h['line']} ({h['claim_id']}): `{h['phrase']}` — {h['note']}" for h in report.get("positioning_policy_drift", [])] or ["- None"]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Deterministic Brand OS prose linter.")
    ap.add_argument("input_file", help="Path to Markdown or text file to lint")
    ap.add_argument("--lexicon", help="Optional path to brand/lexicon.yaml")
    ap.add_argument("--voice", help="Optional path to brand/voice.yaml")
    ap.add_argument("--positioning", help="Optional path to brand/positioning.yaml")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    path = Path(args.input_file)
    report = lint_text(
        path.read_text(encoding="utf-8"),
        Path(args.lexicon) if args.lexicon else None,
        Path(args.voice) if args.voice else None,
        Path(args.positioning) if args.positioning else None,
    )
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(format_markdown(report, path.name))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
