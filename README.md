# brand os skills

open-source agent skills that turn brand work into one usable `brand/` folder. strategy, positioning, messaging, voice, visual tokens, and audits live in plain files you can actually reuse.

most brand prompts give you generic taglines, fake personas, and adjective-soup voice guides. these skills force evidence first, call out weak claims, and pair every human strategy doc with machine-readable yaml, json, csv, or html checked by 8 stdlib python scripts.

## workflow

two parent skills (`brand-os` and `/brand-wayfinder`) route and invoke the domain workflows directly. you ask once, and they load the right skill file, run the gates, and verify the output.

```mermaid
flowchart TD
    start["brand request"] --> hub["brand-os (parent router)"]
    hub --> wf["/brand-wayfinder (parent orchestrator)"]
    hub --> s1["/brand-discover-audit"]
    wf --> s1
    wf --> s2["/brand-foundation"]
    s1 --> s3["/brand-research"]
    s2 --> s3
    s3 --> s4["/brand-positioning"]
    s4 --> s5["/brand-messaging"]
    s4 --> s6["/brand-voice"]
    s4 --> s7["/brand-visual-identity"]
    s5 --> s8["/brand-dogfood-review"]
    s6 --> s8
    s7 --> s8
    s8 --> s9["/brand-gtm-governance"]
```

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
