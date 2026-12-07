# Restructure mode

Restructuring an existing folder, repo or vault into an ICM. Moved out of SKILL.md on 2026-12-07 (skill `curate`): only this branch needs it. Links are relative to the skill folder: `references/core.md`, `references/forms.md`.

1. **Inventory before touching**: the tree, and for each area what it is, when it was last touched, what refers to it. No move or delete in this pass.
2. **Find the hidden form**: the repeating unit, where work enters and leaves. Extract the pipeline, library or map that grew without a skeleton; do not replace it.
3. **Classify every file**: catalog (identity and routing; an existing `CLAUDE.md` or `GEMINI.md` becomes a one-line pointer once its content has a home), contract (becomes a `CONTEXT.md`), factory (to `_shared/`), product (to a stage `output/` or a record folder), dead (stale or duplicated: propose `_archive/`, never delete, and only once step 4 finds no dependent).
4. **Find what points at each file before proposing a move**; apparent disuse is no proof. Check in-tree links, `../` paths, symlinks, and outside consumers (other repos, configs, scheduled jobs, agent configs with hardcoded paths), which only the owner can list: ask. A file with a live referrer stays, or moves only with every referrer updated in the same change.
5. **Propose before moving**: target tree and migration map (old path, new path, role, referrers). Get approval against step 4.
6. **Migrate: copy, verify, then remove.** Confirm the workspace is tracked or backed up. Before any copy or rename, check case-folded collisions (on Windows and macOS, renaming to `CONTEXT.md` silently overwrites `context.md`) and surface each at the approval gate. Copy, verify parity (file count and content hash; unzipped content for office formats), remove the original, leave a link where anything referred to it. Write entry file and contracts, dedupe to one home per fact. A structure meant for reuse keeps its blank template apart from this deployment.
7. **Walk test.**
