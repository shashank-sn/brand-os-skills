# brand os skills

a free set of ai agent skills that help you build a company brand from scratch or fix an existing one.

most ai brand prompts give you generic taglines, made-up customer personas, and vague style guides that sit in a folder and never get used. these skills push back on weak ideas, keep everything tied to real facts, and save your positioning, messaging, voice, and colors in one clean `brand/` folder so your team and your ai tools actually stay consistent.

## workflow

two parent skills (`brand-os` and `/brand-wayfinder`) route and invoke the domain workflows directly. you ask once, and they load the right skill file, run the gates, and verify the output.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/workflow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/workflow-light.svg">
  <img alt="brand os skills workflow" src="docs/workflow-light.svg" width="680">
</picture>

## skills

parent orchestrators:
- `brand-os` routes any brand request, invokes the matching workflow, holds shared `brand/` schemas, and bundles 8 stdlib python verification scripts.
- `/brand-wayfinder` runs multi-stage builds and rebrands end to end. it keeps a strategy board, tracks decisions, runs ripple checks when an upstream call changes, and invokes each next workflow.

always-on primitives:
- `brand-grill` interviews you through hard trade-offs and red-teams drafts like a skeptical buyer.
- `brand-unslop` cuts ai slop and corporate filler while keeping the brand voice intact.
- `brand-glossary` locks canonical product terms and banned words in `brand/lexicon.yaml`.

domain workflows:
- `/brand-discover-audit` audits an existing site, deck, or brand debt with `/60`, `/100`, and bsi scores.
- `/brand-foundation` sets unit economics, pov, trade-off values, brand architecture, and naming.
- `/brand-research` maps jtbd, four forces, trigger-first icps, verbatim voc quotes, mom test scripts, and category entry points.
- `/brand-positioning` builds sequential positioning against status quo and rivals, plus `brand/positioning.yaml` policy rules and battlecards.
- `/brand-messaging` writes buyer-routed messaging houses, narrative decks, proof libraries, homepages, and emails.
- `/brand-voice` builds a standalone brand voice profile (`voice.yaml`, `voice-guide.md`, `lexicon.yaml`, `writing-brief.json`) and checks writing samples.
- `/brand-visual-identity` audits category clichés, defines distinctive brand assets, and compiles w3c `tokens.json` into `tokens.css`, `DESIGN.md`, and `specimen.html` with wcag contrast checks.
- `/brand-dogfood-review` runs cold-prospect site audits, 4-gate reviews, escalation triggers, and message test plans.
- `/brand-gtm-governance` plans 90-day rollouts, launches, brand health tracking, quarterly reviews, and taste logs.

## install

```bash
npx skills add shashank-sn/brand-os-skills
```

## donate

if these skills save you time, support the project on [github sponsors](https://github.com/sponsors/shashank-sn).

## license

mit. copyright (c) 2026 shashank sn.
