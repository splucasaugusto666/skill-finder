#!/usr/bin/env python3
"""Search the local skill library before going online.

Scans common skill folders for */SKILL.md and ranks matches against a
query. Extend the search path with SKILL_DIRS (os.pathsep-separated).
Usage: search_local_skills.py "video editing reels" [limit]
Stdlib only.
"""
import os
import re
import sys
from pathlib import Path

HOME = Path.home()
DEFAULT_DIRS = [
    HOME / ".claude" / "skills",
    HOME / ".codex" / "skills",
    HOME / ".agents" / "skills",
    Path.cwd() / ".agents" / "skills",
    Path.cwd() / ".claude" / "skills",
    HOME / "workspace" / "custom-skills",
]
STOP = {"de", "da", "do", "para", "com", "the", "for", "and", "a", "o", "e"}


def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP and len(t) > 2]


def score(query_tokens, name, description):
    name_tokens = set(tokens(name.replace("-", " ").replace("_", " ")))
    desc_tokens = set(tokens(description))
    s = 0
    for t in query_tokens:
        if t in name_tokens:
            s += 5
        elif any(t in n or n in t for n in name_tokens):
            s += 3
        if t in desc_tokens:
            s += 2
        elif any(t in d for d in desc_tokens):
            s += 1
    return s


def collect():
    dirs = list(DEFAULT_DIRS)
    extra = os.environ.get("SKILL_DIRS", "")
    dirs += [Path(p).expanduser() for p in extra.split(os.pathsep) if p]
    seen, out = set(), []
    for base in dirs:
        if not base.is_dir():
            continue
        for skill_md in sorted(base.glob("*/SKILL.md")):
            name = skill_md.parent.name
            if name in seen:
                continue
            seen.add(name)
            text = skill_md.read_text(errors="ignore")[:4000]
            m = re.search(r'description:\s*"?(.+?)"?\s*\n', text)
            out.append({
                "name": name,
                "description": (m.group(1) if m else "")[:220],
                "path": str(skill_md.parent),
            })
    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    query = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    qt = tokens(query)
    pool = collect()
    ranked = sorted(
        ((score(qt, p["name"], p["description"]), p) for p in pool),
        key=lambda x: -x[0],
    )
    hits = [(s, p) for s, p in ranked if s > 0][:limit]
    print(f"Local library: {len(pool)} skills scanned for '{query}'")
    if not hits:
        print("No local skill fits. Next step: skills.sh / npx skills find")
        return 0
    for s, p in hits:
        print(f"[{s:>2}] {p['name']} - {p['description']} ({p['path']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
