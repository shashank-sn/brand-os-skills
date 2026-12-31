---
name: brand-dogfood-review
description: Read-only brand verification combining a black-box cold-prospect audit, 4-gate automated checks, 10 escalation triggers, blind critique, and message testing.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Dogfood & Review — Multi-Gate Verification

Verifies **real shipped outputs** before launch — never rubber-stamping prose with vibes. **Strictly read-only by default** (never modifies drafts unless explicitly asked).

## 1. Scope & Hard Boundary
- **Owns:** `brand/review-report.md`, `brand/dogfood-report.md`, and `brand/test-plan.md`.
- **Does not own:** Rewriting strategy or silently editing files during review.
- **Verdict options:** `Approve` | `Needs Revision` | `Block`.

## 2. Four Separate Gates (Never Average Into One Score)
1. **Gate 1 — Fact & Proof Integrity:** Run a **verbatim entailment check** on every number, logo, quote, and comparison against `brand/facts.csv` and `brand/voc-bank.md` — verify the cited fact proves the exact verb, qualifier, and scope (never stretch an alternatives list into a benchmark comparison, a single-ingredient exclusion into a full-ingredient claim, or one confidential client note into a general claim). Flag unverified or expired (`stale_evidence`) claims.
2. **Gate 2 — Positioning Policy Check:** Check draft/page against `brand/positioning.yaml` rules (`missing_message`, `contradiction`, `unsupported_claim`, `stale_evidence`, `required_disclosure`, `campaign_drift`, `positioning_opportunity`).
3. **Gate 3 — Voice, Lexicon & Anti-Slop Check:** Run `brand_lint.py` (separate sections for Scaffolding, AI-Slop, Vagueness, Lexicon Drift, and Rhythm/Voice Drift).
4. **Gate 4 — 10 `HIGH` Escalation Triggers (`../brand-os/references/escalation-triggers.md`):** Any hit (`T1..T10`) immediately forces `Block`.

## 3. Workflow
> STOP. Read `references/review-verdict-format.md` and (when testing with real buyers) `references/messaging-testing-protocol.md`.

1. **Run Automated Gates:**
   ```bash
   python3 ../brand-os/scripts/validate_brand_pack.py brand/
   python3 ../brand-os/scripts/brand_lint.py <target_file> \
     --lexicon brand/lexicon.yaml --voice brand/voice.yaml \
     --positioning brand/positioning.yaml
   ```
   *(If reviewing visual tokens, also run `check_tokens_contrast.py brand/tokens.json`.)*
2. **Black-Box Cold-Prospect Dogfood Pass:** Read the live site/export/funnel **as a skeptical stranger** who has never read internal docs. Append findings incrementally (`Surface | Exact Quote | Confusion/Friction | Severity | Repro`). Depth beats volume: 5 evidenced blockers beat 20 vague opinions.
3. **Fresh-Eyes Blind Critique:** Spawn a fresh subagent (if available) with **only** the target draft, ICP summary, and 10 Escalation Triggers — ask it to hunt for Swap Test, Clarity, and Tone-Drift failures.
4. **Assemble Pre-Launch Message Test Plan** (`references/messaging-testing-protocol.md`): 5-Second Clarity (`/7`), Comprehension Audit (`/16`), 24-Hour Recall (`/10`), and 4-Priority A/B Hierarchy.
5. **Emit Clean Verdict** (`Approve` / `Needs Revision` / `Block`) with concrete `Before → After` fixes and an explicit `Not verified` list.

## 4. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "Overall it's strong so I'll give it an 8.5/10 and approve despite one unverified stat." | Averaging hides compliance and trust failures (`T4`). | Never average orthogonal gates. One `Block` trigger = `Block` verdict. |
| "I'll quietly fix the draft myself while reviewing." | Unrequested edits blur accountability. | Keep review read-only; present Before/After fixes for user approval. |

## 5. Dual-Format Output Contract
- `brand/review-report.md` (4-gate scorecard, escalation table, Before/After fixes, `Not verified`, Verdict)
- `brand/dogfood-report.md` (if live site/funnel inspected)
- `brand/test-plan.md` (scored human message-testing kit)

## 6. Verification Gate
Confirm all invoked scripts actually ran and report their exact exit statuses (`0` / `1`).

## 7. Handoff
If `Approve` → `/brand-gtm-governance`. If `Block` / `Needs Revision` → route fixes to the exact owning skill (`/brand-positioning`, `/brand-messaging`, `/brand-voice`, or `/brand-visual-identity`).
