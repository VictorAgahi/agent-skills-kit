---
nom: supabase-plugin
depot: https://github.com/supabase-community/supabase-plugin
licence: absente (MIT declaree dans plugin.json, aucun fichier LICENSE, API GitHub : aucune)
commit: 016bf5b36670f7ad189ca90223513bd10406392d
installe: skills 2, hooks aucun, MCP supabase (distant https://mcp.supabase.com/mcp, OAuth), commandes 0, agents 0
risques: MCP sans read_only ni project_ref : acces a tout le compte, execute_sql et apply_migration en ecriture, possible base de production
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: a eviter
pourquoi: URL MCP non bornee (ni read_only ni project_ref : ecriture sur tout le compte) et skill deja dans la bibliotheque ; configurer soi-meme le MCP officiel en lecture seule. Licence declaree dans plugin.json seulement.
---
## Detail
Le marketplace officiel Anthropic epingle 2c6d02d4565babe784103ee4d446a93ae9b24151 (non lu) ; fiche faite sur HEAD (dernier commit 2026-10-16).
.mcp.json (agents/claude/.mcp.json) : type http, url https://mcp.supabase.com/mcp, en-tetes X-Source-Name et X-Source-Version seulement ; ni `read_only=true` ni `project_ref`.
Outils du serveur : 41 noms d'outils comptes par regex dans supabase-community/supabase-mcp (commit 627ee4968208b9ee8c4f3b23292b09e2c463d036, Apache-2.0), dont create_project, pause_project, delete_branch, apply_migration, execute_sql, deploy_edge_function, create_edge_function_secret ; ce qui est expose par defaut par le serveur heberge n'est pas verifie (mesure locale sur le source, pas sur le serveur).
Skills : supabase (14 307 caracteres) et supabase-postgres-best-practices (3 231) ; frontmatter 2 319 caracteres (majorant, mesure locale). supabase-postgres-best-practices est un doublon de la bibliotheque.
Alternative recommandee : ajouter soi-meme le MCP officiel avec `https://mcp.supabase.com/mcp?project_ref=<ref>&read_only=true&features=database,docs` (forme donnee par le README de supabase-mcp), sur un projet de dev.
Source lue : .claude-plugin/plugin.json, agents/claude/.mcp.json, liste git ls-files (aucun hooks.json, aucun LICENSE), SKILL.md (taille), supabase-mcp/README.md (options) et src/tools/*.ts (grep).
## Non verifie
Portee exacte des jetons OAuth accordes. Nombre d'outils exposes par defaut par le serveur heberge.
