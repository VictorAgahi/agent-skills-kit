#!/usr/bin/env python3
"""List imported skills whose upstream folder or licence changed since the pinned commit.

Read-only. Reads each skills/<name>/SOURCE.md (Repository, Pinned commit, Original path),
asks GitHub (gh api, compare PINNED...HEAD) which files changed, and prints only the skills
whose original path or licence file was touched, with the compare URL to read before any update.
"Original path: a and b" watches both; "Original path: repository root" watches the whole repository.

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
LEGAL = re.compile(r"(?i)^(licen[cs]e|copying|notice)\b[^/]*$")


def source(name):
    text = (LIB / name / "SOURCE.md").read_text()
    repo = re.search(r"github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?[\s)]", text)
    sha = re.search(r"\b[0-9a-f]{40}\b", text)
    spec = re.search(r"Original paths?[^:\n]*:([^\n(]*)", text)
    spec = spec.group(1) if spec else ""
    paths = [] if "repository root" in spec else [p for p in (x.strip(" `/.,;") for x in re.split(r"\s+and\s+|,", spec)) if p]
    return repo and repo.group(1), sha and sha.group(0), paths


def pick(files, paths):
    """(files under the original paths, licence files that cover them: same folder or a parent)"""
    hits = [f for f in files if not paths or any(f == p or f.startswith(p + "/") for p in paths)]
    legal = []
    for f in files:
        folder, _, base = f.rpartition("/")
        if LEGAL.match(base) and (not folder or f in hits or any(p.startswith(folder + "/") for p in paths)):
            legal.append(f)
    return hits, legal


def changed(repo, sha, paths):
    out = subprocess.run(["gh", "api", f"repos/{repo}/compare/{sha}...HEAD"], capture_output=True, text=True)
    if out.returncode:
        return None, [], out.stderr.strip().splitlines()[-1] if out.stderr.strip() else "gh api failed"
    data = json.loads(out.stdout)
    files = [f["filename"] for f in data.get("files", [])]
    hits, legal = pick(files, paths)
    unsure = len(files) >= 300 and not hits
    return hits, legal, "unsure (300+ files changed)" if unsure else f"{data.get('ahead_by', '?')} commits ahead"


def main(names):
    names = names or sorted(p.parent.name for p in LIB.glob("*/SOURCE.md"))
    worst = 0
    for name in names:
        repo, sha, paths = source(name)
        if not (repo and sha):
            print(f"{name}: SOURCE.md without a GitHub repository or 40-character SHA")
            worst = 2
            continue
        hits, legal, note = changed(repo, sha, paths)
        if hits is None:
            print(f"{name}: lookup failed ({note})")
            worst = 2
        elif hits or legal or note.startswith("unsure"):
            print(f"{name}: {len(hits)} file(s) changed under {' and '.join(paths) or '(whole repo)'}, {note}")
            if legal:
                print(f"  licence file changed: {', '.join(legal)}: read it before moving the pin")
            print(f"  https://github.com/{repo}/compare/{sha[:12]}...HEAD")
            worst = max(worst, 1)
    if worst == 0:
        print("upstream: no imported skill changed since its pinned commit")
    return worst


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
