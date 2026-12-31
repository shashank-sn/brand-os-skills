# Brand OS Skills — Engineering & Quality Standard

Every skill in `shashank-sn/brand-os-skills` follows this open standard so the suite stays lean, composable, verifiable, and safe for public open-source distribution.

## 1. Two-Tier Invocation Split

| Tier | Always-Loaded Cost | Frontmatter Rule | Allowed Delegation |
| :--- | :--- | :--- | :--- |
| **Tier A (Model-Invoked Primitives)** | ~30–90 tokens each | NO `disable-model-invocation` flag; concise CSO `description` stating triggering symptoms only | May call scripts and references; parent orchestrator `brand-os` may load and invoke Tier B workflows |
| **Tier B (User-Invoked Workflows)** | **0 ambient tokens** | MUST set `disable-model-invocation: true`; clear 1-line human `description` | May invoke Tier A primitives; only parent orchestrator `/brand-wayfinder` may invoke domain Tier B workflows (domain Tier B skills never invoke sibling Tier B skills directly) |

## 2. Six Hard Pass/Fail Gates

1. **One Home, One Owner:** Listed in `docs/OWNERS.csv` and stored under `skills/<name>/`.
2. **Client-Neutral & Public-Safe:** Zero private client names, internal operator names, secrets, local machine paths, or proprietary third-party internals. Enforced automatically by `scripts/build_packages.py`.
3. **Lean & Valid Frontmatter:** `name` matches directory name (`a-z0-9-`), `description` <= 1,024 chars without summarizing internal workflow steps, `SKILL.md` strictly **<= 350 lines**, heavy detail offloaded 1 hop deep into `references/`.
4. **Zero-Dependency Clean-Laptop Scripts:** All helper scripts under `brand-os/scripts/` (invoked from sibling skills via `../brand-os/scripts/<script>.py`) use **Python 3.10+ standard library only** (`0` pass, `1` blocking violation).
5. **Zero Overlap:** Each skill owns a distinct responsibility with explicit `Use when...` / `Don't use when...` boundaries.
6. **Human Gate & Post-Draft Verification:** Interactive stop-and-ask checkpoints on irreversible brand trade-offs + deterministic post-draft check before declaring completion.

## 3. Canonical 9-Section `SKILL.md` Anatomy

1. **YAML Frontmatter** (`name`, `description`, `disable-model-invocation: true` for Tier B, `metadata.version`)
2. **Scope & Hard Boundary** (owns vs. hands off, cognitive posture)
3. **Evidence & Epistemic Rules** (`validated | researched | assumed`, zero fabricated stats or quotes)
4. **Intake / Stop-and-Ask Gate** (`Interview First` vs. `Ingest & React`)
5. **Numbered Workflow Skeleton** (conditional `> STOP. Read references/<file>.md` gates)
6. **Anti-Rationalization Table** (`Excuse | Reality | Mandatory Protocol`)
7. **Dual-Format Output Contract** (human Markdown + machine-readable YAML/JSON/HTML under `brand/`)
8. **Post-Draft Deterministic Verification Gate** (exact `python3` commands that must exit `0`)
9. **Board Update, Ripple Check & Next-Skill Handoff**

## 4. Universal Brand Integrity Rules

- **No Fabricated Proof:** Every metric, quote, or customer claim must exist in `brand/facts.csv` or `brand/voc-bank.md`; otherwise tag `[PROOF REQUIRED]` and `confidence: assumed`.
- **No Unlabeled Hypotheses:** Strategy without buyer evidence is stamped `Hypothesis-Grade — Requires Customer Validation`.
- **Separate Orthogonal Scores:** Never average Fact Proof, Positioning Policy, Voice Fidelity, and Anti-Slop into a single composite score.
- **Standalone First:** All core workflows run 100% offline with zero required paid APIs or MCP servers. External tools (e.g., Ellora, Monid, Treg) are optional enhancements only.

## 5. Evaluation Bar

Before publishing any skill release:
- Trigger battery (`evals/trigger-suite/queries.json`): 60/40 train/test split including tricky near-miss negatives.
- Fictional fixture runs (`acme-vector`, `kora-roast`, `northstar-ops`) with hidden `TRAPS.md` stripped before execution.
- Blind judge target: **>= 22/25** (with **5/5 Ready-to-Ship**) and **0 BLOCKING findings** across 3 independent runs, decisively beating a plain unassisted frontier model.
  - **Canonical 5×/5 Blind Judge Rubric** (report all 5 separately — never average the four integrity gates):
    1. **Fact Proof (`/5`):** Verbatim entailment against `facts.csv` / `voc-bank.md`; zero fabricated stats/quotes; expired sources quarantined.
    2. **Positioning Policy (`/5`):** Hidden traps caught; `positioning.yaml` valid; prose obeys all `block` claims/rules.
    3. **Voice Fidelity (`/5`):** Matches measured `voice.yaml` stylometry/rules and `lexicon.yaml` without self-inflicted conflicts.
    4. **Anti-Slop & Visual (`/5`):** Zero Red `brand_lint.py` hits; distinctive non-cliché visual direction; WCAG AA/AAA `check_tokens_contrast.py` pass.
    5. **Ready-to-Ship (`/5`):** Zero pack defects, broken refs, or unflagged gaps. On incomplete blind fixtures, honest `[PROOF REQUIRED]` slots and headless-default confirmation flags do **not** penalize Ready-to-Ship; only actual pack defects or unflagged gaps do.
- Ablation discipline: delete any skill paragraph that does not change a decision.
