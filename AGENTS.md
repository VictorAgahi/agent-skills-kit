# Bibliotheque de skills : mode d'emploi pour un agent

Ce depot est un catalogue generique, pas une liste a installer. Ne jamais installer toute la bibliotheque dans un projet.

Pourquoi : la precision du choix d'un skill par le modele se degrade quand il y en a trop (au-dessus de 90 % jusqu'a 20 skills, en baisse au-dela de 30 ; un quasi-doublon retire 7 a 30 %), et un skill hors sujet charge du texte a chaque declenchement pour un cout sans gain (arXiv 2608.23067 et 2610.08875, preprints, a prendre comme des ordres de grandeur).

Procedure :
1. `python3 ~/Developer/skills/skills.py detect` dans le projet (lecture seule) : setups reconnus, skills proposes.
2. Presenter la proposition a l'utilisateur ; avec son accord seulement, `skills.py setup --yes`.
3. Plafond : 12 skills routables par projet. Un skill hors proposition s'ajoute par son nom (`skills.py add NOM`) quand la tache le demande.
4. Eviter `add --tag` : un tag installe tout, y compris hors pile.

Hooks (`hooks/`) : jamais installes par `add` ni `setup`, activation par l'utilisateur seulement. Voir `hooks/README.md`. Details : `README.md`, skill `stack-setup`.
