#!/usr/bin/env python3
"""learn : ajoute une lecon au journal log.md du bundle OKF (format SPEC v0.3 par. 9) ; check : valide le bundle."""
import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

KINDS = {"feedback": "Feedback", "insight": "Insight", "incident": "Incident"}
LINK = re.compile(r"\]\((/?[^)#\s:]+\.md)(?:#[^)]*)?\)")
RESERVED = ("index.md", "log.md")


def project_root():
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return Path(out.stdout.strip()) if out.returncode == 0 else Path.cwd()


def frontmatter(path):
    m = re.match(r"\A---\n(.*?)\n---\n", path.read_text(), re.S)
    return m.group(1) if m else None


def learn(bundle, kind, text):
    text = " ".join(text.split())
    if kind not in KINDS or not text:
        sys.exit("kind invalide ou texte vide")
    log = bundle / "log.md"
    if not log.exists():
        sys.exit(f"{log} introuvable : creer le bundle (skill okf-bundle)")
    entry = f"* **{KINDS[kind]}**: {text}"
    head = f"## {date.today()}"
    lines = log.read_text().rstrip("\n").split("\n")
    if head in lines:  # une entree de plus dans la section du jour (en fin de section)
        i = lines.index(head) + 1
        while i < len(lines) and not lines[i].startswith("## "):
            i += 1
        while lines[i - 1] == "":
            i -= 1
        lines.insert(i, entry)
    else:  # nouvelle section, la plus recente en premier, apres le titre
        i = next((n for n, l in enumerate(lines) if l.startswith("## ")), len(lines))
        lines[i:i] = [head, entry, ""] if i < len(lines) else ["", head, entry]
    log.write_text("\n".join(lines).rstrip("\n") + "\n")
    print(f"ajoute a {log}")


def check(bundle):
    root = bundle / "index.md"
    errors = []
    fm = frontmatter(root) if root.exists() else None
    if not fm or not re.search(r'^okf_version:\s*"[^"]+"\s*$', fm, re.M):
        errors.append('index.md racine : okf_version manquant ou sans guillemets (okf_version: "0.3")')
    if fm and re.search(r"^licence:", fm, re.M):
        errors.append("index.md racine : cle `licence` inconnue, ecrire `license`")
    for path in sorted(bundle.rglob("*.md")):
        rel = path.relative_to(bundle)
        fm = frontmatter(path)
        if path.name in RESERVED:
            if fm and path != root:
                errors.append(f"{rel} : fichier reserve sans frontmatter (SPEC par. 8 et 9)")
        elif not (fm and re.search(r"^type:\s*\S", fm, re.M)):
            errors.append(f"{rel} : champ type manquant (fichier ignore par les consommateurs)")
        if fm and re.search(r"^generated:", fm, re.M) and not re.search(r"by:\s*\S", fm):
            errors.append(f"{rel} : generated sans by")
        for target in LINK.findall(path.read_text()):
            dest = bundle / target[1:] if target.startswith("/") else path.parent / target
            if not dest.exists():
                errors.append(f"{rel} : lien casse {target}")
    print("\n".join(errors) or "ok")
    return 1 if errors else 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--bundle", type=Path, default=None, help="defaut : <racine git>/.claude/knowledge")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    l = sub.add_parser("learn")
    l.add_argument("--kind", required=True)
    l.add_argument("--text", required=True)
    a = p.parse_args()
    bundle = a.bundle or project_root() / ".claude" / "knowledge"
    if not bundle.is_dir():
        sys.exit(f"bundle introuvable : {bundle}")
    sys.exit(check(bundle)) if a.cmd == "check" else learn(bundle, a.kind, a.text)
