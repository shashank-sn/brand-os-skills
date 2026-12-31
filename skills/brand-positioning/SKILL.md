---
name: brand-positioning
description: Builds sequential, evidence-backed brand positioning, anti-positioning, battlecards, and a validated brand/positioning.yaml policy pack.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Positioning — Sequential Engine & Policy Compiler

Synthesizes Ries & Trout (1972), April Dunford (2021), Stewart Butterfield (2013/14), Taeuscher & Lounsbury (Berkeley CMR 2026), Clayton Christensen (2006), Jenni Romaniuk (2022), Andy Raskin (2016), and Arielle Jackson (2026) into **one strict sequential process** that compiles both human strategy and machine-readable `brand/positioning.yaml`.

## 1. Scope & Hard Boundary
- **Owns:** `brand/positioning.md`, `brand/positioning.yaml` (`schemaVersion: "1"`), and `brand/battlecards.md`.
- **Does not own:** Writing full channel copy (`/brand-messaging`), voice profiles (`/brand-voice`), or visual tokens (`/brand-visual-identity`).
- **Two Modes:** **Full Sequential Build (default)** | **25-Min Rapid Sprint** (see `references/rapid-sprint-prompts.md`).

## 2. Evidence & Epistemic Rules
- Never fill in a mad-lib positioning statement before completing Steps 1–4.
- Unverified founder guesses (`"probably 10x faster"`) go into `claims` as `status: review_required` (never `approved`) and are tagged `[PROOF REQUIRED]`.
- Never carry expired sources (`expiresAt` past today) into `approved` claims.

## 3. Intake / Stop-and-Ask Gate
Read `brand/brand.yaml`, `brand/icp-jtbd.md`, `brand/strategy.md`, `brand/facts.csv`, and `brand/audit-report.md` if present.
Call `brand-grill` for missing upstream inputs only: (1) happiest customers & jobs, (2) what buyers actually use if you didn't exist (incl. spreadsheets/inertia), (3) provable capabilities, (4) who you refuse to serve.

## 4. Sequential 9-Step Workflow
> STOP. Read `references/optimal-distinctiveness-and-ladder.md` and `references/13-traps-and-7-failures.md` before locking Category (Step 5) or Distinctiveness (Step 6).

1. **True Competitive Alternatives:** List direct rivals **plus** status quo (Excel, interns, agencies, doing nothing). Ban phantom competitors.
2. **Table Stakes vs. Order Winners & 6 Differentiation Categories:** Separate features buyers expect (*Table Stakes*; flag if ≥80%!) from reasons they pick you (*Order Winners*). Score across 6 real categories (*Methodology, Positioning, Business Model, Proof/Credentials, Belief/Philosophy, Experience*) + 5-Question Stress Test (*True, Provable, Valuable, Defensible, Clear*) + Margin Defense (Premium / Velocity / Expansion / Retention).
3. **Differentiated Value & 4 Value Buckets:** Run 2× *"So what?"* on each unique capability → map to *Functional, Emotional, Social, Aspirational* value.
4. **Best-Fit Customer Segment:** Lock the segment feeling the gap most acutely (with budget and Currency = `Freq × Deal Size`).
5. **Market Category & Competitive Frame:** Apply the **Ries Category Ladder** (Leader / #2 / Against / Own Unwanted Trait / Narrow Niche / Reframe Rival). **Default >90% to an Existing Category or Sub-Segment.** Run the **Fluflommer Detector** before considering category creation (require multi-year funding + *"What it is NOT"* anchor). Plot a 2×2 **Blue Ocean Perceptual Map** (4-Q White Space test).
6. **Optimal Distinctiveness Calibration (2×2):** Map `Market Heat × Quality-Signaling Resources` (Taeuscher & Lounsbury 2026) to set distinctiveness loudness: institutional legitimacy vs. sharp competitive contrast vs. challenger disruption.
7. **Dual-Front Living Positioning:** Explicitly articulate contrast against **both** (a) Status Quo AND (b) direct modern/AI rivals. Set a review cadence (every 3–6 months in fast-moving categories).
8. **Anti-Positioning & Exclusion Stack:** Pick mismatches (Price, Expectation, Values, Scale/Stage). Draft **Soft / Medium / Sharp** exclusions + 1-line declaration: `"Not for [X]. For [Y]."` Embed placement map (Homepage, Sales, Content, Onboarding, Pricing, Recruiting).
9. **Stress-Test & Compile Executable Pack:**
   - Pass **60-Second Test**, **Neumeier Onlyness**, **Swap Test**, **13 Positioning Traps**, and **7 Failure Patterns** (ban `"AI-powered"` as a position!).
   - Draft `brand/positioning.yaml` strictly conforming to `references/positioning-pack-schema.json` (`schemaVersion: "1"`). Keep factual statements requiring proof/expiry under `claims:` and permanent bans/policies (e.g., *"no invented logos"*, *"no superlatives"*) under `rules:` (never assign fake `expiresAt` dates to permanent bans).
   - Draft `brand/battlecards.md` (status quo + top 3 rivals + Kill-Shot discovery questions).

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "The founder wants a cool invented category name like 'Cognisphere Mesh'." | Unanchored invented nouns kill comprehension and force years of market education. | Flag Fluflommer risk; anchor in an existing searchable category first. |
| "Let's put 'AI-powered' in the headline so buyers know we're modern." | Shared underlying models make "AI-powered" zero-differentiation table stakes. | Ban `"AI-powered"` as the position; anchor on mechanism, POV, or trust boundary. |
| "We don't want to turn away any potential buyers." | Zero exclusions = invisible to best-fit buyers and high churn from wrong-fit deals. | Require Soft/Medium/Sharp anti-positioning before compiling `positioning.yaml`. |

## 6. Dual-Format Output Contract
- `brand/positioning.md` (Steps 1–9 narrative, perceptual map, Onlyness, anti-positioning stack, review cadence)
- `brand/positioning.yaml` (validated `schemaVersion: "1"` policy pack)
- `brand/battlecards.md` (rival & status-quo battlecards)

## 7. Verification Gate
```bash
python3 skills/brand-os/scripts/validate_brand_pack.py brand/
python3 skills/brand-os/scripts/brand_lint.py brand/positioning.md
```
Fix every `BLOCK` / `Red` finding and confirm exit `0`. Note any `stale_evidence` or `review_required` claims explicitly.

## 8. Board Update & Handoff
Update `brand/brand-board.md` (run Ripple Check if positioning changed) and recommend `/brand-messaging`, `/brand-voice`, and `/brand-visual-identity`.
