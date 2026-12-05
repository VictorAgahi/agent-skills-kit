---
nom: security-guidance
depot: https://github.com/anthropics/claude-plugins-official (chemin: plugins/security-guidance)
licence: Apache-2.0
commit: 0222014ee4c005916dd3662a736fa3d0409b89ab
installe: hooks (SessionStart, UserPromptSubmit, PostToolUse Edit|Write|MultiEdit|NotebookEdit, PostToolUse Bash git commit/push/gt et PowerShell, Stop asyncRewake), skills 0, MCP 0, commandes 0, agents 0
risques: revue LLM (Opus via api.anthropic.com) a chaque Stop ou le diff est non vide et a chaque commit/push ; pip install claude-agent-sdk non epingle dans ~/.claude/security ; snapshot git a chaque prompt ; metriques de telemetrie
verifie: 2026-12-05
preuve: mesure locale
verdict: a eviter
pourquoi: Jugement confirme par lecture du hook : appel LLM reseau a chaque tour qui modifie du code, installation non epinglee hors projet au demarrage, et recouvrement avec /security-review.
---
## Detail
hooks.json lu : SessionStart lance ensure_agent_sdk.py (timeout 180 s) qui, si claude_agent_sdk n est pas importable, cree un venv dans ~/.claude/security/agent-sdk-venv et fait pip install "claude-agent-sdk" sans version (lignes 661 et 950 : nom nu, pas de specificateur) : reseau PyPI et ecriture hors projet.
UserPromptSubmit (holdsTools) : snapshot de l arbre de travail par git commit-tree avec un index temporaire (GIT_INDEX_FILE), auteur security-guidance@localhost ; d apres le commentaire de diffstate.py (~ligne 570), l objet commit atterrit dans .git/objects sans reference (elagable) ; ancien mecanisme : git stash create.
PostToolUse Edit/Write : regles regex locales (patterns.py, crypto_patterns.py).
PostToolUse Bash si git commit, git push ou gt : revue de commit en asyncRewake.
Stop (asyncRewake) : git diff contre la baseline ; si diff vide, sortie sans appel (ligne ~3409 "no changes since baseline") ; sinon revue LLM. llm.py : _PINNED_REVIEW_MODEL = "claude-opus-5-5", repli claude-sonnet-5-5, base https://api.anthropic.com (ou ANTHROPIC_BASE_URL), auth ANTHROPIC_API_KEY ou ANTHROPIC_AUTH_TOKEN transmis par Claude Code.
Telemetrie : emit_metrics ecrit des metriques (tok_*, cost_usd, pv, compteurs) en JSON que Claude Code enregistre quand sa telemetrie est active ; pas d appel reseau de telemetrie propre releve.
Taille du code de hook : ~827 Ko de python (14 fichiers), mesure locale wc -c.
Cout en tokens : appel Opus facture par tour avec modifications, taille du diff plus prompt systeme (llm.py contient des pages de categories de vulnerabilites) ; non mesure. Le retour asyncRewake reinjecte les findings dans la conversation.
Maintenance : tres actif, dernier commit 2026-12-05 (le jour meme).
Recouvrement : /security-review integre (a la demande, sans hook) ; skill gha-security-review et secrets-hygiene de la bibliotheque.
Interrupteurs : SECURITY_GUIDANCE_DISABLE=1, ENABLE_CODE_SECURITY_REVIEW=0, ENABLE_COMMIT_REVIEW=0, ENABLE_PATTERN_RULES=0 (lus dans la docstring du hook).

Source lue : clone superficiel de anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

## Non verifie
- Cout reel par revue (tokens, dollars) : non mesure.
- Taux de faux positifs et rappel : non verifie.
- Mecanisme de snapshot lu dans les commentaires seulement, code de capture non lu en entier.
- Contenu de hooks/ autres fichiers (diffstate, reporesolve, extensibility) : lus par grep seulement.
