---
nom: awslabs-agent-plugins
depot: https://github.com/awslabs/agent-plugins
licence: Apache-2.0
commit: 4bbf7c24588b18c02b26beb076d9ea0b670b7b7e
installe: marketplace de 8 plugins ; deploy-on-aws : skills 3, hook PostToolUse Edit|Write, MCP 3 (2 uvx locaux, 1 distant) ; aws-serverless : skills 7, hook PostToolUse, MCP 1 uvx en --allow-write
risques: tous les MCP uvx en @latest (non epingles), aws-serverless en --allow-write sur le compte AWS, databases-on-aws a un hook prompt (LLM) apres chaque transaction DSQL
verifie: 2026-12-05
preuve: annonce d'editeur
verdict: optionnel
pourquoi: Contenu AWS de l'editeur avec hooks de validation locaux legers, mais serveurs MCP non epingles et droits d'ecriture cloud : seulement pour un projet AWS, avec profil en lecture.
---
## Detail
Dernier commit 2026-12-02, non archive, 957 etoiles. Plugins : amazon-location-service, aws-amplify, aws-serverless, aws-transform, codebase-documentor-for-aws, databases-on-aws, deploy-on-aws, sagemaker-ai.
deploy-on-aws (le plus generaliste) : MCP awsiac (`uvx awslabs.aws-iac-mcp-server@latest`), awspricing (`uvx awslabs.aws-pricing-mcp-server@latest`), awsknowledge (http https://knowledge-mcp.global.api.aws). Hook PostToolUse Edit|Write : validate-drawio.sh, ne valide que les .drawio, sortie immediate sinon (python3 -I). Skills 3, 30 181 caracteres, frontmatter 1 656 (majorant, mesure locale).
aws-serverless : `uvx awslabs.aws-serverless-mcp-server@latest --allow-write` ; hook validate-template.sh lance `sam validate --lint` si sam est installe, sinon sort. 7 skills, 86 545 caracteres, frontmatter 4 267.
databases-on-aws : hook PostToolUse de type prompt sur mcp__aurora-dsql.*__transact (un appel LLM par transaction, pas par tour) ; MCP aurora-dsql et cloudwatch en uvx @latest.
Recouvrement : aucun dans la bibliotheque.
Usage sur : AWS_PROFILE en lecture seule sur un compte de dev, retirer --allow-write, remplacer @latest par une version fixe.
Source lue : .claude-plugin/marketplace.json, .mcp.json et hooks/hooks.json de deploy-on-aws, aws-serverless, databases-on-aws, scripts de validation (grep).
## Non verifie
Nombre d'outils MCP exposes par chaque serveur uvx. Telemetrie des serveurs awslabs. Les 5 autres plugins non lus.
