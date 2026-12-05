#!/bin/sh
# PreCompact : la sortie standard devient la consigne du resume (moins de 10 000 caracteres).
[ "$SKILLS_HOOKS_OFF" = "1" ] && exit 0
echo "Conserver dans le resume : l'objectif en cours, les decisions prises et leur raison, les commandes de test et leur dernier resultat, les erreurs non resolues, et les chemins exacts des fichiers modifies ci-dessous."
git status --short 2>/dev/null | head -n 40
exit 0
