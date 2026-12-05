---
name: claude-security
repo: https://github.com/anthropics/claude-plugins-official (path: plugins/claude-security)
license: Anthropic proprietary (LICENSE "All rights reserved", use limited to Anthropic products)
commit: 795e7de78ce245afe553d299be32b3eac3e741f0
installs: hooks (PreToolUse Bash guard, UserPromptExpansion, PostToolUse Bash metrics and tips, PostToolUseFailure Bash, PermissionRequest AskUserQuestion), agents 17, skills (19 files), scripts 122, userConfig
risks: second PreToolUse Bash hook (deny-only guard, no updatedInput found) next to RTK; PostToolUse hook on every Bash command; non-free license
verified: 2026-12-05
evidence: unverified
verdict: optional
why: Complete but heavy security review tool; adds a hook on every Bash command and a proprietary license, best kept for a one-off audit.
---
## Details
hooks.json: Bash matchers on PreToolUse/PostToolUse/PostToolUseFailure. hooks.sh line 32 only forwards a permissionDecision deny response; grep updatedInput|urlopen|http in hooks.py: no occurrence (local measurement). So it is not a second Bash rewriter, but a second PreToolUse Bash hook added next to RTK (process cost on every command).
Maintenance: latest commit 2026-11-25.
Overlap: built-in /security-review.

Source read: shallow clone of anthropics/claude-plugins-official, HEAD 0222014ee4c005916dd3662a736fa3d0409b89ab (2026-12-05).

Option live_view (default true, read in plugin.json by a second batch): the plugin reads prompts, calls, scanned files and Claude Code settings for its live view; set it to false. Safe use: repos you own, a sandbox for untrusted code (README).
## Unverified
- hooks/live/ folder not read; hooks.py not read in full.
- Network and LLM in the 122 scripts and 17 agents: not verified.
- Ordering compatibility with the RTK rewrite: not verified.
