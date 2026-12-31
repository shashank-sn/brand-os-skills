# Shared `brand/` Package Schemas

Every Brand OS skill reads from and writes to the same workspace-local `brand/` directory.

## 1. `brand/brand.yaml` (Master Index)
```yaml
name: "Example Corp"
domain: "example.com"
business_model: b2b_saas # b2b_saas | devtools | ai_native | consumer_dtc | agency_services | creator_founder
stage: growth            # pre_pmf | growth | scale
confidence: researched   # validated | researched | assumed
updated_at: "2026-12-31"
artifacts:
  board: brand/brand-board.md
  facts: brand/facts.csv
  voc: brand/voc-bank.md
  positioning: brand/positioning.yaml
  messaging: brand/messaging.md
  voice: brand/voice.yaml
  lexicon: brand/lexicon.yaml
  writing_brief: brand/writing-brief.json
  tokens: brand/tokens.json
  design_md: brand/DESIGN.md
```
- **Registry rule:** Register every generated file under `brand/` in `artifacts:` (checked by `validate_brand_pack.py`).
- **Path rule:** Always use skill-relative script paths (`../brand-os/scripts/...` from sibling skills, or `scripts/...` from `brand-os`) — never repo-root `skills/...` paths or absolute local user paths (`/Users/...` or `/home/...`).

## 2. `brand/positioning.yaml` (Machine-Enforceable Policy v1)
```yaml
schemaVersion: "1"
id: example-corp
name: "Example Corp"
version: 1
defaultLocale: en
sources:
  - id: src-interviews-2026
    label: "12 customer switch interviews"
    status: approved          # approved | draft | deprecated
    expiresAt: "2027-06-30"
competitors:
  - id: comp-spreadsheets
    name: "Spreadsheets & manual handoffs"
    category: status_quo      # status_quo | direct | indirect
pillars:
  - id: pil-clarity
    name: "Deterministic stage audits"
    thesis: "Spot broken handoffs before changing tools."
    sourceIds: [src-interviews-2026]
    requirement:
      level: must             # must | should | opportunity
claims:
  - id: clm-audit-time
    name: "One-week audit turnaround"
    kind: fact                # fact | comparison | superlative | customer | roadmap
    status: approved          # approved | review_required | prohibited
    enforcement: warn         # block | warn | suggest
    sourceIds: [src-interviews-2026]
    competitorId: comp-spreadsheets
    expiresAt: "2027-06-30"
rules:
  - id: rul-no-ai-powered
    type: prohibited_language # contradiction | prohibited_language | required_disclosure | campaign_drift
    description: "Never use 'AI-powered' as the primary position."
    enforcement: block
```
> Keep **factual statements requiring proof/expiry** under `claims:` and **permanent policy bans** (e.g., `"no invented logos"`, `"no superlatives"`) under `rules:` without fake `expiresAt` dates.

## 3. `brand/facts.csv` (Single Source of Truth for Proof & Numbers)
Required header:
```csv
fact_id,claim,source,verified_date,confidence,clearance
F001,"2-week onboarding window","Internal SLA doc","2026-12-01",validated,public
```
- `confidence`: `validated | researched | assumed`
- `clearance`: `public | internal | restricted | pending`

## 4. `brand/voice.yaml` & `brand/lexicon.yaml`
```yaml
# brand/voice.yaml
brand: "Example Corp"
principles:
  - "Direct, never blunt"
  - "Concrete, never corporate"
axes: # NN/g 1-5 (1=left pole, 5=right pole)
  funny_to_serious: 4
  formal_to_casual: 3
  respectful_to_irreverent: 2
  enthusiastic_to_matter_of_fact: 4
tone_roles:
  hero: "Sharp, calm, outcome-first"
  docs: "Literal, scannable, example-led"
  error: "Accountable, plain, zero humor"
  sales: "Peer-to-peer, evidence-first"
  crisis: "Fast, direct, transparent"
rhythm_bars:
  punch_words: "3-7"
  default_words: "8-18"
  coil_words: "22-35"
avoid_phrases:
  - "seamless experience"
  - "in today's fast-paced"
stylometry:
  sentence_length_mean: 12.5
  sentence_length_std: 4.5
```
```yaml
# brand/lexicon.yaml
preferred:
  - term: "workspace"
    meaning: "A company's shared brand directory"
banned:
  - "synergy"
  - "delve"
substitutions:
  - avoid: "leverage"
    use: "use"
  - avoid: "utilize"
    use: "use"
```

## 5. `brand/writing-brief.json`
```json
{
  "version": "1",
  "audience": "Heads of RevOps at B2B SaaS ($10M-$50M ARR)",
  "intent": "Get qualified buyers to book a 15-min audit walkthrough",
  "format": "website"
}
```
Allowed `format`: `general | social | deck | outreach | blog | audit | website`.
