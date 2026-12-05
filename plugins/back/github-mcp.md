---
nom: github
depot: https://github.com/anthropics/claude-plugins-official
licence: Apache-2.0 (plugin) ; serveur github/github-mcp-server MIT
commit: 22d3def39e4a6ad96d4fffff7fce5fb28c8d6215
installe: skills 0, hooks aucun, MCP github (distant https://api.githubcopilot.com/mcp/, jeton PAT en en-tete), commandes 0, agents 0
risques: environ 45 outils charges dans le contexte, PAT de l'utilisateur envoye au serveur distant, ecriture sur depots, issues et PR selon le jeton
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: optionnel
pourquoi: Utile pour issues, PR et revues sans CLI, mais gh deja present fait la meme chose sans charger des dizaines d'outils ; a brancher en lecture seule si besoin.
---
## Detail
Chemin external_plugins/github ; dernier commit du dossier 2025-12-02 (fichier de configuration seul, peu de maintenance necessaire). Serveur github/github-mcp-server : HEAD 0f01201313c2858dd127010aa04262747054463c, push 2026-12-04, 34 991 etoiles, non archive.
.mcp.json : type http, url https://api.githubcopilot.com/mcp/, header `Authorization: Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}`.
Outils : jeu par defaut = context, repos, issues, pull_requests, users ; le README liste 4 + 20 + 10 + 10 + 1 = 45 outils pour ces jeux (mesure locale par comptage des puces du README, pas du serveur).
Lecture seule : le serveur distant accepte un suffixe `/readonly` (docs/remote-server.md) ; jeux d'outils separables par URL (/x/issues, /x/actions...).
Recouvrement : gh CLI (deja utilise sur la machine), gha-security-review pour la partie Actions.
Usage sur : PAT a grain fin limite aux depots voulus, en lecture, et URL .../mcp/readonly ; preferer gh pour les operations ponctuelles.
Source lue : external_plugins/github/.mcp.json et plugin.json, README.md et docs/remote-server.md de github-mcp-server (grep).
## Non verifie
Taille en tokens des schemas des 45 outils. Journalisation cote api.githubcopilot.com.
