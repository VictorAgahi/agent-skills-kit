---
name: learn
description: Corriger la connaissance d'un projet apres une erreur - une ligne au journal du bundle OKF (.claude/knowledge), correction du seul passage fautif, validation. Utiliser des qu'on te corrige, qu'on te demande de retenir un fait, ou apres un incident reel ; pour une decouverte faite seul, proposer la ligne et attendre l'accord.
tags: general, knowledge
---

# Apprendre et corriger la connaissance

Prerequis : le projet a un bundle OKF dans `.claude/knowledge/` (sinon : skill `okf-bundle`).

1. Enregistrer (une ligne, sans secret) :
   ```bash
   python3 .claude/skills/learn/scripts/evolve.py learn --kind feedback --text "Phrase courte et precise"
   ```
   `--kind` : `feedback` (correction explicite de l'utilisateur) et `incident` (test ou incident reel) s'ecrivent directement. `insight` (decouverte) repose sur ta seule evaluation : montrer la ligne a l'utilisateur et attendre son accord avant d'ecrire. Le script refuse un doublon et un texte a motif suspect (injection) : reformuler, ne pas contourner.
2. Corriger le document concerne du bundle (le journal ne remplace pas la correction) : modifier seulement le passage fautif, ne jamais regenerer un document entier. Un fait remplace : `status: deprecated` et `superseded_by: <chemin du remplacant>` sur l'ancien, qui sort de l'index.
3. Valider : `python3 .claude/skills/learn/scripts/evolve.py check`. Une erreur se corrige ; un avertissement (document perime, document remplace encore indexe, journal trop long) se signale a l'utilisateur.
4. Lecon durable : la reporter dans `AGENTS.md`/`CLAUDE.md` seulement si un agent ne peut pas la decouvrir seul (commande, outil non standard, regle maison), en une ligne, avec l'accord de l'utilisateur et en fin de session (ces fichiers sont dans le prefixe charge a chaque tour).
5. Journal au-dela de 50 entrees (plafond de convention, signale par `check`) : elagage relu par un humain. Les lecons durables deviennent des documents types, les entrees remplacees sont marquees, aucun modele ne reecrit le fichier entier.
6. Committer avec l'accord de l'utilisateur.
