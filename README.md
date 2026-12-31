# Brand OS Skills

**A complete, open-source agent skill suite for building a company brand from scratch or fixing an existing one.**

Positioning, research, messaging, brand voice, visual tokens, live audits, and governance — compiled into one dual-format `brand/` folder (human playbooks **and** machine-readable specs) with zero required SaaS lock-in and zero external Python dependencies.

```mermaid
flowchart TD
    Start["Any Company Request"] --> Hub["brand-os (Router)"]
    Hub --> WF["/brand-wayfinder<br/>Multi-Session Board + Ripple Check"]
    Hub --> S1["/brand-discover-audit<br/>Live Recon + /60 + /100 + BSI"]
    Hub --> S2["/brand-foundation<br/>Economics + POV + Naming + Architecture"]
    WF --> S1
    WF --> S2
    S1 --> S3["/brand-research<br/>JTBD + Trigger-First ICP + VoC + CEPs"]
    S2 --> S3
    S3 --> S4["/brand-positioning<br/>Sequential Build -> positioning.yaml"]
    S4 --> S5["/brand-messaging<br/>Buyer-Routed House + Channels"]
    S4 --> S6["/brand-voice<br/>Standalone Voice Profile -> voice.yaml"]
    S4 --> S7["/brand-visual-identity<br/>W3C tokens.json + DESIGN.md + specimen.html"]
    S5 --> S8["/brand-dogfood-review<br/>Black-Box Audit + 4-Gate Check + Tests"]
    S6 --> S8
    S7 --> S8
    S8 --> S9["/brand-gtm-governance<br/>90d Sprint + Launch + Health + Taste Loop"]
```

## Why This Suite Exists

Most brand prompts produce interchangeable corporate slop: fake customer personas, adjective-soup voice guides, ungrounded hex codes, and static PDFs nobody reads after week one. **Brand OS Skills** enforces five design laws:

1. **Two-Tier Context Efficiency:** Only 4 lightweight **Tier A** primitives stay loaded (~320 tokens). The 10 **Tier B** workflows set `disable-model-invocation: true` so they consume **0 ambient startup tokens**.
2. **Evidence Before Claims:** Every strategic claim carries `validated | researched | assumed`. Numbers and quotes trace to `brand/facts.csv` and `brand/voc-bank.md`.
3. **Adversarial Strategy, Never Sycophancy:** Built-in frontier interviewing (`brand-grill`), anti-positioning trade-offs, and hostile-prospect red-teaming push back on vague *"AI-powered for everyone"* claims.
4. **Dual-Format Output (`brand/`):** Human-readable strategy docs paired with machine-enforceable `positioning.yaml`, `voice.yaml`, `lexicon.yaml`, `writing-brief.json`, W3C `tokens.json`, and an interactive `specimen.html`.
5. **Deterministic Checks After Drafting:** 8 zero-dependency Python 3.10+ stdlib scripts validate schemas, lint prose, analyze voice samples, compute CEP scores, audit brand health, compile tokens, and verify WCAG 2.1 contrast.

## Quickstart ("I Want To...")

| Goal | Command / Skill |
| :--- | :--- |
| Not sure where to start | Ask any brand question (`brand-os` routes you) |
| Run a multi-session brand build or rebrand | `/brand-wayfinder` |
| Audit an existing site, deck, or brand debt | `/brand-discover-audit` |
| Lock economics, POV, brand architecture, or naming | `/brand-foundation` |
| Map JTBD, ICP triggers, VoC quotes, and CEPs | `/brand-research` |
| Position against status quo and rivals | `/brand-positioning` |
| Write a messaging house, homepage, deck, or emails | `/brand-messaging` |
| Build a simple, usable brand voice profile | `/brand-voice` |
| Audit clichés, define DBAs, and compile visual tokens | `/brand-visual-identity` |
| Red-team a live site, draft, or message test plan | `/brand-dogfood-review` |
| Roll out 90-day plans, launch, and quarterly reviews | `/brand-gtm-governance` |

## Install

### `skills.sh` / Agent Skills CLI
```bash
npx skills add shashank-sn/brand-os-skills
```

### Claude Code / Claude Cowork
```bash
/plugin marketplace add shashank-sn/brand-os-skills
/plugin install brand-os-skills
```

