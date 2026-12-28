---
name: skill-scanner
repo: https://github.com/cisco-ai-defense/skill-scanner
license: Apache-2.0
commit: 8ca4e5a880ac2b284870ea0470a352650c274d2c
installs: a Python command line tool (PyPI cisco-ai-skill-scanner), not a plugin; no skill, hook, MCP or agent in the session
risks: heavy dependency tree (litellm, fastapi, openai, anthropic and more); --use-llm sends the content of the skill to a model provider, --use-virustotal (hashes, files on request) and --use-aidefense send data to those services
verified: 2026-12-28
evidence: preprint
verdict: optional
why: A second reader for third-party skills, never a gate; without the model judge it finds about 8 % of malicious skills by its own account, and with it independent tests still find 4.9 % missed and 17.8 % of harmless skills flagged.
---
## Details
What the numbers say, all on malicious-skill detection:
- Vendor table (README at this commit): rules alone find about 8 % of malicious skills at HIGH; with the model judge, 66.7 % at MEDIUM and above for 15.4 % of harmless skills flagged, 50.3 % for 7.2 % with the quietest preset.
- Independent (arXiv 2611.30913, preprint, 1 477 skills): this scanner with a model judge is the best of the four used by public hubs, misses 4.9 % and flags 17.8 % of harmless skills.
- Independent (arXiv 2611.10830, workshop, 140 skills): 91 % found, but 33 of 60 harmless skills flagged.

The three do not agree because their test sets differ. All agree that a clean report does not make a skill safe, and that a flag is a question to answer by reading. A sensitive file name or a `curl` quoted as an attack example is enough to raise one, as this library's own `SUSPECT_OK` list shows.

Use: before reading an import, on the downloaded folder, in a container without credentials: `skill-scanner scan DIR` (rules only, no network), then `--use-llm` if the content may leave the machine. The reading in full stays the control (`skills/curate/SKILL.md`).
Dependency note: `pyproject.toml` excludes litellm 1.107.0, hijacked on PyPI on 2026-10-21; install it with a release cooldown (`skills/secure-dependencies`).
Alternative: NVIDIA/SkillSpector (Apache-2.0, read at c41a67a6e4a1832d0af964e4880f3f930863f602, README only), model judge on by default; its authors state no detection rate (arXiv 2612.38115, workshop).
Maintenance: beta, latest commit read 2026-12-21, about 2 900 stars.

## Unverified
- Code not read (more than 2 MB of Python): only README.md, LICENSE and pyproject.toml. "No network with rules only" is the vendor's statement.
- Not run here.
