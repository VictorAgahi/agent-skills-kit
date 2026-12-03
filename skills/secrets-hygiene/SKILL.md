---
name: secrets-hygiene
description: Regles zero secret pour tout projet - ne jamais afficher, committer ni passer en argument visible un token, mot de passe ou cle ; utiliser sops + age ou le gestionnaire du projet. Utiliser avant de manipuler une credential, un .env ou un state.
tags: general, security
---

# Zero secret

- Jamais dans le depot, la sortie, un commit, un log, une URL ni un argument de commande visible (`ps`).
- Stockage : fichiers `*.sops.*` (sops + age) ou le gestionnaire du projet ; `.gitignore` couvre `.env`, `*.tfstate*`, cles, `*.dec.*`.
- Lire sans afficher : `sops -d --extract '["CLE"]' fichier | commande` ; `--extract` n'ecrit pas de retour a la ligne.
- Creer sans afficher : generer la valeur, la chiffrer par un tube (`sops -e --filename-override <chemin> /dev/stdin`), verifier uniquement les noms de cles et la longueur.
- C'est l'utilisateur qui saisit les secrets qu'il possede ; l'agent n'en invente pas pour un service tiers.
- Une valeur affichee par erreur est consideree comme compromise : la renouveler.
- Rotation : l'ancienne valeur doit etre refusee et la nouvelle acceptee avant de conclure.
