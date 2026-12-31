---
name: brand-foundation
description: Establishes commercial bedrock, Vision/Mission/Purpose, trade-off values, opinionated POV and refusals, subject inventory, brand architecture, and naming.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Foundation — Economics, DNA, POV, Architecture & Naming

*"You cannot brand your way out of a bad business model. Branding is a megaphone."* Locks commercial truth, strategic refusals, multi-product architecture, and naming **before** messaging or visuals.

## 1. Scope & Hard Boundary
- **Owns:** `brand/strategy.md`, optional `brand/architecture.md`, optional `brand/naming-shortlist.md`.
- **Does not own:** Market research interviews (`/brand-research`), positioning pack (`/brand-positioning`), or design tokens (`/brand-visual-identity`).

## 2. Evidence Rules
- Tag every strategic assumption `assumed` until validated by revenue or buyer evidence.
- Numbers in the Revenue Thesis (`LTV`, `CAC`, `Sales Cycle`) must be real inputs or clearly marked `[ASSUMPTION]`.

## 3. Intake / Stop-and-Ask Gate
Read `brand/brand.yaml` and `brand/audit-report.md` if present. Call `brand-grill` (≤5 unblocked questions) for: business model/margins, what decision the brand must make easier, founder conviction/enemy, and whether multi-product naming or brand architecture is in scope.

## 4. Numbered Workflow
> STOP. Read `references/economics-and-revenue-thesis.md` before Step 1; read `references/brand-architecture-tree.md` if multi-product; read `references/naming-smile-scratch.md` if naming/renaming.

1. **Commercial Bedrock & Revenue Thesis:**
   - Score segment economics with `(LTV - CAC) ÷ Sales Cycle`.
   - Pick **one Economic Position**: `Premium $$$` | `Performance $$` | `Parity $` | `Disruption`.
   - Map the **Buying Center** (Economic Buyer, Technical Buyer, End User, Champion). *Rule: position to the check-signer's constraint and the champion's daily pain.*
2. **Decision-Forcing Question:** State the **one customer decision** this brand exists to make easier (*e.g., "Stop guessing whether a vector engine will stall past 15M vectors"*).
3. **Vision / Mission / Purpose (Clean Split):**
   - **Vision:** Where you're going (3–10 year change)
   - **Mission:** How you get there (operating action)
   - **Purpose:** Why anyone outside payroll should care
4. **Values With Trade-Offs (No Wall Posters):**
   Every value MUST pass: `"We believe [X] so strongly that we would sacrifice [Y] to protect it. We prove it by [Z]."`
5. **Opinionated POV & Refusals (12-Month Capability Clock):**
   In fast-moving tech/AI categories, features commoditize in ~12 months. Anchor durable identity on **judgment, principled refusals, and monetization alignment**. Test: *"Does this POV attract the right buyers and repel the wrong ones?"*
6. **Subject Inventory (8–12 Unique Truths):**
   List 8–12 specifics belonging *only* to this company (origin constraint, proprietary mechanism, operational ritual, real artifacts, founder scars).
7. **MKT1 Perceptions Shift Table:**
   3–5 rows: `Current Perception | Desired Perception | Concrete Proof | Channel Action`.
8. **Optional Modules (Only If Needed):**
   - **Brand Architecture** (David Aaker decision tree: Branded House / Sub-brand / Endorsed / House of Brands).
   - **Naming / Renaming** (SMILE + SCRATCH rubric, "Say it in a bar" test, domain/trademark/phonetic collision table).

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "Let's use Integrity, Excellence, and Innovation as our values." | Zero-cost adjectives explain zero real decisions. | Force the sacrifice clause (`would sacrifice [Y]`) or cut the value. |
| "Let's name our new feature its own unrelated brand." | Line extensions split mental availability and confuse buyers. | Default to Branded House unless audience/risk forces separation. |

## 6. Dual-Format Output Contract
- `brand/strategy.md` (Revenue Thesis, Decision-Forcing Line, V/M/P, Trade-Off Values, POV/Refusals, Subject Inventory, Perceptions Table)
- Optional `brand/architecture.md` and `brand/naming-shortlist.md`

## 7. Verification Gate
```bash
python3 skills/brand-os/scripts/validate_brand_pack.py brand/
python3 skills/brand-os/scripts/brand_lint.py brand/strategy.md
```
Confirm exit `0` and zero naked adjective values.

## 8. Board Update & Handoff
Update `brand/brand-board.md` and hand off to `/brand-research`.
