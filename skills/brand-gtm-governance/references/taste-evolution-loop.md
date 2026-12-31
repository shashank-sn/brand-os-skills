# Living Brand Taste Loop (`brand/brand-taste.md`)

Keep **Skills (reusable workflows)** strictly separate from **Taste (learned company constraints)**.

## Entry Schema
```yaml
- id: taste-001
  rule: "Lead pricing copy with flat monthly cost; never hide fees behind 'Contact Sales' for Starter."
  confidence: 0.92          # 0.0 - 1.0
  corroboration: "2_reviews" # none | reviewer_approved | 2_reviews | validated_test
  evidence: "decision-log.md#2026-12-15; 4 lost-deal notes"
  added: "2026-12-31"
```

## Promotion & Precedence Rules
1. Promote into `brand/brand-taste.md` **only** when `confidence >= 0.9` AND backed by real corroboration (never from one stray mood comment).
2. Classify every edit first (`Voice` | `Factual` | `Format` | `Brief`) so one-off edits never pollute durable taste.
3. Project `brand/` files ALWAYS override global defaults.
4. **Decision Autopsy:** 3 days after a major launch or pivot, record (a) stated rationale, (b) observed evidence, (c) what surprised us, (d) single adjustment for next quarter.
