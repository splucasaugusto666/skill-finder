# Changelog

## Unreleased

## 1.1.0 — 2026-12-26
- `scan_skill.py`: static safety scanner (prompt injection, credential
  harvesting, pipe-to-shell, secret env access, exfiltration patterns)
  with SAFE / REVIEW / REFUSE verdicts and JSON output. Reads only,
  never executes the scanned skill.
- Quality score 0-100 with published rubric and decision bands.
- Approval card now shows quality score and scanner verdict.
- CI workflow: compiles scripts, checks frontmatter, scans this skill
  (must be SAFE) and proves the scanner refuses a malicious fixture.
- Eval cases and an approval-card example.

## 1.0.0 — 2026-12-26
- First public release.
- Meta-skill workflow: understand, local library first, skills.sh search,
  quality + security vetting, approval card, install, append user rules,
  test and report.
- `search_local_skills.py`: stdlib-only local skill search.
- Portable prompt for chat AIs, in English and Português.
- Install guide for Claude Code, Codex, Cursor, Gemini CLI and chat AIs.
