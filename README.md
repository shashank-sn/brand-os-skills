# brand os skills

[![skills.sh](https://skills.sh/b/shashank-sn/brand-os-skills)](https://skills.sh/shashank-sn/brand-os-skills)
[![CI](https://github.com/shashank-sn/brand-os-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/shashank-sn/brand-os-skills/actions/workflows/ci.yml)

a free set of ai agent skills that help you build a company brand from scratch or fix an existing one.

most ai brand prompts give you generic taglines, made-up customer personas, and vague style guides that sit in a folder and never get used. these skills push back on weak ideas, keep everything tied to real facts, and save your positioning, messaging, voice, and colors in one clean `brand/` folder so your team and your ai tools actually stay consistent.


## install

| agent | command | updates itself |
| --- | --- | --- |
| claude code | `/plugin marketplace add shashank-sn/brand-os-skills` then `/plugin install brand-os-skills@brand-os-skills` | yes |
| codex | `codex plugin marketplace add shashank-sn/brand-os-skills` then `codex plugin add brand-os-skills@shashank-sn` | yes |
| cursor | add the repo as a plugin marketplace | yes |
| gemini cli | `gemini extensions install https://github.com/shashank-sn/brand-os-skills` | no |
| everything else | `npx skills add shashank-sn/brand-os-skills` | no |

install the whole suite. the python checks live inside `brand-os` and the other skills call them from there.

## what you get

run one skill, get one folder. plain markdown plus yaml, so your team and your agents read the same source.

```
brand/
  brand.yaml          the spine: what you sell, to whom, why you
  positioning.yaml    the rules, not the essay: category, anti-positioning, proof
  voice.yaml          measured from your own samples, not described by you
  lexicon.yaml        canonical terms and banned words
  tokens.json         w3c tokens, compiled to tokens.css + specimen.html
  facts.csv           every claim tagged validated / researched / assumed
```

## first 10 minutes

`brand-os` asks three questions, what you are building and how it makes money, greenfield or an existing brand, and what hurts right now. then it prints a one-screen route plan and runs the matching workflow. on a live site it audits before it writes anything.

## why this is not a prompt pack

- every skill has a stop-and-ask gate and an anti-rationalization table, so it refuses to invent a strategy in one reply
- every strategic claim gets tagged `validated`, `researched` or `assumed`. no invented quotes, logos or benchmarks
- 8 python scripts, standard library only, run as black boxes: `validate_brand_pack.py`, `brand_lint.py`, `analyze_voice_samples.py`, `cep_metrics.py`, `brand_health_score.py`, `ingest_brand.py`, `build_brand_tokens.py`, `check_tokens_contrast.py`
- 7 unit tests, a 25-query trigger suite and a relative-path check in ci, so a skill that stops firing or points at a missing file gets caught

## what it catches

the same brief, before and after. both verdicts below are the repo's own `brand_lint.py` output.

before, what a brand prompt gives you:

> Melody is the all-in-one, AI-powered scheduling platform that empowers independent music teachers to unlock their full potential. Seamlessly streamline your bookings, effortlessly foster deeper connections with your students, and elevate your studio to new heights. Our cutting-edge, robust solution leverages holistic insights to deliver a vibrant, world-class experience.

`brand_lint.py` -> **FAIL**, 3 blocking findings: `ai-powered` and `elevate` as ai buzzwords, plus a cliche ai opener. `cutting-edge`, `robust`, `holistic` and `world-class` flagged as scaffolding.

after, same brief, same facts:

> Melody runs the admin side of a music studio: bookings, cancellations, reminders and invoices in one place. Set your hours once and students only see the slots that are actually free, so a teacher stops chasing texts between lessons.

`brand_lint.py` -> **PASS**, 0 blocking findings.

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

## donate

if these skills save you time, support the project on [github sponsors](https://github.com/sponsors/shashank-sn).

## license

mit. copyright (c) 2026 shashank sn.
