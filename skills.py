#!/usr/bin/env python3
"""Installe des skills de la bibliotheque dans un projet.

  skills.py list [--tag T]                lister (nom, tags, description)
  skills.py add NOM... [--tag T] [--link] [--to DIR] [--force]
  skills.py update [--to DIR]             remet a jour les skills copies et non modifies localement
  skills.py detect [--dir DIR] [--with SETUP...]   lecture seule : setups de setups.json reconnus dans DIR, skills proposes
  skills.py setup [--dir DIR] [--with SETUP...] [--only NOM...] [--skip NOM...] [--yes] [--to DIR]
                                          meme proposition, puis installation (comme add) apres confirmation
  skills.py hooks [--stack] [--print] [--to DIR]   verifie hooks/SHA256SUMS, copie les scripts (defaut ~/.claude/hooks/skills),
                                          imprime le fragment de reglages ; n'ecrit jamais dans settings.json
Par defaut : copie dans <racine git>/.claude/skills, suivi dans .skills-lock.json (hash de chaque skill)."""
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
MAX_SKILLS = 12  # convention par projet, pas un optimum mesure : au-dela, le choix du modele se degrade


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


def _deps(path):  # package.json : ensemble des noms de dependances (cle npm) ; autres manifestes : texte brut (cle deps)
    try:
        text = path.read_text(errors="replace")
        if path.name != "package.json":
            return text
        pkg = json.loads(text)
        return {k for sec in ("dependencies", "devDependencies", "peerDependencies") for k in pkg.get(sec) or {}}
    except (OSError, ValueError, AttributeError):
        return ""


def detect(root, extra=()):
    """Setups de setups.json reconnus dans root (nom -> preuves) et skills proposes (socle d'abord, sans doublon)."""
    conf, root, paths = json.loads(SETUPS.read_text()), Path(root), []
    # shortcut: racine et deux niveaux de dossiers (apps/x/), a creuser si un monorepo plus profond passe au travers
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
        ev = ["demande par --with"] if name in extra else []
        ev += [p for pat in s["detect"].get("files", []) for p in hits(pat)]
        ev += [f"{dep} dans {p}" for dep in s["detect"].get("npm", []) for p, m in manifests.items() if isinstance(m, set) and dep in m]
        # shortcut: mot entier dans le texte (commentaires compris), a remplacer par une lecture du format si un faux positif gene
        ev += [f"{dep} dans {p}" for dep in s["detect"].get("deps", []) for p, m in manifests.items()
               if isinstance(m, str) and re.search(rf"(?i)(?<![\w-]){re.escape(dep)}(?![\w-])", m)]
        if ev:
            found[name] = list(dict.fromkeys(ev))
    return found, list(dict.fromkeys(conf["base"] + [n for s in found for n in conf["setups"][s]["skills"]]))


def propose(lib, root, extra=(), only=(), skip=()):
    """Affiche la proposition pour root ; rend les skills retenus, ou None si un nom est inconnu ou hors proposition."""
    conf = json.loads(SETUPS.read_text())
    found, names = detect(root, extra)
    why = {n: [s for s in ["base", *found] if n in (conf["base"] if s == "base" else conf["setups"][s]["skills"])] for n in names}
    unknown = [n for n in extra if n not in conf["setups"]] + [n for n in (*only, *skip) if n not in why and n not in ("base", *found)]
    if unknown:
        print("inconnu ou hors proposition : " + ", ".join(unknown), file=sys.stderr)
        return None
    only, skip = set(only), set(skip)  # un nom de skill ou de setup ; un skill ne tombe que si toutes ses origines sont ecartees
    keep = [n for n in names if (not only or n in only or only & set(why[n])) and n not in skip and not set(why[n]) <= skip]
    found = {s: ev for s, ev in found.items() if s not in skip and any(s in why[n] for n in keep)}
    print(f"Projet : {Path(root).resolve()}")
    print("Setups retenus :" if found else "Aucun setup reconnu : socle seul.")
    for s, ev in found.items():
        print(f"  {s:22} {', '.join(ev[:2])}" + (f" (+{len(ev) - 2})" if len(ev) > 2 else ""))
    print(f"Skills proposes ({len(keep)}, socle d'abord) :")
    for n in keep:
        print(f"  {n:34} {', '.join(why[n])}")
    notes = [f"  {s} : {note}" for s in found for note in conf["setups"][s]["plugins"]]
    if notes:
        print("Hors bibliotheque (information, jamais installe par ce script) :\n" + "\n".join(notes))
    rest = [s for s in conf["setups"] if s not in found]
    if rest:
        print("Setups non retenus (a ajouter selon la tache : --with NOM) : " + ", ".join(rest))
    routable = sum(lib[n]["routable"] for n in keep)
    if routable > MAX_SKILLS:
        print(f"avertissement: {routable} skills routables proposes (plus de {MAX_SKILLS}) : en retirer avec --skip NOM")
    return keep


