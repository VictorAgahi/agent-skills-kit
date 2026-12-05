# Source

- Depot : https://github.com/vercel-labs/agent-skills (licence MIT declaree dans le README seulement, aucun fichier LICENSE dans le depot ; texte cite dans NOTICE)
- Commit epingle : 5a37a6329fbad3666c3207392a6a7c0110e92efb
- Chemin d'origine : skills/web-design-guidelines
- Lu en entier le 2026-12-05 avant import (SKILL.md et references/command.md). Aucun script, aucune execution. Les regles sont embarquees dans references/command.md, instantane de vercel-labs/web-interface-guidelines au commit 434b7f91364665f2f733b310ec54809bf8f37937 ; SHA-256 verifie egal a celui annonce (d246b026...0234). Le skill interdit de recuperer les regles sur le reseau a l'execution. Seule la section "Updating the Guidelines" decrit un `gh api` + `curl -o` pour une mise a jour manuelle (fichier telecharge par SHA puis relu, rien n'est envoye a un shell). Aucune injection de prompt ni Unicode invisible.
- Modifications : ligne tags ajoutee au frontmatter ; fichier NOTICE ajoute (licence citee depuis le README) ; archive skills/web-design-guidelines.zip du depot non copiee (la section "Updating the Guidelines" y renvoie encore).
- Poids : SKILL.md 2 092 caracteres ; references/command.md 8 015 caracteres, lu a chaque revue.

Modification supplementaire (2026-12-05, regle zero emoji) : coche verte remplacee par GOOD, croix rouge par BAD, fusee par Go, coche simple par OK dans : references/command.md.
