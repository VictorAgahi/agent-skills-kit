---
nom: ccusage
depot: https://github.com/ccusage/ccusage
licence: MIT
commit: 59e1eb55ad9961dd9c9c634fd99d8eefe87978a2
installe: binaire CLI (npm ccusage, binaires Rust par plateforme), aucun skill, hook, MCP, commande ni agent
risques: telemetrie active par defaut (un ping par jour UTC, desactivable), telechargement des tarifs LiteLLM/models.dev sauf --offline, lecture seule des journaux locaux
verifie: 2026-12-05
preuve: non verifie
verdict: recommande
pourquoi: mesure tokens et couts a partir des journaux locaux, hors session donc sans cout de contexte ; a lancer en version epinglee avec DO_NOT_TRACK=1 (telemetrie active par defaut, code client non relu).
---
## Detail
Depot renomme : ryoppippi/ccusage redirige vers ccusage/ccusage (gh api). Commit du 2026-12-05, non archive, environ 20 000 etoiles, apps/ccusage/package.json version 20.1.2, MIT.

Fichiers lus : docs/guide/telemetry.md, rust/crates/ccusage-core/src/pricing/fetch.rs (URL), liste des fichiers.
- Telemetrie : "Collection is on by default after the first-run notice", au plus un ping par jour UTC (event, anonymousId aleatoire, version, os, arch, premiere commande), vers un Worker Cloudflare dont le code est dans le depot. Desactivation : `ccusage telemetry disable`, `CCUSAGE_TELEMETRY_DISABLED=1` ou `DO_NOT_TRACK=1` ; coupee en CI et avec `--offline`. Les builds `cargo build` locaux n'ont pas d'adresse de collecte.
- Tarifs : fetch.rs telecharge https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json et https://models.dev/api.json ; `--offline` utilise les tarifs embarques.
- A lancer avec une version epinglee (`npx ccusage@20.1.2`), pas `npx ccusage@latest`.
- Ce n'est pas un plugin : aucun effet sur le contexte. Le sous-commande `statusline` existe pour la barre d'etat (cout de calcul local a chaque rafraichissement, pas de tokens).

Recouvrement : /cost et /usage integres donnent la session courante ; ccusage ajoute l'historique par jour, mois, session et projet. claude-hud (fiche couts) couvre l'affichage en direct.

## Non verifie
- Code client de telemetrie (rust/crates/ccusage/src/telemetry.rs) non relu, seule la doc l'a ete.
- Exactitude des couts calcules par rapport a la facture reelle.