HOOKS = LIB.parent / "hooks"


def hooks_cmd(dest, copy, stack):
    """Copie les scripts de hooks et imprime le fragment de reglages. Ne touche jamais a settings.json."""
    for line in (HOOKS / "SHA256SUMS").read_text().splitlines():
        want, rel = line.split(None, 1)
        if hashlib.sha256((HOOKS / rel).read_bytes()).hexdigest() != want:
            print(f"somme differente : hooks/{rel} (relire le fichier, puis regenerer SHA256SUMS)", file=sys.stderr)
            return 1
    dest = Path(dest).expanduser().resolve()
    if copy:
        dest.mkdir(parents=True, exist_ok=True)
        for f in [*(HOOKS / "scripts").iterdir(), *(HOOKS / "optional").iterdir()]:
            shutil.copy2(f, dest / f.name)
        print(f"{len(list(dest.iterdir()))} fichiers dans {dest} (scripts actifs et optional/, ces derniers non branches)", file=sys.stderr)
    for name in ["settings.fragment.json"] + (["settings.fragment.stack.json"] if stack else []):
        frag = (HOOKS / name).read_text().replace("{HOOKS_DIR}", str(dest))
        json.loads(frag)
        print(f"// {name} : a fusionner a la main dans settings.json (ajouter aux tableaux existants, ne pas les remplacer)")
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
    hk = sub.add_parser("hooks"); hk.add_argument("--stack", action="store_true"); hk.add_argument("--print", dest="only_print", action="store_true")
    hk.add_argument("--to", default="~/.claude/hooks/skills")
    a = p.parse_args(argv)
    if a.cmd == "hooks":
        return hooks_cmd(a.to, not a.only_print, a.stack)
    lib = library()
    if a.cmd == "list":
        print(f"{len(lib)} skills : catalogue, pas une liste a installer. Pour un projet, lancer `skills.py detect`.")
        for n, m in lib.items():
            if not a.tag or a.tag in m["tags"]:
                print(f"{n:18} [{', '.join(m['tags'])}] {m['description'][:90]}")
        return 0
    if a.cmd in ("detect", "setup"):
        if not Path(a.dir).is_dir():
            print(f"dossier introuvable : {a.dir}", file=sys.stderr)
            return 1
        names = propose(lib, a.dir, a.extra, a.only, a.skip)
        if names is None or a.cmd == "detect":
            return 1 if names is None else 0
        dest = target_dir(a.to, a.dir)
        try:
            ok = a.yes or input(f"Installer ces {len(names)} skills dans {dest} ? [o/N] ").strip().lower() in ("o", "oui", "y", "yes")
        except EOFError:  # pas de terminal : un agent doit obtenir l'accord puis passer --yes
            ok = False
        if not ok:
            print("rien installe (relancer avec --yes une fois l'accord de l'utilisateur obtenu)")
            return 1
        return main(["add", *names, "--to", str(dest)])  # add sans --force : un skill deja present n'est jamais ecrase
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
        # c'est le total charge qui compte pour le routage, pas ce qu'on vient d'ajouter
        total = sum((d / 'SKILL.md').exists() for d in dest.iterdir())
        print(f"{total} skills dans {dest} (hors skills globaux et plugins)")
        if total > MAX_SKILLS:
            print(f"avertissement: plus de {MAX_SKILLS} skills dans ce projet : le choix du modele se degrade, retirer ceux qui ne servent pas la tache")
        if a.tag:
            print("avertissement: --tag installe tous les skills du tag, meme hors pile ; preferer `skills.py detect` puis `setup`")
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
