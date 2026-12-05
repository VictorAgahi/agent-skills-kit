---
nom: prismantis
depot: https://github.com/NahumLitvin/prismantis
licence: MIT
commit: 62d7174184954b8c2bab367264bf585cc7eb12c4
installe: skills 0, hooks (mod: prompt.submit, session.start, tool.call, turn.*, ui.render), MCP aucun, commandes 1 (/prismantis), agents 0
risques: injecte 1908 caracteres a chaque prompt par defaut ; pas de reseau ; ecrit dans TMPDIR seulement si latex active
verifie: 2026-12-05
preuve: non verifie
verdict: optionnel
pourquoi: Rendu terminal agreable sans reseau, mais injecte par defaut environ 1900 caracteres a chaque prompt ; a garder seulement avec diagramHints=false.
---
## Detail
Forme : mod Claude Code (hooks/hooks.json = `{ "modules": ["./register.tsx"] }`), version 0.43.0, actif sur la machine de mesure. Aucun gitCommitSha dans installed_plugins.json : le commit cite est le HEAD du clone marketplace local, dont plugin.json dit bien 0.43.0. Amont : a49aa81d41cc7df5cd389182ce0cdac03441db0b le 2026-12-01, non archive, environ 540 etoiles.
Injection (register.tsx:855-866, hintsFor ligne 692) : sur prompt.submit d'origine composer, bridge ou plugin, ajoute a `context` :
- HINT 914 caracteres + FIGURE_HINT 994 caracteres = 1908 caracteres par prompt si diagramHints (defaut true) ;
- + 252 caracteres si le panneau fait moins de 100 colonnes (narrowHint, mesure a 80 colonnes) ;
- + 208 caracteres si latex actif (defaut false) ;
- + 142 caracteres un prompt sur dix si issueHint (defaut true).
Chiffres en caracteres : mesure locale par extraction des chaines statiques. L'editeur annonce environ 630 tokens par prompt (annonce d'editeur, plugin.json).
Reglages sur la machine de mesure : ~/.claude/settings.json n'a pas de pluginConfigs pour prismantis, donc valeurs par defaut presumees (diagramHints et issueHint actifs).
session.start : sonde du terminal, enregistrement de /prismantis, pas d'injection. turn.step et tool.call : effets d'affichage seulement.
Reseau : aucun fetch ni URL appelee dans hooks/*.ts* et hooks/vendor/*.js (grep). Processus : osascript pour la copie presse-papiers (action utilisateur), ratex-render si latex active. Ecriture : $TMPDIR/prismantis-* pour latex ; sinon etat via $.state de l'hote. Aucune reecriture de Bash.
Installation sure : regler diagramHints=false et issueHint=false ; l'injection tombe alors a 0 (hintsFor vide).
Source lue : .claude-plugin/plugin.json, hooks/hooks.json, hooks/register.tsx (handlers), hooks/help.ts, hooks/figure.tsx, hooks/clipboard.ts et hooks/latex.ts (extraits), LICENSE.
## Non verifie
Si le contexte ajoute s'accumule dans l'historique ou n'est present que pour le tour courant. Ou l'hote stocke $.state. Lecture integrale de render.tsx (145 ko).
