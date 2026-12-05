# Source

- Depot : https://github.com/vercel/next.js (licence MIT, fichier license.md a la racine du depot, copie ici en LICENSE ; copyright 2025 Vercel, Inc. ; skill officiel de l'equipe Next.js)
- Commit epingle : 51b0760161feed544c10b83d4b4400088b159745
- Chemin d'origine : skills/next-performance
- Lu en entier le 2026-12-05 avant import : SKILL.md, seul fichier du dossier. Verifie : aucun script, aucun hook, aucune telemetrie, aucun Unicode invisible, aucun texte d'annulation d'instructions. Execution : le skill fait lancer la commande locale `next experimental-request-insights list` / `get` sur le serveur de developpement en cours, et demande l'accord avant d'ajouter `experimental.requestInsights: true` dans `next.config` puis de relancer le serveur. Pilotage editeur releve puis retire : installation d'un autre skill Vercel par `npx skills add` (telechargement et execution d'un paquet npm).
- Modifications : ligne `tags: frontend` ajoutee au frontmatter ; description repliee (bloc YAML `>` sur 4 lignes) remise sur une seule ligne entre guillemets, texte inchange (le lecteur de frontmatter de skills.py ne lit que la premiere ligne) ; dans "Route the bottleneck", puce "Browser", la phrase "If unavailable, ask before installing it:" et le bloc `npx skills add vercel/next.js --skill next-bundle-optimizer` sont remplaces par "if it is available." ; LICENSE ajoute depuis license.md de la racine du depot. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - Renvoie au skill `next-bundle-optimizer`, absent de la bibliotheque : sans lui, mesurer le JavaScript client avec les outils du navigateur.
  - La description est directive ("load as the first step, before measuring anything yourself") : declenchement large sur toute lenteur d'une app Next.js, garde tel quel (seule la ligne d'installation devait changer).
  - Par defaut le skill diagnostique et ne modifie le code que sur demande explicite.
- Poids : SKILL.md 1 511 caracteres ; aucune annexe.
