# Contributing

Thanks for helping Skill Finder get safer and smarter.

## Welcome contributions
- New vetting checks (supply-chain signals, audit sources, red flags)
- Install paths for more agents
- Translations of the portable prompt
- Better search-query recipes per domain
- Bug reports with the exact query and what went wrong

## Ground rules
- Keep `SKILL.md` lean: instructions an agent can follow, no fluff.
- Never add a flow that installs third-party code without reading it
  first and getting the user's explicit approval.
- Scripts must be stdlib-only and read-only unless clearly documented.
- Test `search_local_skills.py` against a real skills folder before PR.

## Pull requests
Small, focused PRs with a one-paragraph why. Update CHANGELOG.md under
"Unreleased".
