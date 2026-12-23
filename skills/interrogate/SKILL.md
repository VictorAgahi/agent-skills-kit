---
name: interrogate
description: "Adversarial review of a diff or design where only findings proven by running real code survive. Defaults to your current branch diff, or pass a file, commit, PR, or design doc after /interrogate (one adversary by default; more only on request)."
tags: general, process
disable-model-invocation: true
---

# Interrogate

Adversaries try to break a change or design. A finding survives only when an actual run proves it. Report verified findings; do not apply fixes unless asked afterward. For downstream cross-module impact analysis, point the user to `/blast-radius`.

## Frame

Use the files, commit, PR, or design document the user names. Otherwise use the current branch diff from its merge base with the repository's default branch (including uncommitted working-tree changes). If there is no named target and the branch diff is empty, ask the user what code, commit, or design they want reviewed.

Restate the intent in your own words, in two or three sentences, from the user's message, commits, and PR description. Ask the user if the intent is unclear.

## Fan out

1. Number of adversaries: 1 by default, run by you. Use N subagents only when the user asks for N (each multiplies token cost); then spawn them concurrently.
2. When reviewing code inside a git repository, give each adversary an isolated git worktree (copying modified and untracked in-scope working-tree files into it), so repros never touch the user's tree. For pure design-doc reviews or non-git folders, use an isolated temp directory for scratch repro scripts.
3. Give each adversary the scope, the restated intent, and this brief:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. For scientific algorithms or numerical changes, test against an analytical case, mathematical invariant, or external reference rather than trusting tests added in the diff. Keep repros in your own isolated worktree or temp directory. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Verify

Independently verify every reported finding by rerunning its command against the real tree: proof is the real artifact misbehaving, not a proxy, a self-report or "it compiles"; for algorithm or numerical findings, compare against an analytical case or external reference. Keep a finding only when the output reproduces the failure and the failure violates the restated intent. Drop everything else and merge duplicates that share a root cause.

Adversaries catch different bugs, so keep every verified finding across all reviewers rather than picking one reviewer's list. Clean up all temporary worktrees and scratch directories after verification.

## After the fixes: one resumed pass, then stop

Resume the same reviewer on the delta only: rerun the commands of its findings, then try to break the lines the fixes added. No fresh full review, no new reviewer. Two rounds in total: what is still open after the second goes to the user with its command, not to a third round. A fix that needs a new mechanism larger than the change under review becomes a follow-up ticket, unless the finding is a reachable crash, security hole or data loss.

## Output

- **Intent:** the restated intent.
- **Findings:** for each verified finding, the command, observed output, how it breaks the intent, and which reviewers found it. State "no verified findings" when none survive.
- **Unstated:** behaviour that looks wrong but that the intent never settled. These are questions for the user, not defects.
- **Dropped:** for each reviewer, the count of dropped findings and why.
