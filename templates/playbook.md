---
type: playbook
title: <Titre de la tache>
description: <Une phrase : quoi, pour qui, dans quel etat on termine>
tags: []
generated: { by: "human:<id>", at: "<AAAA-MM-JJTHH:MM:SSZ>" }
---

## Entrees
- A lire (cette fois) : `<chemin exact>`
- Reference (a chaque fois) : `<chemin exact>`

Ne PAS charger : <ce qu'un agent trop zele irait lire a tort : autres playbooks, tout le dossier de reference>.

## Avant
- [ ] Une entree manquante ou vide : s'arreter et dire laquelle.
- [ ] <Condition ou accord a obtenir avant d'agir>

## Faire
- [ ] <Etape, avec la commande exacte, lancee depuis la racine du projet>

## Done quand
- [ ] **Check unique** : <un acte concret : une personne lit X / `<script>` confirme Y>. Si ce n'est pas une personne, ecrire `check.md` a cote de la sortie : premiere ligne `pass` ou `fail: <raison>` ; sur `fail`, s'arreter.
- [ ] Documentation et journal a jour ; commit valide (avec l'accord de l'utilisateur).
