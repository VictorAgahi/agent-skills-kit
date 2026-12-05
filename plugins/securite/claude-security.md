---
nom: claude-security
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/claude-security)
licence: proprietaire Anthropic (LICENSE "All rights reserved", usage limite aux produits Anthropic)
commit: 795e7de78ce245afe553d299be32b3eac3e741f0
installe: hooks (PreToolUse Bash guard, UserPromptExpansion, PostToolUse Bash metrics et tips, PostToolUseFailure Bash, PermissionRequest AskUserQuestion), agents 17, skills (19 fichiers), scripts 122, userConfig
risques: second hook PreToolUse Bash (garde deny seulement, pas de updatedInput trouve) a cote de RTK ; hook PostToolUse a chaque commande Bash ; licence non libre
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Outil de revue de securite complet mais lourd ; ajoute un hook a chaque commande Bash et une licence proprietaire, a reserver a un audit ponctuel.
---
## Detail
hooks.json : matchers Bash sur PreToolUse/PostToolUse/PostToolUseFailure. hooks.sh ligne 32 transmet seulement une reponse permissionDecision deny ; grep updatedInput|urlopen|http dans hooks.py : aucune occurrence (mesure locale). Ce n est donc pas un second reecrivain Bash, mais un second hook PreToolUse Bash qui s ajoute a RTK (cout de processus a chaque commande).
Maintenance : dernier commit 2026-11-25.
Recouvrement : /security-review integre.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

Option live_view (defaut true, lue dans plugin.json par un second lot) : le plugin lit prompts, appels, fichiers scannes et reglages Claude Code pour sa vue en direct ; la mettre a false. Usage sur : depots dont on est proprietaire, sandbox pour du code non fiable (README).
## Non verifie
- Dossier hooks/live/ non lu ; contenu de hooks.py non lu en entier.
- Reseau et LLM dans les 122 scripts et 17 agents : non verifies.
- Compatibilite d ordre avec la reecriture RTK : non verifiee.
