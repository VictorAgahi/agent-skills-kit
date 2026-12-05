# Source

- Depot : https://github.com/hashicorp/agent-skills (licence MPL-2.0, voir LICENSE ; .copywrite.hcl du depot : license MPL-2.0, copyright_year 2025)
- Commit epingle : 5e30fa5c867ba6777c37e4206babfd08049c396f
- Chemin d'origine : plugins/terraform/skills/terraform-style-guide
- Lu en entier le 2026-12-05 avant import : SKILL.md, SECURITY.md et LICENSE (le dossier d'origine ne contient que SKILL.md et SECURITY.md : ni script, ni evals, ni assets). Verifie : documentation seule, ASCII pur, aucun reseau, aucune execution, aucune telemetrie, aucun texte proche d'une injection. Deux liens vers developer.hashicorp.com. Commandes citees sans etre fournies : terraform fmt, terraform validate, tflint, checkov, tfsec. SECURITY.md porte son propre frontmatter (name: terraform-style-guide-security) : c'est un fichier de reference appele par SKILL.md, skills.py ne lit que SKILL.md.
- Modifications : ligne `tags: infra, terraform` ajoutee au frontmatter de SKILL.md ; LICENSE de la racine du depot ajoute ; SECURITY.md inchange ; rien d'omis.
- Avertissements : LICENCE MPL-2.0, copyleft par fichier. SKILL.md (modifie ici) et SECURITY.md restent sous MPL-2.0, de meme que toute modification future de ces fichiers et tout nouveau fichier qui en reprend du contenu. Le fichier LICENSE doit rester dans ce dossier et accompagner chaque copie du skill : la source n'a pas d'en-tete de licence par fichier, LICENSE tient donc lieu de notice (Exhibit A de la MPL). Aucune notice de licence ne doit etre retiree ni alteree (section 3.4). Les autres skills de la bibliotheque ne sont pas touches par cette licence (oeuvre plus large, section 3.3).
- Poids : SKILL.md 6 986 caracteres ; SECURITY.md 4 872 caracteres, charge a la demande.
