---
name: playbook
description: Executer une tache repetitive du projet en suivant une checklist avec definition of done (playbooks dans .claude/knowledge/playbooks/). Utiliser quand la tache correspond a un playbook, ou pour en ecrire un a partir du modele.
tags: general, process
---

# Suivre (ou ecrire) un playbook

1. Chercher le playbook dans `.claude/knowledge/playbooks/index.md`. Aucun : proposer d'en ecrire un a partir de `templates/playbook.md` de la bibliotheque de skills.
2. Recopier la checklist dans la reponse ; cocher `[x]` seulement ce qui est verifie, avec la preuve (sortie de commande, code HTTP, diff).
3. "Avant" : tout cocher avant d'ecrire ou de modifier quoi que ce soit.
4. Ne pas dire "termine" tant que chaque ligne de "Done quand" n'est pas verifiee ; une ligne impossible a verifier est annoncee telle quelle.
5. Une etape manquait : corriger le playbook (skill `learn`).
