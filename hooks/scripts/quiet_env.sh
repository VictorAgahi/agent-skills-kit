#!/bin/sh
# SessionStart : variables pour les commandes Bash de la session. N'ecrit rien dans le contexte.
[ "$SKILLS_HOOKS_OFF" = "1" ] && exit 0
[ -n "$CLAUDE_ENV_FILE" ] || exit 0
cat >> "$CLAUDE_ENV_FILE" <<'VARS'
export NO_COLOR=1 FORCE_COLOR=0 PAGER=cat GIT_PAGER=cat
export PIP_PROGRESS_BAR=off PIP_DISABLE_PIP_VERSION_CHECK=1
export npm_config_progress=false npm_config_fund=false npm_config_update_notifier=false
export CARGO_TERM_PROGRESS_WHEN=never BUILDKIT_PROGRESS=plain DOCKER_CLI_HINTS=false
VARS
exit 0
