---
name: brand-gtm-governance
description: Turns brand strategy into a 90-day rollout, journey friction fixes, pricing/launch plans, BSI + revenue + AI-search dashboards, quarterly health checks, and taste updates.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand GTM, Governance & Living Taste Loop

Prevents brand strategy from dying in a drawer. Connects strategy to a **90-day execution plan, measurable revenue & visibility metrics, quarterly evolution triggers, and a living taste log**.

## 1. Scope & Hard Boundary
- **Owns:** `brand/roadmap-90d.md`, `brand/launch-plan.md`, `brand/health-dashboard.md`, `brand/brand-taste.md`, and `brand/debrief-log.md`.
- **Does not own:** Publishing ads, deploying site changes, or sending emails without explicit user approval.

## 2. Evidence Rules
- **Strict Check vs. Aim Separation:** Every dashboard metric carries `Kind: Check` (directly controlled by the team, e.g., consistent copy, contrast pass, published specs) or `Kind: Aim` (third-party controlled, e.g., AI-search citations, branded search, win rate — never blame the team for third-party variance!).
- **90-Day Revenue Rule:** Track whether positioning moves business metrics (Conversion, Deal Size, Sales Cycle, CAC, Win Rate, LTV/Retention); if zero movement after 90 days of clean execution, diagnose and iterate.

## 3. Intake / Stop-and-Ask Gate
Read `brand/brand.yaml`, `brand/brand-board.md`, `brand/positioning.yaml`, and `brand/review-report.md` if present. Ask whether the user wants: **90-Day Rollout**, **Launch Plan**, **Health Dashboard**, or **Quarterly Check / Debrief**.

## 4. Numbered Workflow
> STOP. Read the matching reference file (`launch-and-acquisition-playbooks.md`, `revenue-and-quarterly-health.md`, or `taste-evolution-loop.md`) before generating that artifact.

1. **90-Day Implementation Sprint (`brand/roadmap-90d.md`):**
   - **First 10 Things to Brand** (and 90 low-ROI distractions to ignore).
   - **Traffic-Light Touchpoint Audit** (Green/Yellow/Red across site, sales, email, product, support).
   - **Impact × Effort Matrix** + Start/Stop/Continue + **5-Question Brand Decision Filter**.
   - **30-Min Team Onboarding Script** (so every writer/rep passes the brand filter on day 1).
2. **Customer Journey Friction Audit:**
   Inspect 6 friction dimensions (*Cognitive load, Trust barriers, Info gaps, Process complexity, Emotional hesitations, Alternatives*) + the **"Hangry First-Time User"** bar (zero petty onboarding irritations).
3. **Pricing Positioning & Launch Plan (`brand/launch-plan.md`):**
   Stage-adjusted Binet & Field brand/activation split + 12-week 4-phase launch OR 60-day acquisition sprint.
4. **Brand ROI & Health Dashboard (`brand/health-dashboard.md`):**
   - Human Revenue Metrics (`CAC, Sales Cycle, Win Rate, Conversion, Deal Size, LTV/Retention, Referrals`)
   - BSI (`brand_health_score.py`)
   - AI-Search Visibility Checks (named-first checks across assistants, plain-facts completeness, earned-media mentions)
   - Strict **7-column Check vs. Aim** table (`What | Where Read | Baseline+Date | Target | When | Owner Role | Kind`)
5. **Quarterly Health Check & False Triggers:**
   Evaluate Mandatory vs. Optional vs. **False Triggers** (*"leadership is bored"* = HOLD DBAs!). Trigger a `brand-wayfinder` Ripple Check only on Mandatory shifts.
6. **Living Taste Loop (`brand/brand-taste.md` + `brand/debrief-log.md`):**
   Log recurring real-world edits with `confidence` (0–1), `corroboration`, and `evidence`. Only promote preferences into `brand/brand-taste.md` when backed by `>= 2` real decisions or `>= 0.9` corroboration. Run a brief **Decision Autopsy** (stated rationale vs. actual evidence) after major launches.

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "Leadership is tired of our tagline and color — let's rebrand!" | False Trigger: team sees the brand 100x more than buyers do. | Score real buyer recall/conversion before changing working DBAs. |
| "Let's promise #1 rankings in AI assistants as a team KPI." | Third-party AI outputs are non-deterministic (`Aim`, not `Check`). | Mark owned actions as `Check` and external visibility as `Aim`. |

## 6. Dual-Format Output Contract
- `brand/roadmap-90d.md`, `brand/launch-plan.md`, `brand/health-dashboard.md`, `brand/brand-taste.md`, `brand/debrief-log.md`.

## 7. Verification Gate
Run `python3 skills/brand-os/scripts/validate_brand_pack.py brand/` (and `brand_health_score.py` if scores JSON exists). Confirm exit `0`.

## 8. Board Update & Handoff
Log quarterly verdict (`Hold | Sharpen | Pivot`) on `brand/brand-board.md` and `brand/decision-log.md`.
