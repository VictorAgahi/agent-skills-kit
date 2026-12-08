#!/usr/bin/env python3
"""Install skills from the library into a project.

  skills.py list [--tag T]                list (name, tags, description)
  skills.py add NAME... [--tag T] [--link] [--to DIR] [--force]
  skills.py update [--to DIR]             refresh copied skills that were not modified locally
  skills.py remove NAME... [--to DIR] [--force]   delete installed skills; a local change or a skill not installed
                                          by this script is kept unless --force
  skills.py detect [--dir DIR] [--with SETUP...]   read-only: setups.json setups found in DIR, proposed skills
  skills.py setup [--dir DIR] [--with SETUP...] [--only NAME...] [--skip NAME...] [--yes] [--to DIR]
                                          same proposal, then install (like add) after confirmation
  skills.py hooks [--stack] [--print] [--to DIR]   check hooks/SHA256SUMS, copy the scripts (default ~/.claude/hooks/skills),
                                          print the settings fragment; never writes settings.json
Default: copy into <git root>/.claude/skills, tracked in .skills-lock.json (hash of each skill)."""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path, PurePosixPath

LIB = Path(__file__).resolve().parent / "skills"
SETUPS = LIB.parent / "setups.json"
LOCK = ".skills-lock.json"
PRUNE = {"node_modules", "vendor", "dist", "build", "target", "venv", "__pycache__"}
MAX_SKILLS = 12  # per-project convention, not a measured optimum: beyond it, model skill selection degrades


def meta(d):
    text = (d / "SKILL.md").read_text()
    fm = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    get = lambda k: (re.search(rf"^{k}:\s*(.*)$", fm.group(1), re.M) or [None, ""])[1].strip() if fm else ""
    return {"name": get("name") or d.name, "description": get("description"),
            "tags": [t.strip() for t in get("tags").split(",") if t.strip()],
            "routable": get("disable-model-invocation") != "true"}


def library():
    return {d.name: meta(d) for d in sorted(LIB.iterdir()) if (d / "SKILL.md").exists()}


def digest(d):
    h = hashlib.sha256()
    for f in sorted(p for p in d.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
        h.update(str(f.relative_to(d)).encode())
        h.update(f.read_bytes())
    return h.hexdigest()


def target_dir(arg, cwd=None):
    if arg:
        return Path(arg)
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, cwd=cwd)
    return (Path(out.stdout.strip()) if out.returncode == 0 else Path(cwd or ".").resolve()) / ".claude" / "skills"


def load_lock(dest):
    f = dest / LOCK
    return json.loads(f.read_text()) if f.exists() else {}


def save_lock(dest, lock):
    (dest / LOCK).write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n")


def install(name, dest, link, force):
    src, out = LIB / name, dest / name
    if out.exists() or out.is_symlink():
        if not force:
            print(f"{name}: already present (--force to replace)")
            return None
        shutil.rmtree(out) if out.is_dir() and not out.is_symlink() else out.unlink()
    dest.mkdir(parents=True, exist_ok=True)
    if link:
        out.symlink_to(src)
    else:
        shutil.copytree(src, out, ignore=shutil.ignore_patterns("__pycache__"))
    print(f"{name}: {'linked' if link else 'copied'} into {out}")
    return None if link else digest(out)


def _deps(path):  # package.json: set of dependency names (npm key); other manifests: raw text (deps key)
    try:
        text = path.read_text(errors="replace")
        if path.name != "package.json":
            return text
        pkg = json.loads(text)
        return {k for sec in ("dependencies", "devDependencies", "peerDependencies") for k in pkg.get(sec) or {}}
    except (OSError, ValueError, AttributeError):
        return ""


