# Installing Skill Finder (and skills it finds) in each AI

The core file is always `SKILL.md` — the open Agent Skills format:
a folder with a `SKILL.md`, YAML frontmatter (`name` + `description`),
Markdown body.

## Claude Code (terminal or Code tab)
Requires Node.js 22.20+.
```sh
npx skills add splucasaugusto666/skill-finder --skill skill-finder
npx skills find video editing
npx skills add <owner/repo@skill>        # this project
npx skills add <owner/repo@skill> -g     # every project
npx skills list -g
npx skills remove <name>
```
Manual alternative: copy the `skill-finder` folder to `~/.claude/skills/`.

## Codex, Cursor, Gemini CLI and other terminal agents
`npx skills add` asks which agents to install into and accepts
`-a <agent>` (e.g. `-a claude-code`). Without the CLI, copy the skill
folder into the agent's skills/rules directory (`.agents/skills/`,
`.cursor/rules/`, as applicable), keeping `SKILL.md` intact.

## ChatGPT, Claude app, Gemini app, Grok (no terminal)
No installable skill system. Use `portable-prompt.md`: paste it as a
project/GPT/Gem instruction or at the start of a conversation. The AI
follows the same workflow — understand, search skills.sh, vet, approval
card, activate only with your yes.

## Rule that applies everywhere
No AI installs a third-party skill without: reading its `SKILL.md` and
scripts, checking installs/source/audit, and showing the approval card.
A `-y` flag skipping confirmation is only acceptable after that read.
