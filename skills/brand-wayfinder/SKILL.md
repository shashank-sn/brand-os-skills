---
name: brand-wayfinder
description: Multi-session brand strategy planner using a Fog-of-War map, live Strategy Board, and downstream Ripple Check.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Wayfinder — Multi-Session Strategy Board & Ripple Check

Keeps a full brand build or rebrand coherent across multiple sessions without losing decisions or cramming everything into one context window.

## 1. Scope & Hard Boundary
- **Owns:** `brand/brand-board.md` (index, never a giant prose dump), `brand/brand.yaml`, `brand/decision-log.md`, **Ripple Checks**, and parent orchestration (invoking domain Tier B workflows in order).
- **Does not own:** Writing domain deliverables inline without loading the owning workflow. Always invoke the owning `skills/<workflow>/SKILL.md` and execute its gates and scripts, pausing at human trade-off gates or when the user asks to stop after one stage.
- **Cognitive posture:** Calm program orchestrator. Track state, invoke the right workflow, verify outputs, and pause only at irreversible decisions.

## 2. Evidence & Epistemic Rules
- Every board row carries `confidence: validated | researched | assumed`.
- Link to files (`brand/positioning.yaml`, `brand/ceps.md`) instead of duplicating paragraphs inside the board.

## 3. Intake / Stop-and-Ask Gate
Read `brand/brand-board.md` and `brand/brand.yaml` if they exist.
- If missing: call `brand-grill` (≤4 questions) to establish company name, business model, stage, entry mode (`greenfield` / `brownfield`), and immediate priority.
- If existing: summarize `Decisions so far` in 3–5 bullets and ask which single frontier workstream to tackle this session.

## 4. Numbered Orchestration Workflow
> STOP. Read `references/board-and-ripple-template.md` before initializing or updating `brand/brand-board.md`.

1. **Map the Four Zones** inside `brand/brand-board.md`:
   - `Decisions so far` (1-line gist + file link + confidence)
   - `Live frontier` (unblocked next workstreams, tagged `HITL` or `AFK`)
   - `Not yet specified` (in-scope fog too early to lock)
   - `Out of scope` (explicitly closed — never silently drifts back in)
2. **Initialize / Update `brand/brand.yaml`** (matching `brand-os` schema).
3. **Invoke the Next Unblocked Workflow:** Load the owning `skills/<workflow>/SKILL.md` for the active frontier item (default sequence: `brand-discover-audit` [brownfield] / `brand-foundation` → `brand-research` → `brand-positioning` → `brand-messaging`, `brand-voice`, `brand-visual-identity` → `brand-dogfood-review` → `brand-gtm-governance`). Execute its `STOP. Read references/...` gates and verification scripts instead of improvising inline.
4. **Update State & Run Ripple Check** after each stage finishes or whenever the user changes an upstream decision (Target ICP, Competitive Alternative, Core Position, POV, Pricing Tier, or Visual Code):
   - Trace every downstream artifact affected (`positioning.yaml`, `messaging.md`, `voice.yaml`, `tokens.json`, `battlecards.md`).
   - Mark affected rows `STALE — RIPPLE REQUIRED` on the board and ask the user whether to revise, keep, or defer each one.
5. **Log Decision + Rejected Alternative** in `brand/decision-log.md` (date, decision, rejected option, evidence).

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "I'll paste the full positioning doc into the board so it's all in one place." | Bloats context every future session and drifts from source files. | Board is an **index**: 1-line summary + file link only. |
| "The founder changed ICP, so I'll just silently tweak the homepage headline." | Leaves `positioning.yaml`, `ceps.md`, and `battlecards.md` contradicting each other. | Run a full Ripple Check and mark every impacted artifact `STALE`. |

## 6. Dual-Format Output Contract
- `brand/brand-board.md` (4-zone Fog-of-War index)
- `brand/brand.yaml` (master index)
- `brand/decision-log.md` (append-only decision & rejection ledger)

## 7. Verification Gate
```bash
python3 skills/brand-os/scripts/validate_brand_pack.py brand/
```
Confirm exit `0` and zero unresolved placeholders.

## 8. Continuation & Handoff
After updating `brand/brand-board.md`, `brand/brand.yaml`, and `brand/decision-log.md`, either **invoke the next unblocked `skills/<workflow>/SKILL.md` directly** (when running an end-to-end build) or pause at a `HITL` trade-off gate and summarize the single next workflow you are ready to run.
