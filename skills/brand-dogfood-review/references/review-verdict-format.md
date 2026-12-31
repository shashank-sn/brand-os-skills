# Brand Review Verdict Format

```markdown
# Brand Review Report — <Asset / Surface>
**Verdict:** `Approve` | `Needs Revision` | `Block`

## Orthogonal Gate Summary (Never Averaged)
| Gate | Status | Key Finding |
| :--- | :---: | :--- |
| 1. Fact & Proof (`facts.csv`) | PASS / BLOCK | <count & note> |
| 2. Positioning Policy (`positioning.yaml`) | PASS / WARN / BLOCK | <typed findings> |
| 3. Voice, Lexicon & Anti-Slop (`brand_lint.py`) | PASS / FAIL | <Red/Yellow counts> |
| 4. Visual Contrast (if applicable) | PASS / FAIL / N/A | <ratios> |
| 5. Escalation Triggers (`T1–T10`) | PASS / BLOCK | <IDs hit> |

## Prioritized Findings & Concrete Fixes
| Severity | Trigger / Rule | Location & Quote | Before → After Fix |
| :--- | :--- | :--- | :--- |

## Not Verified
- <List every channel, claim, or surface not inspected directly>
```
