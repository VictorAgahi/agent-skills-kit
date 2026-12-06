# Source

- Repository: https://github.com/RinDig/icm-architect (MIT license, see LICENSE)
- Pinned commit: 8bc2f5610d3843b3ffa31a142effe6b6337fef3c (2026-10-23)
- Original path: repository root
- Read in full on 2026-12-05 before import: SKILL.md, references/ (4 files), assets/templates/ (14 files), scripts/ (index.py, links.py, quotes.py, viz.py). The scripts only use the standard library, with no network or subprocess; viz.py generates an HTML page that loads cytoscape and marked from jsDelivr (display only). links.py, run read-only on this repository and on a test workspace, works.
- Modifications: line `tags:` added to the frontmatter of SKILL.md; README.md of the source repository kept as is; one paragraph "Every hop is a request" added to references/core.md, section "Keeping steps small" (2026-12-06, with the library's local measurements behind it).
- Known limits: `links.py` ignores hidden folders (so `.claude/knowledge/`) and reports OKF links `/path.md` (bundle root) as broken because it requires relative links. Size: SKILL.md ~3.3k tokens, with core.md and forms.md ~7k, the whole skill ~26k; load only what the step asks for.
