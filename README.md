# Brand OS Skills

Open-source agent skills that turn brand work into one usable `brand/` folder. Strategy, positioning, messaging, voice, visual tokens, and audits live in plain files you can actually reuse.

Most brand prompts give you generic taglines, fake personas, and adjective-soup voice guides. These skills force evidence first, call out weak claims, and pair every human strategy doc with machine-readable YAML, JSON, CSV, or HTML checked by 8 stdlib Python scripts.

## Workflow

Two parent skills (`brand-os` and `/brand-wayfinder`) route and invoke the domain workflows directly. You ask once, and they load the right skill file, run the gates, and verify the output.

```mermaid
flowchart TD
    Start["Brand request"] --> Hub["brand-os (Parent Router)"]
    Hub --> WF["/brand-wayfinder (Parent Orchestrator)"]
    Hub --> S1["/brand-discover-audit"]
    WF --> S1
    WF --> S2["/brand-foundation"]
    S1 --> S3["/brand-research"]
    S2 --> S3
    S3 --> S4["/brand-positioning"]
    S4 --> S5["/brand-messaging"]
    S4 --> S6["/brand-voice"]
    S4 --> S7["/brand-visual-identity"]
    S5 --> S8["/brand-dogfood-review"]
    S6 --> S8
    S7 --> S8
    S8 --> S9["/brand-gtm-governance"]
```

## Skills

Parent orchestrators:
- `brand-os` routes any brand request, invokes the matching workflow, holds shared `brand/` schemas, and bundles 8 stdlib Python verification scripts.
- `/brand-wayfinder` runs multi-stage builds and rebrands end to end. It keeps a Strategy Board, tracks decisions, runs Ripple Checks when an upstream call changes, and invokes each next workflow.

Always-on primitives:
- `brand-grill` interviews you through hard trade-offs and red-teams drafts like a skeptical buyer.
- `brand-unslop` cuts AI slop and corporate filler while keeping the brand voice intact.
- `brand-glossary` locks canonical product terms and banned words in `brand/lexicon.yaml`.

Domain workflows:
- `/brand-discover-audit` audits an existing site, deck, or brand debt with `/60`, `/100`, and BSI scores.
- `/brand-foundation` sets unit economics, POV, trade-off values, brand architecture, and naming.
- `/brand-research` maps JTBD, Four Forces, trigger-first ICPs, verbatim VoC quotes, Mom Test scripts, and Category Entry Points.
- `/brand-positioning` builds sequential positioning against status quo and rivals, plus `brand/positioning.yaml` policy rules and battlecards.
- `/brand-messaging` writes buyer-routed messaging houses, narrative decks, proof libraries, homepages, and emails.
- `/brand-voice` builds a standalone brand voice profile (`voice.yaml`, `voice-guide.md`, `lexicon.yaml`, `writing-brief.json`) and checks writing samples.
- `/brand-visual-identity` audits category clichés, defines Distinctive Brand Assets, and compiles W3C `tokens.json` into `tokens.css`, `DESIGN.md`, and `specimen.html` with WCAG contrast checks.
- `/brand-dogfood-review` runs cold-prospect site audits, 4-gate reviews, escalation triggers, and message test plans.
- `/brand-gtm-governance` plans 90-day rollouts, launches, brand health tracking, quarterly reviews, and taste logs.

## Install

```bash
npx brand-os-skills
```

Installs all 14 skills into `.agents/skills/`. Pass `--claude` for `.claude/skills/`, `--codex` for `.codex/skills/`, or `--dir <path>` for a custom folder.

```bash
npm install -g brand-os-skills
```

Or via the Agent Skills CLI:

```bash
npx skills add shashank-sn/brand-os-skills
```

## Donate

If these skills save you time, support the project on [GitHub Sponsors](https://github.com/sponsors/shashank-sn).

## License

MIT. Copyright (c) 2026 Shashank SN.
