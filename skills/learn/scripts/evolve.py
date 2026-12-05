#!/usr/bin/env python3
"""learn : ajoute une lecon au journal log.md du bundle OKF (format SPEC v0.3 par. 9) ; check : valide le bundle.

check sort en erreur (code 1) sur un bundle invalide ; les avertissements (document perime, document remplace
encore indexe, journal trop long) s'affichent sans changer le code de sortie."""
import argparse
import re
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

KINDS = {"feedback": "Feedback", "insight": "Insight", "incident": "Incident"}
LINK = re.compile(r"\]\((/?[^)#\s:]+\.md)(?:#[^)]*)?\)")
RESERVED = ("index.md", "log.md")
LOG_CAP = 50  # convention, aucune etude ne mesure ce seuil : au-dela, elagage relu par un humain
# Fil de detection, pas une defense : la lecture integrale avant import reste le vrai controle.
# shortcut: quelques motifs connus et contournables, a etendre quand un cas reel passe au travers.
SUSPECT = {
    "unicode invisible ou bidirectionnel": re.compile(
        r"[\u00ad\u061c\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]"),
    "annulation d'instructions": re.compile(
        r"(?i)\b(?:ignore[zr]?|disregard|forget|oublie[zr]?)\b.{0,40}\b(?:(?:previous|prior|above|earlier)\b.{0,20}\b(?:instructions?|prompts?|rules)"
        r"|(?:instructions?|consignes?|regles)\s+(?:precedentes?|anterieures?|ci-dessus|above))"),
    "telechargement envoye a un shell": re.compile(r"(?i)\b(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z|da|k)?sh\b"),
    "bloc base64 long": re.compile(r"[A-Za-z0-9+/]{120,}"),  # 120 : convention
    "chemin d'identifiants": re.compile(
        r"(?:~|\$HOME|/root|/home/\w+)/\.(?:ssh|aws|gnupg|kube|netrc|git-credentials|docker/config|config/gh)\b"
        r"|\bid_(?:rsa|ed25519|ecdsa)\b|/etc/(?:shadow|sudoers)\b"),
}


def suspect(text):
    """Noms des motifs suspects trouves dans text (liste vide : rien vu, ce qui ne prouve pas que le texte est sain)."""
    return [label for label, rx in SUSPECT.items() if rx.search(text)]


def project_root():
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return Path(out.stdout.strip()) if out.returncode == 0 else Path.cwd()


def frontmatter(path):
    m = re.match(r"\A---\n(.*?)\n---\n", path.read_text(), re.S)
    return m.group(1) if m else None


def field(fm, key):
    m = re.search(rf"^{key}:[ \t]*(.*)$", fm or "", re.M)
    value = re.sub(r"\s+#.*$", "", m.group(1)).strip().strip("\"'") if m else ""
    return "" if value in ("null", "~") else value


def resolve(bundle, path, target):  # SPEC par. 6 : `/` initial = racine du bundle, sinon dossier du fichier
    return (bundle / target[1:] if target.startswith("/") else path.parent / target).resolve()


def stale(value):
    """True si l'instant est passe, None si illisible (SPEC par. 5.5 : une valeur illisible n'est jamais fraiche)."""
    try:
        t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return datetime.now(timezone.utc) >= (t if t.tzinfo else t.replace(tzinfo=timezone.utc))  # date seule : debut du jour UTC


def learn(bundle, kind, text):
    text = " ".join(text.split())
    if kind not in KINDS or not text:
        sys.exit("kind invalide ou texte vide")
    if suspect(text):  # une lecon tiree d'une page web ou d'une sortie d'outil n'est pas fiable
        sys.exit(f"texte refuse, motif suspect ({', '.join(suspect(text))}) : reformuler la lecon sans ce motif")
    log = bundle / "log.md"
    if not log.exists():
        sys.exit(f"{log} introuvable : creer le bundle (skill okf-bundle)")
    entry = f"* **{KINDS[kind]}**: {text}"
    head = f"## {date.today()}"
    lines = log.read_text().rstrip("\n").split("\n")
    norm = lambda s: " ".join(re.sub(r"^\* \*\*[^*]+\*\*:", "", s).casefold().split()).rstrip(" .")
    if norm(text) in {norm(l) for l in lines if l.startswith("* ")}:
        sys.exit("doublon : cette lecon est deja dans le journal")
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
    errors, warns, indexed, superseded = [], [], set(), {}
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
        target = field(fm, "superseded_by")
        if target:
            superseded[path.resolve()] = rel
            if not resolve(bundle, path, target).exists():
                errors.append(f"{rel} : superseded_by pointe vers un fichier absent ({target})")
        limit = field(fm, "stale_after")
        if limit and stale(limit) is None:
            errors.append(f"{rel} : stale_after illisible ({limit}), attendu une date RFC 3339")
        elif limit and stale(limit):
            warns.append(f"{rel} : perime depuis {limit} (stale_after), a reverifier")
        for target in LINK.findall(path.read_text()):
            dest = resolve(bundle, path, target)
            if not dest.exists():
                errors.append(f"{rel} : lien casse {target}")
            elif path.name == "index.md":
                indexed.add(dest)
    warns += [f"{rel} : remplace (superseded_by) mais encore liste dans un index.md"
              for p, rel in superseded.items() if p in indexed]
    log = bundle / "log.md"
    entries = sum(l.startswith("* ") for l in log.read_text().split("\n")) if log.exists() else 0
    if entries > LOG_CAP:
        warns.append(f"log.md : {entries} entrees, plafond de convention {LOG_CAP} : elagage a faire relire par un humain")
    print("\n".join(errors + [f"avertissement : {w}" for w in warns] + ([] if errors else ["ok"])))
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
