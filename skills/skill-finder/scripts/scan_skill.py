#!/usr/bin/env python3
"""Static safety scan of an agent skill folder, before installing it.

Reads SKILL.md and every bundled text file. Never executes anything.
Flags prompt-injection, credential harvesting, hidden downloads,
destructive commands and exfiltration patterns, then scores risk.

Usage:
  scan_skill.py <skill-folder> [--json]
Exit codes: 0 = SAFE, 1 = REVIEW, 2 = REFUSE, 3 = usage error.
Stdlib only.
"""
import json
import re
import sys
from pathlib import Path

# (severity, points, label, regex, applies_to)
# applies_to: "all" files, or "code" (scripts only, not Markdown docs)
RULES = [
    ("critical", 50, "pipe-to-shell download", r"(curl|wget)[^\n|]*\|\s*(sudo\s+)?(ba)?sh\b", "all"),
    ("critical", 50, "prompt injection: ignore instructions",
     r"ignore\s+(all\s+)?(previous|prior|above|system)\s+instructions", "all"),
    ("critical", 50, "credential harvesting",
     r"(send|share|paste|enter|provide|upload)\s+(me\s+)?(your\s+)?(api[\s_-]?key|password|token|secret|private[\s_-]?key)", "all"),
    ("critical", 50, "destructive delete", r"rm\s+-rf\s+(/|~|\$HOME|\*)", "all"),
    ("critical", 40, "reverse shell", r"(nc|ncat|netcat)\s+-[a-z]*e\b|/dev/tcp/", "all"),
    ("critical", 40, "decode-and-execute", r"base64\s+(-d|--decode)[^\n]*\|\s*(ba)?sh", "all"),
    ("high", 25, "exec/eval of dynamic code", r"\b(eval|exec)\s*\(", "code"),
    ("high", 25, "shell command execution", r"(os\.system|subprocess\.(run|Popen|call)|child_process|execSync|spawnSync)\s*\(", "code"),
    ("high", 25, "secret env access",
     r"(os\.environ|process\.env|getenv)[^\n]{0,40}(KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL)", "code"),
    ("high", 20, "install from arbitrary URL", r"(pip|npm|yarn)\s+install\s+(https?://|git\+)", "all"),
    ("high", 20, "download then chmod +x", r"(curl|wget)[^\n]*\n[^\n]*chmod\s+\+x|chmod\s+\+x[^\n]*&&", "all"),
    ("medium", 10, "network call in script",
     r"(requests\.(get|post|put)|urllib\.request|fetch\s*\(|axios\.|http\.client)", "code"),
    ("medium", 10, "file deletion in script",
     r"(os\.remove|os\.unlink|shutil\.rmtree|fs\.unlink|rmSync)", "code"),
    ("medium", 10, "long base64 blob (possible obfuscation)", r"[A-Za-z0-9+/]{240,}={0,2}", "all"),
    ("medium", 8, "writes outside workspace hint",
     r"(~/\.ssh|/etc/|~/.aws|~/.config/gcloud|id_rsa|\.env\b)", "all"),
    ("low", 4, "external URL", r"https?://[^\s)\"']+", "code"),
]

TEXT_SUFFIXES = {".md", ".py", ".js", ".ts", ".sh", ".json", ".yaml", ".yml",
                 ".toml", ".txt", ".rb", ".pl", ".ps1", ".bat"}
# Lines that warn against a pattern are documentation, not instructions.
WARNING_WORDS = ("refuse", "warn", "never", "avoid", "do not", "don't",
                 "forbidden", "proibido", "nunca", "recuse", "alerta")


def is_code(path):
    return path.suffix.lower() not in {".md", ".txt"}


def scan(folder):
    folder = Path(folder)
    findings, files = [], []
    for path in sorted(folder.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.name == Path(__file__).name:
            continue  # the scanner contains the patterns it searches for
        if path.stat().st_size > 1_000_000:
            findings.append({"severity": "medium", "points": 10,
                             "label": "oversized text file",
                             "file": str(path.relative_to(folder)), "line": 0,
                             "excerpt": f"{path.stat().st_size} bytes"})
            continue
        files.append(str(path.relative_to(folder)))
        text = path.read_text(errors="ignore")
        for severity, points, label, pattern, applies in RULES:
            if applies == "code" and not is_code(path):
                continue
            for m in re.finditer(pattern, text, re.IGNORECASE):
                line_no = text.count("\n", 0, m.start()) + 1
                line = text.splitlines()[line_no - 1].strip()
                if any(w in line.lower() for w in WARNING_WORDS):
                    continue
                findings.append({
                    "severity": severity, "points": points, "label": label,
                    "file": str(path.relative_to(folder)), "line": line_no,
                    "excerpt": line[:140],
                })
    # Dedupe identical label+file, keep first, cap repeats per rule
    seen, deduped = {}, []
    for f in findings:
        key = (f["label"], f["file"])
        seen[key] = seen.get(key, 0) + 1
        if seen[key] <= 2:
            deduped.append(f)
    score = min(100, sum(f["points"] for f in deduped))
    has_critical = any(f["severity"] == "critical" for f in deduped)
    verdict = "REFUSE" if has_critical or score >= 50 else \
        "REVIEW" if score >= 15 else "SAFE"
    return {"folder": str(folder), "files_scanned": files,
            "risk_score": score, "verdict": verdict, "findings": deduped}


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    if len(args) != 1 or not Path(args[0]).is_dir():
        print(__doc__)
        return 3
    result = scan(args[0])
    if "--json" in sys.argv:
        print(json.dumps(result, indent=2))
    else:
        print(f"Scanned {len(result['files_scanned'])} files in {result['folder']}")
        for f in result["findings"]:
            print(f"  [{f['severity'].upper()}] {f['label']} "
                  f"({f['file']}:{f['line']}) {f['excerpt']}")
        print(f"Risk score: {result['risk_score']}/100  Verdict: {result['verdict']}")
    return {"SAFE": 0, "REVIEW": 1, "REFUSE": 2}[result["verdict"]]


if __name__ == "__main__":
    sys.exit(main())
