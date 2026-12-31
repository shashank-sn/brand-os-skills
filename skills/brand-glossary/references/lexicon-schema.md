# Lexicon & Glossary Schema

## `brand/lexicon.yaml`
```yaml
preferred:
  - term: "workspace"
    meaning: "A company's shared brand directory"
  - term: "positioning pack"
    meaning: "The validated brand/positioning.yaml file"
banned:
  - "synergy"
  - "delve"
  - "next-generation"
  - "best-in-class"
substitutions:
  - avoid: "leverage"
    use: "use"
  - avoid: "utilize"
    use: "use"
  - avoid: "client"
    use: "customer"
  - avoid: "solution"
    use: "product"
```

## `brand/BRAND-GLOSSARY.md`
Include a concise Markdown table:
`| Canonical Term | Definition (1 sentence) | Never Say (Aliases) | Surface Scope |`
- Keep definitions concrete enough that a new writer passes the term test on day 1.
- Never add entries for terms the company does not actually use.
