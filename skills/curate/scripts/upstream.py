#!/usr/bin/env python3
"""List imported skills whose upstream folder changed since the pinned commit.

Read-only. Reads each skills/<name>/SOURCE.md (Repository, Pinned commit, Original path),
asks GitHub (gh api, compare PINNED...HEAD) which files changed, and prints only the skills
whose original path was touched, with the compare URL to read before any update.

Usage: python3 skills/curate/scripts/upstream.py [NAME ...]
Exit code: 0 nothing changed, 1 at least one skill changed upstream, 2 a lookup failed.
Limit: the compare API lists at most 300 files; past that the skill is reported as "unsure".
"""
import json
import re
import subprocess
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parents[2]


def source(name):
    text = (LIB / name / "SOURCE.md").read_text()
    repo = re.search(r"github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?[\s)]", text)
    sha = re.search(r"\b[0-9a-f]{40}\b", text)
    path = re.search(r"Original path[^:]*:\s*`?([^`\s(]+)", text)
    return repo and repo.group(1), sha and sha.group(0), path and path.group(1).rstrip("/.,;")


def changed(repo, sha, path):
    out = subprocess.run(["gh", "api", f"repos/{repo}/compare/{sha}...HEAD"], capture_output=True, text=True)
    if out.returncode:
        return None, out.stderr.strip().splitlines()[-1] if out.stderr.strip() else "gh api failed"
    data = json.loads(out.stdout)
    files = [f["filename"] for f in data.get("files", [])]
    hits = [f for f in files if not path or f == path or f.startswith(path + "/")]
    unsure = len(files) >= 300 and not hits
    return hits, "unsure (300+ files changed)" if unsure else f"{data.get('ahead_by', '?')} commits ahead"


def main(names):
    names = names or sorted(p.parent.name for p in LIB.glob("*/SOURCE.md"))
    worst = 0
    for name in names:
        repo, sha, path = source(name)
        if not (repo and sha):
            print(f"{name}: SOURCE.md without a GitHub repository or 40-character SHA")
            worst = 2
            continue
        hits, note = changed(repo, sha, path)
        if hits is None:
            print(f"{name}: lookup failed ({note})")
            worst = 2
        elif hits or note.startswith("unsure"):
            print(f"{name}: {len(hits)} file(s) changed under {path or '(whole repo)'}, {note}")
            print(f"  https://github.com/{repo}/compare/{sha[:12]}...HEAD")
            worst = max(worst, 1)
    if worst == 0:
        print("upstream: no imported skill changed since its pinned commit")
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
