#!/usr/bin/env python3
"""learn : ajoute une lecon au journal OKF du projet ; check : valide le bundle (OKF v0.3, controles de base)."""
import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

KINDS = ("feedback", "insight", "incident")
LINK = re.compile(r"\]\((/?[^)#\s:]+\.md)(?:#[^)]*)?\)")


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
    log.write_text(log.read_text().rstrip("\n") + f"\n- {date.today()} [{kind}] {text}\n")
    print(f"ajoute a {log}")


def check(bundle):
    root = bundle / "index.md"
    errors = []
    fm = frontmatter(root) if root.exists() else None
    if not fm or not re.search(r"^okf_version:", fm, re.M):
        errors.append("index.md racine : okf_version manquant")
    for path in sorted(bundle.rglob("*.md")):
        rel = path.relative_to(bundle)
        fm = frontmatter(path)
        if path != root and not (fm and re.search(r"^type:\s*\S", fm, re.M)):
            errors.append(f"{rel} : champ type manquant (fichier ignore par les consommateurs)")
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
