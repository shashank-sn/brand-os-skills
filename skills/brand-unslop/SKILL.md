---
name: brand-unslop
description: Use when editing, auditing, or checking marketing copy, brand docs, landing pages, emails, or social posts for AI writing tells, scaffolding words, corporate fluff, or generic filler while preserving the writer's real voice. Don't use for creating positioning strategy or building a new voice profile from scratch.
metadata:
  version: "1.0.0"
  tier: "A"
  suite: "brand-os-skills"
---

# Brand Unslop — Voice-Preserving Anti-Slop Guard

Removes generic AI fingerprints, scaffolding words, and hollow filler **without flattening real human voice**. Works 100% standalone using `../brand-os/scripts/brand_lint.py` and stable numbered rules.

## 1. Scope & Hard Boundary
- **Owns:** Post-draft slop removal (`Edit` mode), evidence-only pattern detection (`Detect` mode), and the **Portability Test**.
- **Does not own:** Strategic repositioning, inventing new proof, or rewriting strong human sentences just to sound "polished."
- **Rule of minimum effective edit:** Leave distinctive, concrete human sentences untouched.

## 2. Two Modes
- **Edit (default):** Make the smallest edit that removes flagged patterns while preserving meaning, facts, and voice. Return: (1) cleaned draft, (2) compact `What changed` list citing Rule IDs (`R01..R20`), (3) any `[PROOF REQUIRED]` gaps.
- **Detect (audit-only):** Quote exact lines and rule IDs **without rewriting**, **without assigning a fake "% AI" score**, and **without guessing whether AI wrote it**. Named patterns are verifiable evidence; detector guesses are not.

## 3. Evidence & Preservation Rules
- **Never alter numbers, dates, names, quotes, or claims.** If removing fluff leaves a claim unsupported, tag `[PROOF REQUIRED]`.
- **Do not blindly ban em dashes alone.** Strong human writers use them naturally. Flag em dashes only when stacked into repetitive dramatic crutches alongside other tells.
- Check `brand/lexicon.yaml` and `brand/voice.yaml` if present; project brand rules override generic defaults.

## 4. Workflow
> STOP. Read `references/copy-tells-registry.md` for the full numbered rule catalog (`R01..R20`) before running Edit or Detect.

1. Run the deterministic linter first:
   ```bash
   python3 skills/brand-os/scripts/brand_lint.py <draft_path> \
     --lexicon brand/lexicon.yaml --voice brand/voice.yaml
   ```
   *(Omit `--lexicon`/`--voice` if those files don't exist yet.)*
2. Apply the **Portability Test** to every hero line, subhead, and claim:
   *"Could this sentence move unchanged to a competitor or another industry?"* → If yes, flag or tighten with a concrete mechanism/noun/fact from `brand/facts.csv` or `brand/voc-bank.md`.
3. Fix all `Red` and high-signal `Yellow` findings while keeping sentence rhythm natural (mix short `3–7w`, default `8–18w`, and occasional `22–35w`).
4. Check the edited result against `eval.md` (pass/fail self-check) before replying.

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "I'll rewrite every paragraph so it reads smoother." | Over-editing destroys authentic voice and inserts *new* statistical-average phrasing. | Edit only lines violating a named rule or Portability Test. |
| "I'll delete the slop without replacing it with specifics." | Pure subtraction leaves a sterile void with zero conviction. | Flag missing specifics with `[PROOF REQUIRED]` or ask the user for one concrete detail. |

## 6. Output Contract
- **Edit mode:** Cleaned prose + `What changed (Rule IDs)` + `Lint Result` (`PASS`/`FAIL` + Red count) + `Missing Proof`.
- **Detect mode:** Table of `Line | Rule ID | Severity | Quote | Why it's weak`.

## 7. Verification Gate
Re-run `python3 skills/brand-os/scripts/brand_lint.py` on the final edited file and confirm **0 Red findings** (exit `0`) before delivering. Report the exact separate sections — never average scores.
