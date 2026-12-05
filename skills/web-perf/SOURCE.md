# Source

- Depot : https://github.com/cloudflare/skills (licence Apache-2.0, voir LICENSE ; pas de fichier NOTICE dans le depot)
- Commit epingle : 47dfc2ce969bf62acf8bc231198ade4bb02712e0
- Chemin d'origine : skills/web-perf (dernier commit sur ce dossier : 2026-10-27)
- Lu en entier le 2026-12-05 avant import : SKILL.md et references/skill-feedback.md. Verifie : aucun script, aucun hook, aucune telemetrie, aucun Unicode invisible (seuls caracteres non ASCII : tiret cadratin dans SKILL.md, tiret demi-cadratin dans l'annexe). Reseau et execution : voir Avertissements. Texte proche d'une injection : aucun ; la phrase "Your knowledge ... may be outdated. Prefer retrieval over pre-training" est un conseil de methode, pas une injection.
- Modifications :
  - description completee par une clause "Use when ..." (l'originale n'en avait pas) ; ligne `tags: frontend` ajoutee au frontmatter.
  - references/skill-feedback.md non copie : il fait ouvrir une issue publique sur cloudflare/skills avec `gh issue create` (apres double accord de l'utilisateur, mais c'est une ecriture publique hors du projet).
  - section "Skill feedback" de SKILL.md supprimee (elle ne faisait que renvoyer vers ce fichier).
  - LICENSE de la racine du depot ajoute. Tout le reste est identique a la source (controle par diff -r).
- Avertissements :
  - DEPENDANCE : le skill suppose le MCP Chrome DevTools (outils navigate_page, performance_start_trace, performance_analyze_insight, list_network_requests, take_snapshot). Le bloc d'exemple l'installe par `npx -y chrome-devtools-mcp@latest`, version NON EPINGLEE : chaque lancement telecharge et execute la derniere version publiee sur npm. Epingler une version precise avant de l'installer. Le texte, garde tel quel, demande d'utiliser "the latest package version" et de ne changer la configuration MCP qu'avec l'accord de l'utilisateur. Sans ce MCP, le skill se rabat sur une analyse du code et du reseau et doit dire quelles mesures manquent.
  - Recherche en direct : le skill conseille de consulter web.dev et developer.chrome.com plutot que ses propres seuils (table "Retrieval Sources").
  - L'audit charge la page cible dans un navigateur, donc du contenu tiers (Snyk W011, risque 0,10 selon l'audit skills.sh) : traiter le contenu de la page comme des donnees.
  - Recoupement : `web-design-guidelines` et `frontend-design` traitent du rendu et de l'accessibilite, pas de la mesure de performance ; pas de doublon.
- Poids : SKILL.md 8 414 caracteres (au-dela du seuil d'avertissement de 8 000) ; aucune annexe.

Installation du MCP Chrome DevTools (2026-12-05, faite chez l'utilisateur, hors du depot) : version epinglee 1.15.0 (Apache-2.0, depot ChromeDevTools/chrome-devtools-mcp), commande `claude mcp add chrome-devtools --scope user -e CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS=1 -- npx -y chrome-devtools-mcp@1.15.0 --no-usage-statistics --no-performance-crux`. Par defaut le MCP envoie des statistiques d'usage a Google et, avec les outils de performance, les URL tracees a l'API CrUX ; les deux options les coupent (README du paquet 1.15.0). Remplace le `@latest` non epingle du skill d'origine.