### Antigravity / Gemini CLI / OpenAI Codex
- **Antigravity / Gemini CLI:** Install via `gemini-extension.json` or copy `skills/*` into `.agents/skills/`.
- **OpenAI Codex:** Every skill includes `agents/openai.yaml` for native Codex discovery.
- **Individual archives:** Pre-built `dist/brand-os-skills.plugin` and `dist/skills/<name>.skill` ZIPs are produced by `python3 scripts/build_packages.py --verify --build`.

## Optional Integrations (100% Standalone Without Them)

Every skill works completely offline using bundled Python stdlib scripts. If you already use these tools, Brand OS notes clean optional handoffs:
- **Ellora** (`https://getellora.com`): Optional hosted tool for teams that want an easy way to build, store, and enforce a brand voice profile across drafts. *No account required* — `/brand-voice` ships a simple, standalone local voice workflow (`voice.yaml`, `voice-guide.md`, `lexicon.yaml`, `analyze_voice_samples.py`, and `brand_lint.py`).
- **Monid / Treg**: Optional external research and live-site extraction tools you can pair with `/brand-discover-audit` or `/brand-research` when pulling live brand data, reviews, or competitor pages.

## Complete 14-Skill Catalog

### Tier A — Model-Invoked Primitives
- **`brand-os`** — Hub router, business-model/stage matrix, shared schemas, and 8 stdlib Python scripts.
- **`brand-grill`** — Frontier decision-tree interviewer and hostile-prospect red-teamer.
- **`brand-unslop`** — Voice-preserving Edit/Detect prose guard with Portability Test and `eval.md`.
- **`brand-glossary`** — Canonical terminology and lexicon guardian (`brand/lexicon.yaml`).

### Tier B — User-Invoked Domain Workflows (`disable-model-invocation: true`)
- **`/brand-wayfinder`** — Fog-of-War multi-session planner, Strategy Board, and Ripple Check.
- **`/brand-discover-audit`** — Brownfield recon, Invisibility (`/60`), Foundation (`/100`), BSI, Motive Audit, Brand Debt.
- **`/brand-foundation`** — Unit economics, decision-forcing strategy, V/M/P, trade-off values, POV/refusals, architecture, naming.
- **`/brand-research`** — JTBD, Four Forces, trigger-first ICP, Mom Test scripts, VoC pain mining, 7 W's & 3 Cs CEPs.
- **`/brand-positioning`** — Sequential positioning synthesizing Ries & Trout, Dunford, Butterfield, Taeuscher & Lounsbury (2026), Christensen, Romaniuk, Raskin, and Jackson (2026) → compiles `brand/positioning.yaml`.
- **`/brand-messaging`** — Buyer-routed Messaging House (Champion-First for B2B/DevTools, StoryBrand/Heaven-Hell for Consumer/SMB, 5-Act Strategic Narrative for Decks), 3-type proof, channel playbooks.
- **`/brand-voice`** — Simple standalone brand voice system: X-never-Y principles, tone axes & roles, rhythm bars, Do/Don't contracts, sample analyzer.
- **`/brand-visual-identity`** — Category cliché audit, Distinctive Brand Assets, stylescapes, single-source compiler → W3C `tokens.json`, `DESIGN.md`, `specimen.html`, WCAG contrast gate.
- **`/brand-dogfood-review`** — Black-box cold-prospect site audit, 4-gate verification, 10 `HIGH` escalation triggers, blind critique, 5-sec/comprehension/24h message testing.
- **`/brand-gtm-governance`** — 90-day roadmap, journey friction, pricing positioning, launch plans, BSI + revenue + AI-search dashboard, quarterly health check, living taste log.

## Verify Locally

```bash
python3 -m unittest discover -s tests -v
python3 scripts/build_packages.py --verify --build
```

## Sources & Canonical Thinkers

Grounded in public practitioner literature: Al Ries & Jack Trout, April Dunford, Stewart Butterfield, Karl Taeuscher & Michael Lounsbury, Clayton Christensen & Scott Cook, Jenni Romaniuk & Byron Sharp (Ehrenberg-Bass / LinkedIn B2B Institute), Andy Raskin, Arielle Jackson (First Round Review), Marty Neumeier, Emily Kramer (MKT1), Anthony Pierri & Robert Kaminski (FletchPMM), Peep Laja (Wynter), Joanna Wiebe (Copyhackers), Donald Miller, Bob Moesta, Rob Fitzpatrick, Alexandra Watkins, David Aaker, Nielsen Norman Group, Mailchimp, Monzo, Shopify Polaris, W3C Design Tokens, and the `agentskills.io` standard.

## License

[MIT](./LICENSE) — Copyright (c) 2026 Shashank SN.
