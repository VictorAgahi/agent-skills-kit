---
name: okf-bundle
description: Creer ou etendre la base de connaissance d'un projet au format Open Knowledge Format (OKF v0.3, Google Cloud) dans .claude/knowledge - index racine, documents a en-tete type, liens, journal. Utiliser pour documenter un projet pour des agents.
tags: general, knowledge
---

# Bundle OKF d'un projet

Un bundle = un dossier de fichiers Markdown a en-tete YAML (OKF v0.3). Emplacement : `.claude/knowledge/`. Source normative : https://github.com/open-knowledge-format/open-knowledge-format (`SPEC.md`, verifie sur le commit `527e81a`, 2026-11-18). L'ancien depot `GoogleCloudPlatform/open-knowledge-format` est deprecie (v0.2) et le dossier `okf/` de `GoogleCloudPlatform/knowledge-catalog` est fige en v0.2 : ne pas s'y fier.

- **`index.md` racine** : en-tete `okf_version: "0.3"` (chaine entre guillemets), `title`, `description` (une phrase : portee et quand l'utiliser), `license` (SPDX, ex. `UNLICENSED`). Corps : sections `# Titre` et entrees `* [Titre](/chemin.md) - description du concept`.
- **`index.md` d'un sous-dossier** et **`log.md`** : fichiers reserves, **sans frontmatter** (jamais des concepts).
- **`log.md`** : `# Titre`, puis sections `## AAAA-MM-JJ` (la plus recente en premier), entrees `* **Update**: texte`.
- **Concept** : un `.md` a en-tete avec **`type`** (seul champ obligatoire ; sinon le fichier est ignore). Facultatifs : `title`, `description` (alimente les index), `tags`, `resource`, `generated: { by: <producteur>/<version>, at: "<RFC 3339>" }` (remplace `timestamp` depuis v0.2), `verified`, `status`, `superseded_by`, `stale_after`. Acteurs : `<producteur>/<version>` pour un outil, `human:<id>` pour une personne. Cles perso : prefixe `x-`.
- **Liens** Markdown ordinaires : `/chemin.md` part de la racine du bundle, un chemin sans `/` part du dossier du fichier.
- Un fait = un document court ; la verite longue reste dans la doc du projet. Aucun secret, jamais.

Demarrer : copier `templates/okf-bundle/`, adapter, puis `python3 .claude/skills/learn/scripts/evolve.py check`.
