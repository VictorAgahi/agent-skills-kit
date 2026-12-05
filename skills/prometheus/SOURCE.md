# Source

- Depot : https://github.com/grafana/skills (licence Apache-2.0, voir LICENSE ; pas de fichier NOTICE dans le depot)
- Commit epingle : 8fb72a527961f05e708f53d2a0500709e12d7970
- Chemin d'origine : skills/grafana-lgtm/prometheus
- Lu en entier le 2026-12-05 avant import : SKILL.md (seul fichier du dossier) et LICENSE. Verifie : aucun script, aucun hook, aucune telemetrie, aucun Unicode invisible, aucun texte d'injection. Reseau : seulement des exemples `curl` vers `localhost:9090` (rechargement et liste des regles) et des liens de documentation.
- Modifications :
  - frontmatter : ligne `tags: infra` ajoutee ; description passee d'un bloc YAML replie (`>`) a une seule ligne entre apostrophes, meme texte (skills.py ne lit que la ligne de la cle, sinon la clause "Use when" n'est pas vue) ;
  - routage Alertmanager : `match:` (cle par cle) remplace par `matchers:` (`- severity = critical`, `- severity = warning`). Verifie sur prometheus.io/docs/alerting/latest/configuration : `match` et `match_re` sont marques "DEPRECATED: Use matchers below." ;
  - LICENSE de la racine ajoute. Tout le reste est identique a la source.
- Avertissements :
  - Importe a la place de `promql` (ne pas importer les deux).
  - La section "Metrics Drilldown (Grafana 12+)" et deux liens sont propres a Grafana et Grafana Cloud ; gardes tels quels.
  - Non verifie : l'exemple PagerDuty utilise `service_key` (API Events v1) ; pour l'API Events v2, il faudrait `routing_key` (de memoire, a verifier dans la doc Alertmanager).
  - L'exemple `curl -X POST http://localhost:9090/-/reload` exige que Prometheus tourne avec `--web.enable-lifecycle`.
- Poids : SKILL.md 4 639 caracteres, aucune annexe.
