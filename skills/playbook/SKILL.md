---
name: playbook
description: Executer une tache repetitive du projet en suivant un playbook a contrat explicite (entrees exactes, a ne pas charger, un seul check pass/fail) dans .claude/knowledge/playbooks/. Utiliser quand la tache correspond a un playbook, ou pour en ecrire un a partir du modele.
tags: general, process
---

# Suivre (ou ecrire) un playbook

Un playbook est un contrat d'etape (methode ICM, skill `icm-architect`) : il dit quoi lire, quoi ne pas lire, quoi faire, et un seul check.

1. Chercher le playbook dans `.claude/knowledge/playbooks/index.md`. Aucun : proposer d'en ecrire un a partir de `templates/playbook.md` de la bibliotheque de skills (ne pas en creer pour une tache faite une seule fois).
2. Lire uniquement les chemins listes sous "Entrees". Ne pas charger ce que "Ne PAS charger" exclut. Une entree manquante ou vide : s'arreter et dire laquelle.
3. Recopier la checklist dans la reponse ; cocher `[x]` seulement ce qui est verifie, avec la preuve (sortie de commande, code HTTP, diff). "Avant" : tout cocher avant d'ecrire ou de modifier quoi que ce soit.
4. Le check de "Done quand" est unique et concret (une personne, un script ou un petit modele, jamais un vague "relire"). S'il n'est pas fait par une personne, ecrire `check.md` a cote de la sortie, premiere ligne `pass` ou `fail: <raison>`. Sur `fail`, s'arreter : ne pas enchainer sur l'etape suivante.
5. Statut d'une tache = ce qui existe sur disque + les `check.md`, pas la memoire de la conversation.
6. Ne pas dire "termine" tant que chaque ligne de "Done quand" n'est pas verifiee ; une ligne impossible a verifier est annoncee telle quelle.
7. Une etape manquait : corriger le playbook (skill `learn`).
8. Un processus qui se repete avec plusieurs etapes a checks et dossiers de sortie : voir le skill `icm-architect`.
