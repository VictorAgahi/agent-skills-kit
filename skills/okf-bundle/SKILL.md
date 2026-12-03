---
name: okf-bundle
description: Creer ou etendre la base de connaissance d'un projet au format Open Knowledge Format (OKF v0.3, Google Cloud) dans .claude/knowledge - index racine, documents a en-tete type, liens, journal. Utiliser pour documenter un projet pour des agents.
tags: general, knowledge
---

# Bundle OKF d'un projet

Un bundle = un dossier de fichiers Markdown a en-tete YAML. Emplacement : `.claude/knowledge/`.

- `index.md` racine : en-tete `okf_version: 0.3`, `title`, `description`, `licence` ; corps = liste de liens vers les documents.
- Chaque document : en-tete avec **`type`** (seul champ obligatoire ; sans lui le fichier est ignore), et si utile `title`, `description`, `tags`, `timestamp` (RFC 3339), `resource`, `superseded_by`. Champs perso : prefixe `x-`.
- Liens Markdown ordinaires : `/chemin.md` part de la racine du bundle, un autre chemin part du dossier du fichier.
- `log.md` : journal chronologique des lecons (alimente par le skill `learn`).
- Un fait = un document court ; la verite longue reste dans la doc du projet, le bundle la resume et y renvoie.
- Aucun secret, jamais.

Demarrer : copier `templates/okf-bundle/` de la bibliotheque, adapter, puis `python3 .claude/skills/learn/scripts/evolve.py check`.
Reserve : cette description vient de documents secondaires sur OKF v0.3, pas de la specification normative ; la confronter a la spec officielle (GoogleCloudPlatform/knowledge-catalog, dossier `okf`) en cas de doute.
