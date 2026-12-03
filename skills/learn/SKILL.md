---
name: learn
description: Boucle d'auto-amelioration d'un projet - enregistrer une correction de l'utilisateur ou une decouverte d'architecture dans la base de connaissance OKF du projet (.claude/knowledge), puis valider le bundle. Utiliser des qu'on te corrige, apres un incident ou quand un fait important est decouvert.
tags: general, knowledge
---

# Apprendre et corriger la connaissance

Prerequis : le projet a un bundle OKF dans `.claude/knowledge/` (sinon : skill `okf-bundle`).

1. Enregistrer (une ligne, sans secret) :
   ```bash
   python3 .claude/skills/learn/scripts/evolve.py learn --kind feedback --text "Phrase courte et precise"
   ```
   `--kind` : `feedback` (correction), `insight` (decouverte), `incident`.
2. Corriger le document concerne du bundle (le journal ne remplace pas la correction). Un fait remplace : `superseded_by` sur l'ancien.
3. Valider : `python3 .claude/skills/learn/scripts/evolve.py check`.
4. Lecon durable : la reporter aussi dans `AGENTS.md`/`CLAUDE.md` du projet.
5. Committer avec l'accord de l'utilisateur.