def detect(root, extra=()):
    """setups.json setups found in root (name -> evidence) and proposed skills (base first, no duplicates)."""
    conf, root, paths = json.loads(SETUPS.read_text()), Path(root), []
    # shortcut: root and two folder levels (apps/x/), dig deeper if a deeper monorepo slips through
    for dp, dns, fns in os.walk(root):
        rel = Path(dp).relative_to(root)
        dns[:] = sorted(d for d in dns if d not in PRUNE and (d == ".github" or not d.startswith(".")))
        paths += [(rel / d).as_posix() + "/" for d in dns] + [(rel / f).as_posix() for f in sorted(fns)]
        if len(rel.parts) >= 2:
            dns.clear()
    hits = lambda pat: [p for p in paths if p.endswith("/") == pat.endswith("/") and PurePosixPath(p).match(pat)]
    manifests = {p: _deps(root / p) for pat in conf["manifests"] for p in hits(pat)}
    found = {}
    for name, s in conf["setups"].items():
        ev = ["requested with --with"] if name in extra else []
        ev += [p for pat in s["detect"].get("files", []) for p in hits(pat)]
        ev += [f"{dep} in {p}" for dep in s["detect"].get("npm", []) for p, m in manifests.items() if isinstance(m, set) and dep in m]
        # shortcut: whole word in the text (comments included), replace with a format-aware read if a false positive gets in the way
        ev += [f"{dep} in {p}" for dep in s["detect"].get("deps", []) for p, m in manifests.items()
               if isinstance(m, str) and re.search(rf"(?i)(?<![\w-]){re.escape(dep)}(?![\w-])", m)]
        if ev:
            found[name] = list(dict.fromkeys(ev))
    return found, list(dict.fromkeys(conf["base"] + [n for s in found for n in conf["setups"][s]["skills"]]))


def propose(lib, root, extra=(), only=(), skip=()):
    """Print the proposal for root; return the kept skills, or None if a name is unknown or outside the proposal."""
    conf = json.loads(SETUPS.read_text())
    found, names = detect(root, extra)
    why = {n: [s for s in ["base", *found] if n in (conf["base"] if s == "base" else conf["setups"][s]["skills"])] for n in names}
    unknown = [n for n in extra if n not in conf["setups"]] + [n for n in (*only, *skip) if n not in why and n not in ("base", *found)]
    if unknown:
        print("unknown or outside the proposal: " + ", ".join(unknown), file=sys.stderr)
        return None
    only, skip = set(only), set(skip)  # a skill or setup name; a skill is dropped only if all of its origins are skipped
    keep = [n for n in names if (not only or n in only or only & set(why[n])) and n not in skip and not set(why[n]) <= skip]
    found = {s: ev for s, ev in found.items() if s not in skip and any(s in why[n] for n in keep)}
    print(f"Project: {Path(root).resolve()}")
    print("Setups found:" if found else "No setup found: base only.")
    for s, ev in found.items():
        print(f"  {s:22} {', '.join(ev[:2])}" + (f" (+{len(ev) - 2})" if len(ev) > 2 else ""))
    print(f"Proposed skills ({len(keep)}, base first):")
    for n in keep:
        print(f"  {n:34} {', '.join(why[n])}")
    notes = [f"  {s}: {note}" for s in found for note in conf["setups"][s]["plugins"]]
    if notes:
        print("Outside the library (information only, never installed by this script):\n" + "\n".join(notes))
    rest = [s for s in conf["setups"] if s not in found]
    if rest:
        print("Setups not found (add as the task requires: --with NAME): " + ", ".join(rest))
    routable = sum(lib[n]["routable"] for n in keep)
    if routable > MAX_SKILLS:
        print(f"warning: {routable} routable skills proposed (more than {MAX_SKILLS}): remove some with --skip NAME")
    return keep


HOOKS = LIB.parent / "hooks"


def hooks_cmd(dest, copy, stack):
    """Copy the hook scripts and print the settings fragment. Never touches settings.json."""
    for line in (HOOKS / "SHA256SUMS").read_text().splitlines():
        want, rel = line.split(None, 1)
        if hashlib.sha256((HOOKS / rel).read_bytes()).hexdigest() != want:
            print(f"checksum mismatch: hooks/{rel} (review the file, then regenerate SHA256SUMS)", file=sys.stderr)
            return 1
    dest = Path(dest).expanduser().resolve()
    if copy:
        dest.mkdir(parents=True, exist_ok=True)
        for f in [*(HOOKS / "scripts").iterdir(), *(HOOKS / "optional").iterdir()]:
            shutil.copy2(f, dest / f.name)
        print(f"{len(list(dest.iterdir()))} files in {dest} (active scripts and optional/, the latter not wired)", file=sys.stderr)
    for name in ["settings.fragment.json"] + (["settings.fragment.stack.json"] if stack else []):
        frag = (HOOKS / name).read_text().replace("{HOOKS_DIR}", str(dest))
        json.loads(frag)
        print(f"// {name}: merge by hand into settings.json (append to existing arrays, do not replace them)")
        print(frag)
    return 0


