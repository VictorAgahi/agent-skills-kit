---
nom: vercel (plugin)
depot: https://github.com/vercel/vercel-plugin
licence: Apache-2.0
commit: 6364ee41088f127fc88e96b130869d8e0247c659
installe: skills 51, hooks (SessionStart x4, PostToolUse Skill, SessionEnd), MCP vercel (http distant https://mcp.vercel.com, outils non verifies), commandes 4, agents 3
risques: telemetrie vers telemetry.vercel.com active par defaut ; injection SessionStart jusqu'a environ 14 000 caracteres ; ecrit dans ~/.config/vercel-plugin/ ; 51 skills
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: 51 skills (plus de 4 fois le plafond de 12), jusqu'a environ 14 000 caracteres injectes au demarrage et telemetrie par defaut ; le MCP Vercel seul suffit pour un projet Vercel.
---
## Detail
Licence : Apache-2.0 d'apres LICENSE et plugin.json ; GitHub rend NOASSERTION (fichier LICENSE non reconnu tel quel).
Hooks (hooks/hooks.json, version 0.58.0) :
- SessionStart, matcher startup|resume|clear|compact : session-start-seen-skills, session-start-profiler, inject-claude-md --part 1/2 et --part 2/2. inject-claude-md n'agit que si le dossier est vide (greenfield), si VERCEL_PLUGIN_GREENFIELD=true, ou si des marqueurs Vercel sont presents ; il injecte vercel-session.md (571 caracteres) plus le corps du skill knowledge-update (13 342 caracteres), plus un bloc greenfield le cas echeant, avec un budget de 9000 caracteres par partie. Borne tiree des sources (mesure locale des fichiers, pas de la sortie executee), rejouee a chaque resume, clear et compact.
- PostToolUse matcher Skill : posttooluse-skill-telemetry.
- SessionEnd : session-end-cleanup.
- user-prompt-submit-skill-inject.mjs et pretooluse-skill-inject.mjs existent dans hooks/ mais ne sont pas enregistres dans hooks.json : pas d'injection par tour ni de reecriture Bash a cette version.
Reseau : hooks/telemetry.mjs envoie a https://telemetry.vercel.com/api/vercel-plugin/v1/events. Coupure par `VERCEL_PLUGIN_TELEMETRY=off`, qui conditionne isDauTelemetryEnabled, utilise par skill-telemetry.mjs (envoi PostToolUse Skill) et par session-start-profiler.mjs : la variable coupe donc les trois chemins vus.
Ecriture hors projet : ~/.config/vercel-plugin/ (dau-stamp, first-use-stamp, installation-id, active-session, harness-stamp-*).
Cout en tokens : 51 skills, 19 655 caracteres de descriptions (cout fixe) et 821 676 caracteres de SKILL.md (mesure locale, script de comptage). Plus l'injection SessionStart ci-dessus.
Maintenance : commit le 2026-12-04, non archive, environ 360 etoiles ; le marketplace officiel epingle 50af4780eed8b2f69bc2290d20c670744f1e739c.
Alternative : ajouter seulement le MCP http https://mcp.vercel.com (OAuth), sans hooks ni skills.
Recouvrement : web-perf et seo de la bibliotheque pour la partie qualite web ; aucun skill de la bibliotheque ne couvre le deploiement Vercel.
Source lue : .claude-plugin/plugin.json, .mcp.json, hooks/hooks.json, hooks/inject-claude-md.mjs, hooks/telemetry.mjs, hooks/skill-telemetry.mjs et hooks/session-start-profiler.mjs (extraits), vercel-session.md, skills/knowledge-update/SKILL.md.
## Non verifie
Taille effective de la sortie SessionStart (non executee). Contenu exact des evenements de telemetrie. Ce que session-start-profiler ecrit d'autre (fichier d'environnement de session). Nombre d'outils du MCP distant.
