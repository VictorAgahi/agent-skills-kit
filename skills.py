#!/usr/bin/env python3
"""Installe des skills de la bibliotheque dans un projet.

  skills.py list [--tag T]                lister (nom, tags, description)
  skills.py add NOM... [--tag T] [--link] [--to DIR] [--force]
  skills.py update [--to DIR]             remet a jour les skills copies et non modifies localement
Par defaut : copie dans <racine git>/.claude/skills, suivi dans .skills-lock.json (hash de chaque skill)."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parent / "skills"
LOCK = ".skills-lock.json"


def meta(d):
    text = (d / "SKILL.md").read_text()
    fm = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    get = lambda k: (re.search(rf"^{k}:\s*(.*)$", fm.group(1), re.M) or [None, ""])[1].strip() if fm else ""
    return {"name": get("name") or d.name, "description": get("description"),
            "tags": [t.strip() for t in get("tags").split(",") if t.strip()]}


def library():
    return {d.name: meta(d) for d in sorted(LIB.iterdir()) if (d / "SKILL.md").exists()}


def digest(d):
    h = hashlib.sha256()
    for f in sorted(p for p in d.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
        h.update(str(f.relative_to(d)).encode())
        h.update(f.read_bytes())
    return h.hexdigest()


def target_dir(arg):
    if arg:
        return Path(arg)
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return (Path(out.stdout.strip()) if out.returncode == 0 else Path.cwd()) / ".claude" / "skills"


def load_lock(dest):
    f = dest / LOCK
    return json.loads(f.read_text()) if f.exists() else {}


def save_lock(dest, lock):
    (dest / LOCK).write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n")


def install(name, dest, link, force):
    src, out = LIB / name, dest / name
    if out.exists() or out.is_symlink():
        if not force:
            print(f"{name}: deja present (--force pour remplacer)")
            return None
        shutil.rmtree(out) if out.is_dir() and not out.is_symlink() else out.unlink()
    dest.mkdir(parents=True, exist_ok=True)
    if link:
        out.symlink_to(src)
    else:
        shutil.copytree(src, out, ignore=shutil.ignore_patterns("__pycache__"))
    print(f"{name}: {'lie' if link else 'copie'} dans {out}")
    return None if link else digest(out)


def main(argv=None):
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    ls = sub.add_parser("list"); ls.add_argument("--tag")
    ad = sub.add_parser("add"); ad.add_argument("names", nargs="*"); ad.add_argument("--tag")
    ad.add_argument("--link", action="store_true"); ad.add_argument("--to"); ad.add_argument("--force", action="store_true")
    up = sub.add_parser("update"); up.add_argument("--to")
    a = p.parse_args(argv)
    lib = library()
    if a.cmd == "list":
        for n, m in lib.items():
            if not a.tag or a.tag in m["tags"]:
                print(f"{n:18} [{', '.join(m['tags'])}] {m['description'][:90]}")
        return 0
    dest = target_dir(a.to)
    lock = load_lock(dest)
    if a.cmd == "add":
        names = list(a.names) + [n for n, m in lib.items() if a.tag and a.tag in m["tags"]]
        unknown = [n for n in names if n not in lib]
        if unknown or not names:
            print("inconnu ou rien a installer : " + ", ".join(unknown or ["(aucun nom)"]), file=sys.stderr)
            return 1
        for n in dict.fromkeys(names):
            h = install(n, dest, a.link, a.force)
            if h:
                lock[n] = h
        save_lock(dest, lock)
        return 0
    for n, h in lock.items():  # update
        if n not in lib:
            print(f"{n}: absent de la bibliotheque"); continue
        if digest(dest / n) != h:
            print(f"{n}: modifie localement, ignore"); continue
        if digest(LIB / n) == h:
            print(f"{n}: a jour"); continue
        lock[n] = install(n, dest, False, True)
    save_lock(dest, lock)
    return 0


if __name__ == "__main__":
    sys.exit(main())
