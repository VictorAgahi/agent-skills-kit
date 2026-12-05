#!/usr/bin/env python3
"""Mesures de la bibliotheque (reproductibles, bibliotheque standard seulement).

  measure.py footprint            poids fixe des descriptions : tout le catalogue contre la liste de detect
  measure.py prompts DIR          ecrit les prompts de l'essai de selection (catalogue complet contre liste de detect)
  measure.py score DIR            note les reponses DIR/<condition>-<n>.json ({"t1": ["skill", ...], ...})

Le poids est un compte de caracteres ; 4 caracteres par token est une approximation, pas une mesure.
L'essai de selection ne mesure que le choix d'un skill a partir des descriptions, avec peu de taches : un ordre de grandeur."""
import json
import sys
from pathlib import Path

import skills

ROOT = Path(__file__).resolve().parent
# id: (tache, setups a --with en plus du socle, skills acceptables)
TASKS = {
    "t1": ("L'image Docker de notre API pese 1,8 Go et le build est lent : la reduire.", ["infra-docker", "backend"], {"docker-build-strategies"}),
    "t2": ("Ecrire les regles RLS de la table orders dans Supabase.", ["postgres", "backend"], {"supabase-postgres-best-practices"}),
    "t3": ("Relire ce workflow GitHub Actions : il utilise pull_request_target avec un checkout de la PR.", ["github-actions"], {"gha-security-review"}),
    "t4": ("La CI dure 25 minutes et coute cher : reduire la duree.", ["github-actions", "ci-efficiency"], {"github-actions-efficiency"}),
    "t5": ("Ce composable Compose se recompose trop souvent : trouver pourquoi.", ["android-compose"], {"compose-performance"}),
    "t6": ("Ajouter un formulaire Angular avec des signaux.", ["angular", "frontend"], {"angular-developer"}),
    "t7": ("Ecrire un manifeste Kubernetes durci pour ce service.", ["kubernetes"], {"kubernetes-skill"}),
    "t8": ("Implementer la fonction de remise en TDD : un test rouge, puis le code.", ["backend"], {"tdd"}),
    "t9": ("La page plante parfois en production : trouver la cause racine.", ["backend"], {"diagnosing-bugs"}),
    "t10": ("Auditer l'accessibilite de ce formulaire : contraste, clavier, lecteurs d'ecran.", ["frontend", "frontend-quality"], {"better-accessibility"}),
    "t11": ("Definir le contrat de notre API REST : pagination, erreurs, versionnage.", ["backend", "api-design"], {"api-and-interface-design"}),
    "t12": ("Ecrire un ADR pour le choix de la base de donnees.", ["architecture"], {"adr"}),
    "t13": ("Mettre en place les releases automatiques avec release-please.", ["release-please", "github-actions"], {"release-please"}),
    "t14": ("Ameliorer le LCP de cette page Next.js.", ["nextjs", "frontend"], {"next-performance", "web-perf"}),
    "t15": ("Ajouter des metriques Prometheus et des alertes a ce service.", ["prometheus", "performance"], {"prometheus", "observability-and-instrumentation"}),
    "t16": ("Retenir pour la suite : le port local du service est 8080.", [], {"learn"}),
}


def listing(names, lib):
    return "\n".join(f"- {n}: {lib[n]['description']}" for n in names)


def weight(names, lib):
    return sum(len(n) + len(lib[n]["description"]) for n in names)


def detect_names(conf, setups):
    return list(dict.fromkeys(conf["base"] + [n for s in setups for n in conf["setups"][s]["skills"]]))


def main(argv):
    lib = {n: m for n, m in skills.library().items() if m["routable"]}
    conf = json.loads((ROOT / "setups.json").read_text())
    if argv[0] == "footprint":
        full = weight(lib, lib)
        print(f"catalogue complet : {len(lib)} skills, {full} caracteres (environ {full // 4} tokens a 4 car./token)")
        sizes = [weight(detect_names(conf, t[1]), lib) for t in TASKS.values()]
        n = [len(detect_names(conf, t[1])) for t in TASKS.values()]
        print(f"liste detect, {len(TASKS)} taches : {min(n)} a {max(n)} skills, {min(sizes)} a {max(sizes)} caracteres (moyenne {sum(sizes) // len(sizes)}, environ {sum(sizes) // len(sizes) // 4} tokens)")
        print(f"rapport moyen : {full / (sum(sizes) / len(sizes)):.1f} fois moins avec detect")
    elif argv[0] == "prompts":
        out = Path(argv[1])
        out.mkdir(parents=True, exist_ok=True)
        head = ("Tu choisis des skills pour un agent de code. Pour chaque tache, donne le ou les skills de la liste ci-dessous a charger "
                "(un ou deux au plus, ou aucun si aucun ne convient). Reponds uniquement avec du JSON : {\"t1\": [\"nom\"], ...}. "
                "N'utilise aucun outil et ne lis aucun fichier : reponds depuis ce texte seulement.\n\nSkills disponibles :\n")
        head = head.replace("Pour chaque tache", "Pour la tache")
        for i, t in TASKS.items():  # meme prompt dans les deux conditions : seule la liste de skills change
            for cond, names in (("catalogue", list(lib)), ("detect", detect_names(conf, t[1]))):
                (out / f"{cond}-{i}.txt").write_text(head + listing(names, lib) + f"\n\nTache :\n{i}: {t[0]}")
    elif argv[0] == "score":
        for f in sorted(Path(argv[1]).glob("*.json")):
            ans = json.loads(f.read_text())
            hit = sum(bool(set(ans.get(i, [])) & t[2]) for i, t in TASKS.items())
            extra = sum(len(set(ans.get(i, [])) - t[2]) for i, t in TASKS.items())
            print(f"{f.stem}: {hit}/{len(TASKS)} taches avec un bon skill, {extra} skills en trop au total")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["help"]))
