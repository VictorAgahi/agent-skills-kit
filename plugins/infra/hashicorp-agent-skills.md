---
nom: hashicorp-agent-skills
depot: https://github.com/hashicorp/agent-skills
licence: MPL-2.0
commit: 5e30fa5c867ba6777c37e4206babfd08049c396f
installe: marketplace de 2 plugins ; terraform : skills 16, packer : skills 4 ; hooks aucun, MCP aucun, commandes 0, agents 0
risques: aucun hook ni reseau ; seul risque : 16 skills routables pour le plugin terraform, au-dessus du plafond de 12
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: optionnel
pourquoi: Contenu editeur propre et sans hook, mais le plugin terraform installe 16 skills surtout orientes developpement de providers ; prendre les skills a l'unite.
---
## Detail
Dernier commit 2026-11-04, non archive, 948 etoiles.
terraform : 16 skills, SKILL.md 172 054 caracteres, frontmatter 8 328 caracteres (majorant, mesure locale), soit environ 2 100 tokens fixes (estimation chars/4). Neuf skills visent l'ecriture de providers (provider-resources, provider-actions, provider-test-patterns...), utiles seulement a un auteur de provider. Pour un projet d'infra : terraform-style-guide, terraform-test, refactor-module, terraform-search-import, terraform-stacks.
packer : 4 skills, 17 317 caracteres, frontmatter 869.
Recouvrement : terraform-style-guide est deja dans la bibliotheque (meme source) ; installer le plugin le doublerait.
Usage sur : ne pas installer le plugin entier ; ajouter terraform-test ou refactor-module comme skills de bibliotheque si un projet Terraform le demande.
Source lue : .claude-plugin/marketplace.json, plugins/*/.claude-plugin/plugin.json, git ls-files (aucun hooks.json ni .mcp.json), SKILL.md (taille et frontmatter).
## Non verifie
Exactitude technique des skills (non relue contre la doc Terraform).
