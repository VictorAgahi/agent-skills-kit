---
nom: terraform
depot: https://github.com/anthropics/claude-plugins-official
licence: Apache-2.0 (plugin) ; image hashicorp/terraform-mcp-server non verifiee
commit: ba3a4e0702cc2fe04c01fd636a9a7a3008b34296
installe: skills 0, hooks aucun, MCP terraform (local, docker run hashicorp/terraform-mcp-server:0.4.0), commandes 0, agents 0
risques: necessite Docker, passe TFE_TOKEN au conteneur (ecriture possible sur HCP Terraform selon le jeton), image epinglee par tag mais tres en retard
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: optionnel
pourquoi: Utile pour interroger le registre Terraform et HCP Terraform, mais l'image epinglee 0.4.0 date face a la v1.4.1 ; a configurer soi-meme avec une version recente epinglee par digest.
---
## Detail
Chemin external_plugins/terraform ; dernier commit du dossier 2026-03-26.
.mcp.json : `docker run -i --rm -e TFE_TOKEN=${TFE_TOKEN} hashicorp/terraform-mcp-server:0.4.0`. Epinglage par tag (mutable), pas par digest. Derniere release du serveur : v1.4.1 du 2026-10-23 (API GitHub).
Reseau : registre Terraform public et HCP Terraform si TFE_TOKEN est fourni.
Recouvrement : terraform-style-guide (bibliotheque) couvre le style, pas la recherche de providers et modules.
Usage sur : sans TFE_TOKEN (registre public seul) ou avec un jeton d'equipe en lecture ; image a jour epinglee par digest.
Source lue : external_plugins/terraform/.mcp.json et plugin.json, releases de hashicorp/terraform-mcp-server (API).
## Non verifie
Nombre d'outils exposes par 0.4.0 et par 1.4.1, licence de l'image, telemetrie du serveur.
