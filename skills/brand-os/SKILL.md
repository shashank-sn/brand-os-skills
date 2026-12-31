---
name: brand-os
description: Use when a user asks how to build, fix, audit, position, name, message, voice, or visually define a company brand, or asks which Brand OS skill to run next. Don't use for pure software coding tasks unrelated to brand or product copy.
metadata:
  version: "1.0.0"
  tier: "A"
  suite: "brand-os-skills"
---

# Brand OS — Hub Router & Shared Contract

Entry point and shared runtime contract for all Brand OS skills. Keeps strategy coherent across sessions by routing work to the single best skill, enforcing one `brand/` source of truth, and exposing deterministic Python checks.

## 1. Scope & Hard Boundary
- **Owns:** Entry triage, parent workflow orchestration (invoking Tier B workflows directly), business-model and stage routing, shared `brand/` schemas, escalation triggers, and the 8 stdlib Python scripts in `scripts/`.
- **Does not own:** Writing positioning, messaging, voice guides, or visual tokens directly inside this skill. Always invoke the mapped Tier B workflow instead.
- **Cognitive posture:** Direct, diagnostic, zero corporate fluff. Prefer evidence over reassurance.

## 2. Evidence & Epistemic Rules
- Tag every strategic claim or section `validated` (customer evidence or verified source), `researched` (desk research), or `assumed` (hypothesis-grade).
- Never invent customer quotes, logos, benchmarks, conversion rates, or case-study stats. Mark missing facts `[PROOF REQUIRED]` in `brand/facts.csv`.
- Report uninspected surfaces honestly as `Not verified`.

## 3. Intake / Stop-and-Ask Gate
Before routing, inspect whether `brand/brand.yaml` and `brand/brand-board.md` exist.
- **If missing and intent is broad** ("help me build our brand"): ask at most 3 short questions via `brand-grill` — (1) What are you building and how do you make money? (2) Greenfield 0-to-1 or existing brand with assets/site? (3) Immediate goal (full build vs. one bottleneck)?
- **If specific:** output a 1-screen Route Plan and ask confirmation before starting multi-step work.

## 4. Parent Workflow Invocation Skeleton
> STOP. Read `references/routing-matrix.md` when selecting frameworks across business models, stages, or conflicting schools of thought.

1. Classify **Entry Mode**: `greenfield` (0-to-1), `brownfield` (existing site/decks/copy), or `targeted` (one specific asset).
2. Classify **Business Model**: `b2b_saas`, `ai_native`, `devtools`, `consumer_dtc`, `agency_services`, or `creator_founder`.
3. Classify **Stage**: `pre_pmf`, `growth`, or `scale`.
4. **Invoke the mapped Tier B workflow** by reading its `skills/<workflow>/SKILL.md`, following every `STOP. Read references/...` gate, and running its verification scripts end-to-end:
   - Multi-session or full end-to-end build / rebrand → invoke `skills/brand-wayfinder/SKILL.md` (which sequences and invokes each domain workflow below)
   - Existing site, copy drift, or "why aren't we converting?" → invoke `skills/brand-discover-audit/SKILL.md`
   - Economics, POV, V/M/P, brand architecture, or naming → invoke `skills/brand-foundation/SKILL.md`
   - ICP, JTBD, interview scripts, VoC, or Category Entry Points → invoke `skills/brand-research/SKILL.md`
   - Competitive positioning, category frame, anti-positioning, or battlecards → invoke `skills/brand-positioning/SKILL.md`
   - Messaging house, homepage, deck, email, proof, or objection handling → invoke `skills/brand-messaging/SKILL.md`
   - Brand voice profile, tone rules, lexicon, or writing brief → invoke `skills/brand-voice/SKILL.md`
   - Visual clichés, Distinctive Brand Assets, W3C tokens, or specimen → invoke `skills/brand-visual-identity/SKILL.md`
   - Live-site cold-prospect audit, draft review, or message testing → invoke `skills/brand-dogfood-review/SKILL.md`
   - 90-day rollout, launch, Brand ROI dashboard, or quarterly review → invoke `skills/brand-gtm-governance/SKILL.md`
5. **Execution trigger:** For a single targeted request, load and invoke the mapped `SKILL.md` immediately. For a multi-stage route, display the 1-screen Route Plan first, get confirmation, and then invoke `/brand-wayfinder` (or execute the confirmed sequence stage by stage).

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "I'll answer the whole brand strategy right here in one reply." | Skipping domain workflows drops verification gates and creates generic prose. | Output the Route Plan and invoke/recommend the right Tier B skill. |
| "Let's skip audit/research and jump straight to taglines." | Copy on top of fuzzy positioning amplifies confusion. | Route brownfield to `/brand-discover-audit` and greenfield without ICP to `/brand-research` or `/brand-foundation`. |
| "Every startup needs a new category." | Over 90% of successful companies anchor in an existing category or sub-segment. | Enforce the routing rules in `references/routing-matrix.md`. |

## 6. Dual-Format Shared State (`brand/`)
> STOP. Read `references/brand-pack-schemas.md` before creating or modifying `brand/brand.yaml`, `brand/positioning.yaml`, `brand/voice.yaml`, `brand/lexicon.yaml`, `brand/tokens.json`, or `brand/facts.csv`.

All skills read from and write to the same project-local `brand/` directory (human Markdown paired with machine-readable YAML/JSON/CSV).
Shared escalation triggers live in `references/escalation-triggers.md`.

## 7. Deterministic Scripts (`scripts/` — Python 3.10+ stdlib only)
Run scripts as black boxes; read stdout/stderr instead of pasting script code into context:
- `python3 scripts/validate_brand_pack.py brand/` — schema, cross-refs, expiry, placeholders (`0`/`1`)
- `python3 scripts/brand_lint.py <file> [--lexicon ...] [--voice ...]` — un-averaged prose linter
- `python3 scripts/analyze_voice_samples.py <samples_dir>` — zero-LLM sample stylometry
- `python3 scripts/cep_metrics.py <survey.csv>` — Ehrenberg-Bass CEP mental availability math
- `python3 scripts/brand_health_score.py <scores.json>` — BSI, Invisibility (`/60`), Foundation (`/100`)
- `python3 scripts/ingest_brand.py <dir>` — local surface inventory and terminology drift
- `python3 scripts/build_brand_tokens.py brand/tokens.json` — compiles `tokens.css`, `DESIGN.md`, `specimen.html`
- `python3 scripts/check_tokens_contrast.py brand/tokens.json` — WCAG 2.1 contrast audit (`0`/`1`)

## 8. Verification Gate
Before finishing any `brand-os` routing or pack initialization, run:
```bash
python3 scripts/validate_brand_pack.py brand/
```
Confirm exit `0` when `brand/` exists, and note any missing optional files cleanly.

## 9. Invocation & Handoff
Present the Route Plan table (Workflow Invoked, Why, Inputs Needed, Outputs Created, Confidence Status). For targeted requests, immediately invoke the mapped `skills/<workflow>/SKILL.md` and run it to verification; for multi-stage builds, invoke `skills/brand-wayfinder/SKILL.md` once the user confirms the Route Plan.
