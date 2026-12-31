# Strategy Board & Ripple Check Template

## `brand/brand-board.md`
```markdown
# Brand Strategy Board — <Company Name>

> **Mode:** greenfield | brownfield | **Model:** <model> | **Stage:** <stage>
> **Last Updated:** YYYY-MM-DD | **Overall Confidence:** assumed | researched | validated

## Decisions So Far (Index Only — Never Duplicate Full Docs)
| Area | 1-Line Decision | File Link | Confidence | Status |
| :--- | :--- | :--- | :--- | :--- |
| Audit | <score & #1 bottleneck> | `brand/audit-report.md` | researched | active |
| Foundation | <POV & core refusal> | `brand/strategy.md` | assumed | active |
| Positioning | <category & primary alternative> | `brand/positioning.yaml` | researched | active |

## Live Frontier (Pick 1 Workstream Per Session)
- [ ] **HITL** — `/brand-research`: Validate ICP triggers and top 3 alternatives
- [ ] **AFK** — Draft interview script from `brand/voc-bank.md` gaps

## Not Yet Specified (In-Scope Fog)
- Multi-product sub-brand naming (revisit after core wedge closes)

## Out of Scope (Closed)
- Paid billboard campaign (pre-PMF stage)
```

## Ripple Dependency Map
When an upstream row changes, mark the matching downstream artifacts `STALE — RIPPLE REQUIRED`:
- **Business Model / Pricing** → `strategy.md`, `icp-jtbd.md`, `positioning.yaml`, `messaging.md`, `battlecards.md`
- **ICP / Job** → `ceps.md`, `positioning.yaml`, `messaging.md`, `narrative-deck.md`, `voice.yaml` (if buyer shifts), `test-plan.md`
- **Competitive Alternative** → `positioning.yaml`, `battlecards.md`, `messaging.md`
- **POV / Refusals** → `positioning.md`, `voice-guide.md`, `visual-brief.md`, `anti-positioning`
- **Canonical Term** → `lexicon.yaml`, `BRAND-GLOSSARY.md`, all customer-facing copy
