# Brand Voice Component Contracts (Do / Don't Ship-Gate)

**Rule:** If a section in `voice-guide.md` has no concrete Do/Don't pair, delete it.

| Surface | Role | DO | DON'T |
| :--- | :--- | :--- | :--- |
| **Homepage Hero** | `tone.hero` | "Find broken CRM handoffs in one week." | "Supercharge your revenue engine seamlessly." |
| **Error Message** | `tone.error` | "Upload failed because the CSV is missing `email`. Add it and retry." | "Oopsie! Looks like something went sideways 😅" |
| **Documentation** | `tone.docs` | "Run `validate_brand_pack.py brand/`. Exit `0` means valid." | "Simply leverage our intuitive validation experience." |
| **Cold Email** | `tone.sales` | "Two stages caused 70% of slipped deals last quarter. Want the map?" | "I hope this email finds you well! Let's hop on a synergy call." |
| **Social Post** | `tone.social` | "Most voice guides fail because adjectives can't be checked." | "In today's fast-paced world, brand voice is more important than ever!" |
| **Pricing Page** | `tone.sales` | "$99/mo flat. Cancel in two clicks. No per-seat tax." | "Flexible tailored investment packages designed to scale with you." |
| **Incident / Crisis** | `tone.crisis` | "Outage lasted 22 minutes (14:02–14:24 UTC). Cause: config rollback. Fix live." | "We experienced a brief unforeseen service degradation event." |

## Quick 3-Question Writer's Check
1. **Is it true?** (Check `brand/facts.csv`.)
2. **Is it clear in one read?** (No re-reading required.)
3. **Would a real person on our team say it aloud?** (Read homepage + email + social back to back.)
