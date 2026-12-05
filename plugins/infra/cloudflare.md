---
nom: cloudflare
depot: https://github.com/cloudflare/skills
licence: Apache-2.0
commit: 47dfc2ce969bf62acf8bc231198ade4bb02712e0
installe: skills 24, hooks aucun, MCP cloudflare (distant https://mcp.cloudflare.com/mcp, OAuth), commandes 0, agents 0
risques: 24 skills routables (double du plafond de 12), MCP distant pouvant agir sur le compte Cloudflare selon les droits OAuth
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: optionnel
pourquoi: Bon contenu editeur sans hook, mais le plugin pousse 24 skills dont cloudflare-one deja en bibliotheque ; garder l'import skill par skill et brancher le MCP a part si besoin.
---
## Detail
Le marketplace officiel Anthropic epingle cbf893b954222276bf1af57e5f2337923 (tronque dans la sortie lue, non lu) ; fiche faite sur HEAD (2026-12-02), non archive, 3 602 etoiles.
Skills : 24 (workers, durable-objects, wrangler, agents-sdk, cloudflare-one, web-perf...), SKILL.md 231 162 caracteres, frontmatter 6 243 caracteres (majorant, mesure locale), environ 1 600 tokens fixes (estimation chars/4).
MCP : .mcp.json type http, url https://mcp.cloudflare.com/mcp, authentification OAuth au premier appel.
Recouvrement : cloudflare-one (meme depot) deja present dans la bibliotheque, avec tunnel et waf ; web-perf porte le meme nom qu'un skill de la bibliotheque (source a comparer).
Usage sur : compte Cloudflare de test, OAuth avec les permissions minimales ; ou skills seuls sans MCP.
Source lue : .claude-plugin/plugin.json, .mcp.json, git ls-files (aucun hooks.json), liste skills/, SKILL.md (taille).
## Non verifie
Nombre d'outils exposes par le MCP distant et portee OAuth. Si web-perf de ce depot et celui de la bibliotheque ont la meme source.
