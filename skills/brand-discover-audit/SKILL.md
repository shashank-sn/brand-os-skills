---
name: brand-discover-audit
description: Audits an existing company brand from live copy, decks, and assets — scoring invisibility, foundation, BSI, trust motives, framing, and brand debt.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Discover & Audit — Brownfield Recon & Diagnostic

**"Interview the live brand, not the founder."** Inspects what prospects actually see before proposing a single positioning or copy change. Works 100% offline on local exports, and optionally pairs with external tools like **Monid** or **Treg** if you want automated live-site scraping or market extraction.

## 1. Scope & Hard Boundary
- **Owns:** Brownfield discovery, ranked source-trust ingestion, Brand Debt & Tolerance Gap analysis, **Invisibility Audit (`/60`)**, **Foundation Audit (`/100`)**, **BSI**, **Trust Ladder Motive Audit**, and **Success-vs-Failure Framing** check.
- **Does not own:** Rewriting strategy or live copy. **Read-only on source files.**
- **Cognitive posture:** Forensic diagnostician. Honesty beats comfort.

## 2. Evidence & Epistemic Rules
- Cite exact files, line numbers, or URLs for every finding (wrap verbatim legacy banned phrases in inline backticks or `Exact Quote` / `Legacy` table columns so `brand_lint.py` does not flag forensic citations).
- Mark uninspected channels (`sales calls`, `onboarding`, `pricing`) explicitly as `Not verified`.
- Flag expired proof/case studies (`expiresAt` past today) as `stale_evidence` immediately — never treat them as approved assets.

## 3. Intake / Stop-and-Ask Gate
Ask for **either** (a) a local folder of exported website copy, HTML, decks, emails, and customer notes, **or** (b) URLs/excerpts pasted directly.
- *Optional:* If the user has **Monid** or **Treg** connected in their environment, note that they can optionally use them to fetch live site copy, styleguides, or competitor pages first; otherwise proceed with local files/pastes seamlessly.

## 4. Numbered Workflow
> STOP. Read `references/source-trust-hierarchy.md` and `references/audit-rubrics.md` before scoring.

1. **Ingest Live Assets:** Run `python3 ../brand-os/scripts/ingest_brand.py <dir> --out brand/ingested-inventory.json`.
2. **Rank Sources by Trust:** Official current docs > live website > active sales deck > public social/emails > old PDFs/drafts. Log contradictions between surfaces (**Brand Debt**) and between internal manifesto vs. shipped copy (**Tolerance Gap**).
3. **Run Quantitative Diagnostics:** Save scores to a temp JSON and run:
   ```bash
   python3 ../brand-os/scripts/brand_health_score.py <scores.json> --json
   ```
   Covers:
   - **Brand Invisibility Audit (`/60`):** Messaging (`/20`) + Visual (`/20`) + Strategy (`/20`).
   - **Brand Foundation Audit (`/100`):** Positioning Clarity (`/25`) + Messaging Consistency (`/25`) + Market Perception (`/25`) + Differentiation Defensibility (`/25`).
   - **Brand Strength Index (`BSI`, 0–10):** Fixed fix-first order `Clarity → Differentiation → Trust → Awareness → Preference`. Set any unmeasured dimension (e.g., `awareness` or `preference` without survey/CRM/NPS data) to `"unverified"` or `null` in `<scores.json>` — never guess numeric scores.
4. **Qualitative Reality Checks:**
   - **Success-Frame vs. Failure-Frame Check:** Does the front door attract capable buyers with a gap, or desperate low-budget fixer-uppers?
   - **Trust Ladder Motive Audit:** Rung 1 (Purchase/Competence) → Rung 2 (Return/Visible Sacrifice) → Rung 3 (Referral/Staked Reputation). Check wrong-customer rejection (`≥10%` signal), value-to-ask balance, and reputation stakes.
   - **AI-Readability Check (Plain Facts):** Are specs, pricing, limits, and audience stated plainly enough that both a busy human and an AI assistant can quote them accurately?
   - **Check 10 `HIGH` Escalation Triggers** (`../brand-os/references/escalation-triggers.md`).
5. **Bootstrap Starter Facts & VoC:** Seed `brand/facts.csv` (marking unverified/expired claims `assumed` or `pending` — **never** `approved`) and `brand/voc-bank.md` with verbatim excerpts found in inputs.

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "The founder told me their brand is clear, so I'll score Clarity 8/10." | Founders have the curse of knowledge; audit what a cold stranger reads. | Score strictly from observed surface copy and run the 5-Second Stranger Check. |
| "Those expired case-study PDFs look impressive, let's include them." | Stale/unrenewed proof is a compliance and trust liability (`stale_evidence`). | Quarantine expired sources in `facts.csv` with `clearance: pending`. |

## 6. Dual-Format Output Contract
- `brand/audit-report.md` (Executive Verdict, Scorecards, Brand Debt Table, Tolerance Gap, Framing Audit, Motive Audit, Stale Evidence, `Not verified` list, Score-Gated Action Plan)
- `brand/ingested-inventory.json`
- Starter `brand/facts.csv` & `brand/voc-bank.md`

## 7. Verification Gate
Run `python3 ../brand-os/scripts/validate_brand_pack.py brand/` AND `python3 ../brand-os/scripts/brand_lint.py <primary_homepage_copy>` to attach objective prose findings.

## 8. Board Update & Handoff
Route by score: `0–23` → `/brand-positioning` (Order Winners) | `24–35` → `/brand-positioning` (Blue Ocean) | `36–47` → `/brand-positioning` (Anti-Positioning) | `48–60` → `/brand-gtm-governance` (Quarterly Health Check). Flag severe missing ICP evidence → `/brand-research` first.
