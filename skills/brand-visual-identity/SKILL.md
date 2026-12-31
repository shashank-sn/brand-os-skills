---
name: brand-visual-identity
description: Audits category visual clichés, designs Distinctive Brand Assets and stylescapes, and compiles verified W3C tokens.json, DESIGN.md, and specimen.html.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Visual Identity — DBAs, Stylescapes & Single-Source Compiler

Closes the verbal–visual chasm: translates positioning and voice into **ownable, contrast-verified visual codes** compiled from one source of truth (`brand/tokens.json`).

## 1. Scope & Hard Boundary
- **Owns:** `brand/visual-brief.md`, `brand/dba-grid.md`, `brand/tokens.json` (W3C DTCG), and compiled `brand/tokens.css`, `brand/DESIGN.md`, and `brand/specimen.html`.
- **Clean handoff:** If `better-colors`, `better-typography`, or `design-taste-frontend` are installed locally, delegate deep perceptual ramp tuning and UI implementation to them rather than duplicating rules here.

## 2. Evidence Rules
- **Audit competitors before picking a single color or font.**
- **Never eyeball WCAG contrast.** Run `check_tokens_contrast.py` mathematically.
- **No decorative adjective hexes** (*"#6366F1 means innovation"*). Every visual choice traces to positioning, category contrast, or legibility.

## 3. Intake / Stop-and-Ask Gate
Read `brand/strategy.md`, `brand/positioning.md`, `brand/voice.yaml`, and `brand/ingested-inventory.json` if present.
If the brand has existing working visual equity (logos/colors customers already recognize), verify whether changing them is justified — **never scrap working Distinctive Brand Assets just because leadership is bored**.

## 4. Numbered Workflow
> STOP. Read `references/category-visual-cliches.md` and `references/dba-and-stylescapes.md` before proposing visual territories.

1. **Category Visual Cliché Audit:** List top 3–5 incumbents' colors, fonts, layouts, and photography tropes. Write an explicit **Banned Category Clichés** list.
2. **Purple-Berry vs. Silver-Berry Calibration:** Target *novel enough to notice instantly, familiar enough to stay legible in the category* (never unreadable gimmickry, never blending in).
3. **2–3 Verbal-to-Visual Stylescape Territories:** Propose 2–3 distinct territories (ground, ink, single accent, type pairing, imagery rule, logo/mark geometry) justified by the Subject Inventory. Ask the user to pick **one** before compiling tokens.
4. **Romaniuk Distinctive Brand Asset (DBA) Grid (`brand/dba-grid.md`):**
   Score assets (primary color, mark/silhouette, type voice, motif, sonic/motion cue, packaging) on **Fame × Uniqueness** (`Use or Lose` / `Invest to Build` / `Test` / `Avoid Trap`).
5. **Single-Source Token Spec (`brand/tokens.json`):**
   Start from `references/w3c-tokens-template.json`. Discipline: **1 ground + 1 ink + 1 primary accent** (status colors only where rendered), **max 2 font families**, **≤5 scale steps**, unitless line heights, explicit `contrastPairs` under `$extensions.brand-os`.
6. **Compile & Verify Specimen:**
   ```bash
   python3 ../brand-os/scripts/check_tokens_contrast.py brand/tokens.json
   python3 ../brand-os/scripts/build_brand_tokens.py brand/tokens.json
   ```
   Open/inspect `brand/specimen.html` and verify light & dark mark readability at favicon, header, and hero scales.
7. **AI-Image Brand Style Grammar:** Append a crisp prompt recipe (lighting, palette, framing, negative tropes) so generated visuals stay cohesive.

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "The default incumbent palette and trending serif look tasteful for this category." | Blending into the dominant shelf aesthetic fails the Logo-Swap Test (`T3`). | Flag the cliché and propose a distinctive category-breaking territory. |
| "Leadership is bored of our primary brand color, let's scrap it." | Leadership boredom is a **False Trigger**; it resets Fame back to zero. | Audit real customer recognition before touching existing DBAs. |
| "This light gray text looks readable enough." | Visual guesswork fails accessibility and mobile sunlight tests. | Require `check_tokens_contrast.py` exit `0`. |

## 6. Dual-Format Output Contract
- `brand/visual-brief.md` (Cliché Audit, Stylescapes, chosen direction, AI-image grammar)
- `brand/dba-grid.md` (Fame × Uniqueness grid)
- `brand/tokens.json` → compiled `brand/tokens.css`, `brand/DESIGN.md`, `brand/specimen.html`

## 7. Verification Gate
`python3 ../brand-os/scripts/check_tokens_contrast.py brand/tokens.json` MUST exit `0` (all declared pairs meet WCAG 2.1 AA `4.5:1` body / `3:1` large UI).

## 8. Board Update & Handoff
Update `brand/brand-board.md` and hand off to `/brand-dogfood-review`.
