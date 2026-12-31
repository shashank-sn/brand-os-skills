# Brand Unslop — Post-Edit Self-Check (`eval.md`)

Check every criterion Pass/Fail before returning edited or audited copy:

- [ ] Ran `brand_lint.py` before editing (and after editing in Edit mode).
- [ ] All `Red` findings resolved (`exit 0`) — or explicitly marked blocked if source proof is missing.
- [ ] Zero numbers, names, quotes, dates, or claims were altered or invented.
- [ ] Strong human sentences (including natural voice quirks) were left untouched.
- [ ] No `"% AI"` score or authorship guess was emitted.
- [ ] Portability Test applied to hero/lead claims.
- [ ] Em dashes were NOT blindly stripped from natural human prose.
- [ ] Every change cites its stable Rule ID (`R01..R20`).
- [ ] Missing specifics are flagged `[PROOF REQUIRED]`, never replaced with new generic adjectives.
- [ ] Output keeps orthogonal sections separate (Scaffolding / Structural / Vagueness / Lexicon / Rhythm).
