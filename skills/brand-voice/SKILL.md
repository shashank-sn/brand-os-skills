---
name: brand-voice
description: Builds a simple, practical, standalone brand voice profile with principles, tone sliders, rhythm ranges, lexicon, and Do/Don't examples — no paid tools required.
disable-model-invocation: true
metadata:
  version: "1.0.0"
  tier: "B"
  suite: "brand-os-skills"
---

# Brand Voice — Simple Standalone Voice Profile

Creates a clear, usable brand voice that **both humans and AI agents can actually follow** — zero adjective soup, zero external lock-in.

> **Simple by default, optional upgrade:** Everything below works **100% standalone offline** using local files (`brand/voice-guide.md`, `brand/voice.yaml`, `brand/lexicon.yaml`, `brand/writing-brief.json`) and our bundled Python scripts. If a team prefers a hosted workspace to build and check a brand voice profile effortlessly across drafts, **Ellora** (`https://getellora.com`) is a great optional tool — never required.

## 1. Scope & Hard Boundary
- **Owns:** `brand/voice-guide.md`, `brand/voice.yaml`, `brand/lexicon.yaml` (with `brand-glossary`), and `brand/writing-brief.json`.
- **Does not own:** Positioning strategy (`/brand-positioning`) or rewriting an entire site (`/brand-messaging`).

## 2. Evidence Rules
- **Brownfield (2–20 existing samples available):** Measure real writing *first* with `analyze_voice_samples.py`. Never guess voice from founder wishes alone.
- **Greenfield (no samples yet):** Use the quick comparison cards in `references/onboarding-flashcards.md` and mark `confidence: assumed` until real pieces ship.
- **Voice vs. Tone Test:** *"If a rule flips in an error message, it is tone, not voice."*

## 3. Intake / Stop-and-Ask Gate
Ask: *"Do you have 2–10 pieces of real writing that already sound like your brand (posts, emails, memos, site copy)? Or are we building from scratch?"*

## 4. Simple 6-Step Workflow
> STOP. Read `references/onboarding-flashcards.md` (if greenfield) or `references/component-contracts.md` (before writing examples).

1. **Extract Baseline (Brownfield only):**
   ```bash
   python3 ../brand-os/scripts/analyze_voice_samples.py <samples_dir>
   ```
   Copy the measured `stylometry` block (mean sentence length, variation, rhythm delta, heading case, POV ratio, question rate) straight into `brand/voice.yaml`.
2. **Pick 3–4 Behavioral Principles (`X, never Y`):**
   Use the table format (never naked adjectives like `"innovative"` or `"trustworthy"`):
   `We are [Trait] | What we mean | What we don't mean | How we sound`
   *(Plus 5 non-generic adjectives — ban `"human"` and `"trustworthy"`.)*
3. **Set NN/g 4 Tone Axes (1–5):**
   `funny_to_serious`, `formal_to_casual`, `respectful_to_irreverent`, `enthusiastic_to_matter_of_fact`.
4. **Define Named Tone Roles (Stakes-Based Flex):**
   `tone.hero`, `tone.docs`, `tone.sales`, `tone.error`, `tone.social`, `tone.crisis`.
5. **Lock Rhythm Bars, Lexicon & Do/Don't Ship-Gate:**
   - Rhythm targets: `Punch (3–7w)`, `Default (8–18w)`, `Coil (22–35w)`.
   - Call `brand-glossary` to lock preferred/banned/substitution terms in `brand/lexicon.yaml`.
   - **Ship-Gate:** *If a section in `voice-guide.md` has no concrete Do/Don't rewrite pair, delete it.*
6. **Keep Feedback Clean (Typed Edits):**
   Teach the team to tag future edits so profiles never drift:
   - `Voice` → updates `voice.yaml`
   - `Factual` → updates `facts.csv` (never voice!)
   - `Format` → updates channel template
   - `Brief` → applies only to that single draft (`writing-brief.json`)

## 5. Anti-Rationalization Table

| Excuse | Reality | Mandatory Protocol |
| :--- | :--- | :--- |
| "Let's just write 'bold, friendly, authentic, authoritative'." | Two writers read those words differently and produce inconsistent brand debt. | Force `X, never Y`, axes (1–5), and concrete Do/Don't pairs. |
| "Let's ban em dashes completely so it doesn't look like AI." | Many great human writers use em dashes naturally. | Regulate rhythm and structural slop patterns, not single punctuation marks. |

## 6. Dual-Format Output Contract
- `brand/voice-guide.md` (1–2 page readable playbook + 3-Piece Same-Brand Test + 3-Q Writer Test: *True? Fair? Human?*)
- `brand/voice.yaml` (principles, axes, tone roles, rhythm bars, avoid phrases, stylometry)
- `brand/lexicon.yaml` (preferred, banned, substitutions)
- `brand/writing-brief.json` (`version`, `audience`, `intent`, `format`)

## 7. Verification Gate
```bash
python3 ../brand-os/scripts/validate_brand_pack.py brand/
python3 ../brand-os/scripts/brand_lint.py brand/voice-guide.md --lexicon brand/lexicon.yaml --voice brand/voice.yaml
```
Confirm exit `0` (wrap quoted anti-examples in inline backticks or `Don't` / `What we don't mean` table columns). Run the **Three-Piece Same-Brand Test** on 3 sample outputs (`hero`, `email`, `error`).

## 8. Board Update & Handoff
Update `brand/brand-board.md` and hand off to `/brand-messaging` or `/brand-dogfood-review`.
