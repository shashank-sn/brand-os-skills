---
name: brand-messaging
description: Translates positioning, CEPs, and VoC into a 1-page Messaging House, buyer-routed narratives, 3-type proof libraries, plain-facts specs, and channel copy.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Messaging — Buyer-Routed Hierarchy, Proof & Channel Copy

Translates `brand/positioning.yaml`, `brand/ceps.md`, and `brand/voc-bank.md` into crisp, ship-ready messaging — **never** forcing one dogma across every buyer type.

## 1. Scope & Hard Boundary
- **Owns:** `brand/messaging.md` (<1-page Messaging House + boilerplates), `brand/narrative-deck.md`, `brand/proof-library.md`, and updates to `brand/facts.csv`.
- **Does not own:** Redefining positioning (`/brand-positioning`) or setting voice rules (`/brand-voice`).

## 2. Evidence & Claim Rules
- Every metric, customer quote, logo, or comparison claim **must** exist in `brand/facts.csv` or `brand/voc-bank.md`. Otherwise write `[PROOF REQUIRED]` — never invent numbers.
- **Clarity before Persuasion:** If a target buyer cannot tell *what it is* and *who it is for* in 5 seconds, clever headlines fail automatically.
- **Plain-Facts Spec Block:** Alongside distinctive voice, always include a clean, un-spun block of quotable facts (what it is, pricing model, limits, specs, integrations) so both humans and AI assistants can retrieve accurate facts effortlessly.

## 3. Intake / Stop-and-Ask Gate
Read `brand/brand.yaml`, `brand/positioning.yaml`, `brand/ceps.md`, `brand/voc-bank.md`, `brand/voice.yaml`, and `brand/facts.csv`.
If `brand/positioning.yaml` is missing, warn that messaging will be `Hypothesis-Grade` and recommend `/brand-positioning` first (or confirm proceeding with stated assumptions).

## 4. Workflow — Route by Buyer Model
> STOP. Read the matching channel file(s) in `references/channels/` before drafting any channel asset.

1. **Select the Right Messaging Engine (`../brand-os/references/routing-matrix.md`):**
   - **B2B SaaS / DevTools / Infra** → **FletchPMM Champion-First** (*What is it → Who for → Workflow pain → Mechanism → Proof*) + Plain-Facts Spec Block. *Never force a consumer StoryBrand hero's journey onto technical evaluators.*
   - **Consumer / D2C / SMB / Services** → **StoryBrand + Heaven-vs-Hell Mapping** (Functional/Emotional/Social) + **JTBD Four Forces**.
   - **Executive Sales Deck / Keynote / Category Shift** → **Andy Raskin 5-Act Strategic Narrative** (Macro Shift → Winners & Losers → Promised Land [customer future state, NEVER product] → Magic Gifts → Proof).
2. **Apply Transformation & Success-Frame Checks:**
   - **Stewart Butterfield Transformation:** Elevate from *"selling saddles"* to *"selling horseback riding"* (*Who do we want customers to become?*).
   - **Success-Frame Filter:** Where strategy targets capable growth buyers, frame hooks around current strength + gap to benchmark — not desperation/brokenness.
3. **Build the <1-Page Messaging House (`brand/messaging.md`):**
   - Core Positioning Summary + Brand Promise (`"When you choose us, you can count on X because Y"`)
   - **3–4 Value Pillars:** `Claim → Mechanism/How → Proof ID (facts.csv)`
   - **Plain-Facts Spec Block** (quotable parameters, pricing, limits)
   - **1-CEP-per-Execution Matrix** (map each priority CEP to its own focused headline/ad)
   - **Boilerplates:** `10-word` | `25-word` | `50-word` | `100-word`
4. **Build 3-Type Proof Library (`brand/proof-library.md`):**
   - **Process Proof** (how you deliver / verifiable ritual)
   - **Outcome Proof** (measured results with `facts.csv` clearance)
   - **Transparency Proof** (honest limits, pricing, open benchmarks)
   - Ship compact **site-ready (~10 lines)** vs. deeper **sales-backup** entries.
5. **Draft Requested Channel Assets** using `references/channels/`:
   - `website-homepage.md` | `sales-deck-narrative.md` | `email-sequences.md` | `case-studies-and-proof.md` | `objections-and-crisis.md`.
6. **Run `brand-unslop`** on every customer-facing draft.

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "Let's use StoryBrand for this developer database homepage." | Technical evaluators bounce when cute hero metaphors hide what the product actually is. | Use FletchPMM Champion-First literal clarity + specs. |
| "I'll write a clever mystery tagline above the fold." | Mystery fails the 5-Second Clarity Rule (`T6`). | Put literal category, audience, and pain/value in the hero. |
| "One ad can mention all 4 use cases to reach more buyers." | Dilutes recall (`T8`). | Split into 1 CEP per execution. |

## 6. Dual-Format Output Contract
- `brand/messaging.md` (<1-page Messaging House + specs + boilerplates)
- `brand/proof-library.md` (Process/Outcome/Transparency proof)
- Optional `brand/narrative-deck.md` and channel drafts

## 7. Verification Gate
```bash
python3 skills/brand-os/scripts/brand_lint.py brand/messaging.md \
  --lexicon brand/lexicon.yaml --voice brand/voice.yaml
python3 skills/brand-os/scripts/validate_brand_pack.py brand/
```
Confirm exit `0` and verify every number verbatim against `brand/facts.csv`.

## 8. Board Update & Handoff
Update `brand/brand-board.md` and hand off to `/brand-dogfood-review`.
