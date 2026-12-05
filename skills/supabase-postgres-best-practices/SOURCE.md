# Source

- Depot : https://github.com/supabase/agent-skills (licence MIT, voir LICENSE)
- Commit epingle : c9be0e931b7930f7d02126d04774d904c381e7d7 (2026-10-02)
- Chemin d'origine : skills/supabase-postgres-best-practices
- Lu en entier le 2026-12-05 avant import : SKILL.md, CHANGELOG.md, les 34 fichiers de references/ (31 regles, plus _sections.md, _contributing.md et _template.md) et LICENSE. Documentation seule : aucun script, aucun acces reseau, aucune commande a lancer, aucune telemetrie, aucun MCP, rien qui ressemble a une injection. Les exemples sont du SQL a adapter. Liens vers postgresql.org et vers supabase.com (documentation de l'editeur) ; quelques regles supposent Supabase (auth.uid(), roles anon et authenticated, port 6543 du pooler).
- Modifications : description du frontmatter reecrite (834 caracteres a l'origine, 299 ici) : l'originale demandait de charger le skill avant tout changement dans une base Postgres, meme pour une colonne ou une requete, et annoncait des sujets sans regle dans le dossier (pg_cron, pgmq, pgvector, pg_restore, triggers, tests de RLS) ; ligne tags ajoutee au frontmatter ; LICENSE copie depuis la racine du depot (le dossier d'origine n'en a pas). Aucun fichier du dossier ecarte : il ne contient ni evals ni jeux de test. Le reste du depot (build, tests, autre skill) n'est pas copie.
- Limites connues : CHANGELOG.md, _contributing.md et _template.md s'adressent aux auteurs du skill et ne servent pas a l'execution ; _sections.md garde une consigne de gabarit destinee aux auteurs ; le frontmatter annonce la version 1.1.1, CHANGELOG.md la 1.6.0.
- Poids : SKILL.md de 2 718 caracteres ; dossier de 62 557 caracteres hors SOURCE.md (37 fichiers), dont 53 090 dans references/, a lire une regle a la fois.
