---
name: stack-setup
description: Choisir les skills d'un projet d'apres sa pile technique - detect lit le depot et propose une liste courte et motivee, setup n'installe que cette liste. Utiliser quand on commence a travailler dans un depot sans .claude/skills, ou quand la pile du projet change.
tags: general, process
---

# Stack setup

Peu de skills, bien cibles : un skill pertinent aide, une bibliotheque installee en bloc degrade le choix du modele. Un projet recoit le socle (`learn`, `playbook`, `okf-bundle`, `conventions`, `secrets-hygiene`) et les seuls setups que sa pile justifie.

1. Si `~/Developer/skills` est absent, le dire a l'utilisateur et s'arreter : ne pas cloner la bibliotheque.
2. A la racine du projet, lancer `python3 ~/Developer/skills/skills.py detect` (lecture seule).
3. Presenter la proposition a l'utilisateur : setups retenus avec leur preuve, skills, total, notes "Hors bibliotheque" (plugins et commandes integrees, jamais installes par le script).
4. Avec son accord seulement : `python3 ~/Developer/skills/skills.py setup --yes`, avec les memes options que `detect`.
5. Dire ce qui a ete installe. Ce sont des copies de fichiers : ne rien committer ni pousser sans son accord.

Ajuster la proposition :
- `--skip NOM` et `--only NOM` retirent ou gardent un skill ou un setup entier. Ils ne peuvent rien ajouter hors proposition.
- `--with SETUP` ajoute un setup que les fichiers ne revelent pas mais que la tache demande (exemple : `--with architecture` pour une refonte).

Regles :
- Preferer `setup` a `add --tag` : un tag large installe trop. `add --tag infra` et `add --tag security` installent `cloudflare-one` (26 000 caracteres a chaque declenchement) meme sans Cloudflare.
- Viser 12 skills routables au plus par projet. Si `detect` avertit, retirer avec `--skip` ce qui ne sert pas la tache en cours.
- Une preuve qui ne correspond pas a la pile reelle (fichier d'exemple, dependance morte) : ecarter le setup avec `--skip`.
- Un skill deja present dans le projet n'est jamais ecrase. `skills.py update` met a jour les copies non modifiees.
- Un skill hors proposition s'installe par son nom, a la demande : `skills.py add NOM`.
