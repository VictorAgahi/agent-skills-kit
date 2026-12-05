---
nom: lsp
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/<langage>-lsp (12 plugins))
licence: Apache-2.0 (LICENSE par plugin)
commit: cb421c81df4274fd28fd1ead817bc6ffea723fed
installe: skills 0, hooks 0, MCP 0, commandes 0, agents 0 ; un serveur LSP declare (lspServers) par plugin
risques: aucun hook ni reseau dans le plugin ; lance un binaire LSP local que l utilisateur doit installer lui-meme
verifie: 2026-12-05
preuve: non verifie
verdict: recommande
pourquoi: Configuration declarative pure (commande + extensions), cout fixe nul en contexte (mesure) ; benefice (diagnostics, navigation) juge evident mais non mesure.
---
## Detail
Plugins existants (tous au meme commit cb421c81df4274fd28fd1ead817bc6ffea723fed, 2026-11-06, depot non archive) et binaire lance :
- typescript-lsp : typescript-language-server --stdio (.ts .tsx .js .jsx .mts .cts .mjs .cjs)
- pyright-lsp : pyright-langserver --stdio (.py .pyi)
- rust-analyzer-lsp : rust-analyzer (.rs)
- swift-lsp : sourcekit-lsp (.swift)
- gopls-lsp : gopls (.go)
- clangd-lsp : clangd --background-index (C/C++ ; ecrit un index .cache/clangd dans le projet, comportement connu de clangd, non verifie ici)
- csharp-lsp : csharp-ls ; jdtls-lsp : jdtls (startupTimeout 120000) ; kotlin-lsp : kotlin-lsp --stdio (startupTimeout 120000)
- lua-lsp : lua-language-server ; php-lsp : intelephense --stdio ; ruby-lsp : ruby-lsp
- liquid-lsp figure dans marketplace.json mais n a pas de dossier interne (entree externe, voir _externes.md).

Contenu : .claude-plugin/plugin.json (cle lspServers), README.md, LICENSE. Aucun hook, aucun .mcp.json, aucune commande. La meme config est dupliquee dans l entree marketplace.json (strict: false).
Cout en tokens : 0 caractere injecte au demarrage par le plugin (mesure locale : aucun fichier de prompt). Le cout reel vient des diagnostics que Claude Code remonte apres edition (non mesure).
Maintenance : dernier commit 2026-11-06 ; plugins version 1.0.0.
Recouvrement : aucun avec /code-review, /simplify, /security-review ; aucun skill de la bibliotheque ne fournit un LSP.
Installer seulement le plugin du langage de la pile (un par projet), jamais toute la famille.

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Volume de diagnostics injectes apres chaque edition et leur cout en tokens.
- Telemetrie eventuelle des binaires LSP eux-memes (ex. intelephense, kotlin-lsp) : hors plugin, non lue.
- Ecriture d index hors projet par les serveurs (clangd, jdtls workspace) non verifiee.
