---
name: brand-research
description: Maps Jobs-to-be-Done, Four Forces, trigger-first ICPs, verbatim VoC pain banks, Mom Test interview scripts, and Romaniuk Category Entry Points (CEPs).
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Research — JTBD, Trigger-First ICP & Category Entry Points

Operationalizes the **70% Research Rule**: most strategic ROI comes from understanding *why* buyers act, *what* they use instead, and *which* buying moments trigger brand recall — never fictional demographic avatars.

## 1. Scope & Hard Boundary
- **Owns:** `brand/icp-jtbd.md`, `brand/voc-bank.md`, and `brand/ceps.md`.
- **Does not own:** Writing positioning policy (`/brand-positioning`) or final ad copy (`/brand-messaging`).

## 2. Evidence Rules
- **Ban fictional personas** (*"Marketing Mary, 34, loves oat lattes"*). Define buyers by **Job + Buying Trigger + Revenue/Scale Filter**.
- Without real customer interviews, reviews, or survey data, stamp every file **`Hypothesis-Grade — Requires Customer Validation`** (`confidence: assumed`) and emit a Mom Test validation script.
- Mark cross-category substitutes explicitly (e.g., for cold-brew: iced cafe drinks, instant coffee, energy drinks, Nespresso, making nothing).

## 3. Intake / Stop-and-Ask Gate
Read `brand/brand.yaml`, `brand/strategy.md`, and any raw customer transcripts, reviews, Reddit excerpts, or survey CSVs.
If no raw voice-of-customer data is provided, call `brand-grill` (≤4 Qs) to gather current hypotheses, then immediately tag them `assumed` and generate interview questions.

## 4. Numbered Workflow
> STOP. Read `references/cep-7ws-3cs-guide.md`, `references/interview-scripts-mom-test.md`, or `references/voc-pain-mining.md` as each step runs.

1. **Jobs-to-be-Done (Christensen, Cook & Hall 2006) + Four Forces (Moesta):**
   - Functional job + Emotional job + Social job.
   - Map *Push* (current pain) + *Pull* (desired progress) vs. *Habit* (inertia) + *Anxiety* (switching risk).
   - List **true cross-category substitutes** (*"Last time you had this job and didn't buy us, what did you use?"*). Never average two conflicting jobs.
2. **Trigger-First ICP & Explicit Not-For:**
   - **Buying Trigger** (the exact event moving a buyer from passive to active)
   - **Stage / Revenue Filter** (who has budget & urgency)
   - **2–4 High-Density Segments** + **Explicit "Who This Is Not For"**
3. **VoC Pain Mining (`brand/voc-bank.md`):**
   - Capture **verbatim** customer phrasing across 4 lenses: *Language patterns, Emotional triggers, Hidden motivations, Proof needs*.
   - Rank pains by `Frequency × Emotional Intensity` (when `n = 0` real interviews exist, leave numeric score cells **`Pending`**).
   - Run the **Surprising Insight Check**: finish *"We discovered buyers don't actually want [X], they want [Y]."* If blank, you ran confirmation, not research.
4. **Category Entry Points — 7 W's × 3 C's (Romaniuk / Ehrenberg-Bass):**
   - Generate candidate buying moments across the **7 W's** (`When, Where, While, With What, Why, hoW feeling, With/For Whom`).
   - Filter with the **3 C's** (*Credibility, Competitiveness, Commonality/Currency*).
   - If a survey CSV is available, run:
     ```bash
     python3 skills/brand-os/scripts/cep_metrics.py <survey.csv>
     ```
   - Lock **5–8 Priority CEPs** and enforce **strictly 1 CEP per creative execution**.
5. **Attach Validation Instrument:** Append 12 Mom-Test-compliant questions (Current Customers, Lost Deals, Non-Customers) whenever confidence < `validated`.

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "I'll invent realistic-sounding customer quotes to illustrate the persona." | Fabricated quotes corrupt copy and deceive downstream teams. | Leave quote slots `[INTERVIEW QUOTE NEEDED]` unless verbatim text exists. |
| "Our competitors are only the 2 startups that look just like us." | Buyers solve the job across categories (cafes, Excel, interns, doing nothing). | Force cross-category JTBD substitutes in Step 1. |
| "Let's cram all 4 CEPs into one launch ad for efficiency." | Multi-CEP ads dilute memory links (`T8` Escalation Trigger). | Split into 1-CEP-per-execution briefs. |

## 6. Dual-Format Output Contract
- `brand/icp-jtbd.md` (JTBD, Four Forces, Substitutes, Trigger-First ICP, Not-For, Interview Script)
- `brand/voc-bank.md` (verbatim quotes + ranked pains + Surprising Insight)
- `brand/ceps.md` (5–8 Priority CEPs + 1-CEP execution map + script output if CSV supplied)

## 7. Verification Gate
```bash
python3 skills/brand-os/scripts/validate_brand_pack.py brand/
```
And confirm `cep_metrics.py` exits `0` whenever a survey CSV exists.

## 8. Board Update & Handoff
Update `brand/brand-board.md` and hand off to `/brand-positioning`.
