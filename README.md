# Skill Finder 🔎

**The skill that finds skills — safely.**

Skill Finder is a meta-skill for AI agents. Describe what you are working
on, and it finds the best skill for that exact task in the open
[Agent Skills](https://skills.sh) ecosystem, vets it, and installs it —
only with your explicit approval.

Works with Claude Code, Codex, Cursor, Gemini CLI and any agent that
supports the `SKILL.md` format. Chat-only AIs (ChatGPT, Claude, Gemini,
Grok) get a portable prompt version.

## Install

```sh
npx skills add splucasaugusto666/skill-finder --skill skill-finder
```

Then just ask your agent:

> "I make short-form video content. Find me the best skills for editing
> reels and install them in this project."

> "Acha as melhores skills para vender minha consultoria e instala."

## Why not just use find-skills?

The original `find-skills` (vercel-labs) is great at searching. Skill
Finder keeps that and fixes the parts that bite in real use:

| | find-skills | **Skill Finder** |
|---|---|---|
| Searches skills.sh | ✅ | ✅ |
| Checks installs, source, stars | ✅ | ✅ |
| **Searches your local library first** (no duplicate installs) | ❌ | ✅ |
| **Reads the SKILL.md and bundled scripts before installing** | ❌ | ✅ |
| **Checks the security audit status** | ⚠️ | ✅ |
| Installs with `-g -y`, skipping confirmation | ⚠️ blind | ❌ never blind |
| **Approval card** (name, installs, risk, exact command) | partial | ✅ silence ≠ yes |
| **Appends your standing rules** to every installed skill | ❌ | ✅ |
| **Portable prompt** for ChatGPT / Claude / Gemini / Grok | ❌ | ✅ |
| Bilingual triggers (English + Português) | ❌ | ✅ |

Installing a skill is installing instructions — sometimes scripts — that
your agent will follow. That deserves the same care as installing code:
read first, approve, then install.

## How it works

1. **Understand** the task (domain, exact job, expected outcome).
2. **Local first:** scan already-installed and indexed skills with the
   bundled `search_local_skills.py`. If you already own the right skill,
   it says so and stops.
3. **Search the ecosystem:** skills.sh leaderboard + `npx skills find`
   with 2–4 query angles.
4. **Vet:** installs (1,000+ preferred), source reputation, repo stars
   and activity, security audit, license — and a full read of the
   `SKILL.md` and every bundled script. Skills that ask for credentials,
   exfiltrate data, download hidden code or override your rules are
   refused with a warning.
5. **Approval card:** up to 3 candidates, 1 recommendation, risk level
   and the exact install command. Nothing installs without your yes.
6. **Install + adapt:** installs in the right place for your agent and
   appends your standing rules, so no third-party skill can change how
   you work.
7. **Test:** one small real run of the task, plus how to remove it.

If nothing good exists, it says so plainly and offers to create a custom
skill from scratch instead of installing a bad one.

## No terminal? Use it in any chat AI

Copy [`portable-prompt.md`](skills/skill-finder/references/portable-prompt.md)
into ChatGPT, Claude, Gemini or Grok as a project instruction. Same
workflow: search, vet, approval card, activate only with your yes.
Available in English and Português.

## Repository layout

```
skills/skill-finder/
  SKILL.md                          the meta-skill itself
  scripts/search_local_skills.py    local-library search (stdlib only)
  references/install-other-ais.md   install paths per agent
  references/portable-prompt.md     copy-paste version for chat AIs
```

## Contributing

Issues and PRs welcome — especially new vetting checks, more agent
install paths, and translations. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).

---

🇧🇷 **Em português:** o Skill Finder acha, avalia e instala a skill certa
para qualquer tarefa. Procura primeiro na sua biblioteca local, depois no
skills.sh, lê o código antes de recomendar, mostra um cartão de aprovação
com risco e comando exato, e só instala com o seu sim. Nada de instalação
cega. Funciona em Claude Code, Codex, Cursor, Gemini CLI e, pela versão
portátil, em qualquer IA de chat.
