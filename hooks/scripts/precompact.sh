#!/bin/sh
# PreCompact: standard output becomes the summary instruction (under 10,000 characters).
[ "$SKILLS_HOOKS_OFF" = "1" ] && exit 0
echo "Keep in the summary: the current goal, the decisions made and their reason, the test commands and their last result, unresolved errors, and the exact paths of the modified files below."
git status --short 2>/dev/null | head -n 40
exit 0