def main(argv=None):
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    for cmd in ("detect", "setup"):
        st = sub.add_parser(cmd); st.add_argument("--dir", default="."); st.add_argument("--with", dest="extra", nargs="+", default=[])
        st.add_argument("--only", nargs="+", default=[]); st.add_argument("--skip", nargs="+", default=[])
    st.add_argument("--yes", action="store_true"); st.add_argument("--to")
    ls = sub.add_parser("list"); ls.add_argument("--tag")
    ad = sub.add_parser("add"); ad.add_argument("names", nargs="*"); ad.add_argument("--tag")
    ad.add_argument("--link", action="store_true"); ad.add_argument("--to"); ad.add_argument("--force", action="store_true")
    up = sub.add_parser("update"); up.add_argument("--to")
    rm = sub.add_parser("remove"); rm.add_argument("names", nargs="+"); rm.add_argument("--to"); rm.add_argument("--force", action="store_true")
    hk = sub.add_parser("hooks"); hk.add_argument("--stack", action="store_true"); hk.add_argument("--print", dest="only_print", action="store_true")
    hk.add_argument("--to", default="~/.claude/hooks/skills")
    a = p.parse_args(argv)
    if a.cmd == "hooks":
        return hooks_cmd(a.to, not a.only_print, a.stack)
    lib = library()
    if a.cmd == "list":
        print(f"{len(lib)} skills: a catalogue, not a list to install. For a project, run `skills.py detect`.")
        for n, m in lib.items():
            if not a.tag or a.tag in m["tags"]:
                print(f"{n:18} [{', '.join(m['tags'])}] {m['description'][:90]}")
        return 0
    if a.cmd in ("detect", "setup"):
        if not Path(a.dir).is_dir():
            print(f"directory not found: {a.dir}", file=sys.stderr)
            return 1
        names = propose(lib, a.dir, a.extra, a.only, a.skip)
        if names is None or a.cmd == "detect":
            return 1 if names is None else 0
        dest = target_dir(a.to, a.dir)
        try:
            ok = a.yes or input(f"Install these {len(names)} skills into {dest}? [y/N] ").strip().lower() in ("y", "yes", "o", "oui")
        except EOFError:  # no terminal: an agent must get approval, then pass --yes
            ok = False
        if not ok:
            print("nothing installed (rerun with --yes once the user has approved)")
            return 1
        return main(["add", *names, "--to", str(dest)])  # add without --force: an existing skill is never overwritten
    dest = target_dir(a.to)
    lock = load_lock(dest)
    if a.cmd == "add":
        names = list(a.names) + [n for n, m in lib.items() if a.tag and a.tag in m["tags"]]
        unknown = [n for n in names if n not in lib]
        if unknown or not names:
            print("unknown or nothing to install: " + ", ".join(unknown or ["(no name)"]), file=sys.stderr)
            return 1
        for n in dict.fromkeys(names):
            h = install(n, dest, a.link, a.force)
            if h:
                lock[n] = h
        save_lock(dest, lock)
        # routing depends on the total the model can pick from, not on what was just added;
        # a user-invoked skill (disable-model-invocation) costs no routing
        here = [meta(d) for d in dest.iterdir() if (d / "SKILL.md").exists()]
        routable = sum(m["routable"] for m in here)
        print(f"{len(here)} skills in {dest}, {routable} routable (excluding global skills and plugins)")
        if routable > MAX_SKILLS:
            print(f"warning: more than {MAX_SKILLS} routable skills in this project: model skill selection degrades, remove those the task does not need (skills.py remove NAME)")
        if a.tag:
            print("warning: --tag installs every skill of the tag, even outside the stack; prefer `skills.py detect` then `setup`")
        return 0
    if a.cmd == "remove":
        status = 0
        for n in dict.fromkeys(a.names):
            out = dest / n
            if not (out.exists() or out.is_symlink()):
                print(f"{n}: not installed in {dest}"); status = 1; continue
            kept = "not installed by this script" if n not in lock and not out.is_symlink() else \
                   "modified locally" if n in lock and not out.is_symlink() and digest(out) != lock[n] else ""
            if kept and not a.force:
                print(f"{n}: {kept}, kept (--force to delete)"); status = 1; continue
            shutil.rmtree(out) if out.is_dir() and not out.is_symlink() else out.unlink()
            lock.pop(n, None)
            print(f"{n}: removed from {dest}")
        save_lock(dest, lock)
        return status
    for n, h in lock.items():  # update
        if n not in lib:
            print(f"{n}: not in the library"); continue
        if digest(dest / n) != h:
            print(f"{n}: modified locally, skipped"); continue
        if digest(LIB / n) == h:
            print(f"{n}: up to date"); continue
        lock[n] = install(n, dest, False, True)
    save_lock(dest, lock)
    return 0


if __name__ == "__main__":
    sys.exit(main())
