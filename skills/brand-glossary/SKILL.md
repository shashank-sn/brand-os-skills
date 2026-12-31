---
name: brand-glossary
description: Use when a company uses inconsistent names for the same concept, product, feature, or customer role across pages/docs, or needs a canonical brand lexicon and ubiquitous language table. Don't use for full brand voice profiles or rewriting landing pages.
metadata:
  version: "1.0.0"
  tier: "A"
  suite: "brand-os-skills"
---

# Brand Glossary — Canonical Lexicon Guardian

Eliminates synonym cycling and cross-surface terminology drift. Gives both humans and agents **one exact word per concept**.

## 1. Scope & Hard Boundary
- **Owns:** `brand/lexicon.yaml` (machine-lintable preferred/banned/substitution lists) and `brand/BRAND-GLOSSARY.md` (human definitions).
- **Does not own:** Voice rhythm, tone axes, or full messaging copy.

## 2. Evidence Rules
- Check existing docs/site via `python3 ../brand-os/scripts/ingest_brand.py <dir>` before inventing terms.
- Prefer the words **customers already use verbatim** in `brand/voc-bank.md` over internal jargon.

## 3. Workflow
> STOP. Read `references/lexicon-schema.md` before updating `brand/lexicon.yaml`.

1. **Inventory drift:** List concepts currently wearing 2+ labels (e.g., `workspace` vs. `project` vs. `board`; `client` vs. `account` vs. `partner`).
2. **Challenge fuzzy terms:** Ask via `brand-grill` when two terms could split meaning.
3. **Lock one canonical term per concept:** Record `term`, crisp 1-line `meaning`, `use_instead_of` aliases, and explicit `banned` terms. Never add a phrase to `banned` or `substitutions` if it appears inside a signature negation or preferred phrase in `voice.yaml` / deliverables (verify 0 unintended Yellow lexicon-drift hits).
4. **Update both artifacts:** Write `brand/BRAND-GLOSSARY.md` and `brand/lexicon.yaml`.

## 4. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "Variety keeps writing lively!" | Variety in product nouns confuses buyers and tanks trust (synonym cycling `R19`). | Vary verbs and rhythm; keep domain nouns 100% locked. |
| "Internal team acronyms are fine." | Buyers don't share internal shorthand. | Translate or ban internal jargon on customer-facing surfaces. |

## 5. Verification Gate
Run:
```bash
python3 ../brand-os/scripts/validate_brand_pack.py brand/
```
Confirm zero placeholders and clean YAML formatting. Report locked terms and remaining open naming conflicts.
