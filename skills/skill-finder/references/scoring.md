# Skill quality score (0–100)

One number the user can compare across candidates. Compute it for every
candidate and show the breakdown on the approval card. Never invent a
input: if a value is unknown, score that row 0 and say "unknown".

| Signal | Max | How to score |
|---|---:|---|
| Installs | 25 | 100k+ = 25 · 10k+ = 20 · 1k+ = 15 · 100+ = 8 · under 100 = 3 |
| Source reputation | 20 | Official org = 20 · known maintainer = 14 · active unknown = 7 · anonymous/new = 2 |
| Security | 25 | Audit pass + scanner SAFE = 25 · audit pass only = 18 · scanner REVIEW = 8 · scanner REFUSE = 0 and stop |
| Maintenance | 15 | Updated < 30d = 15 · < 90d = 11 · < 180d = 7 · older = 3 |
| License + docs | 15 | Open license + clear README/examples = 15 · open license only = 9 · no license = 0 |

## Decision bands
- **80–100** Recommend. Install after the user's yes.
- **60–79** Viable. Recommend only if it is the best fit, name the weak rows.
- **40–59** Weak. Show it only with its flaws, prefer creating a custom skill.
- **Under 40** Do not recommend.
- **Scanner REFUSE at any score** Do not install. Report the finding.

## Worked example
Candidate: 4,200 installs (15), known maintainer (14), audit pass and
scanner SAFE (25), updated 12 days ago (15), MIT + examples (15).
**Total 84/100 — recommend.**
