---
name: elephant-goldfish-model
repo: https://github.com/google/elephant-goldfish-model
license: Apache-2.0
commit: b60338cdfbccfd2783ada25473513f3b2a20ac5f
installs: skills 9 (all user-invoked, 6 052 to 24 516 bytes), agents 10 (535 characters of descriptions, 8 of them read-only), no hook, no MCP, no command
risks: token cost, each review stage starts fresh agents that read the document and the code again; writes its reports into the project
verified: 2026-12-28
evidence: vendor claim
verdict: optional
why: A design review by agents that did not see the conversation, in stages the person can stop; nothing runs unasked, but it overlaps grilling, to-spec and interrogate and its benefit rests on the authors' examples.
---
## Details
One agent with the context writes the specification, reviewers without it read the document (zoom out, comprehension, structure, style, design critique, readiness, fit with the code), and each stage writes a report and waits. Start: `/egm:egm`, or `/egm:egm-review FILE` on an existing document. `/egm:egm-drift-report` compares design documents with the code.
Fixed cost: 0 characters for the skills (`disable-model-invocation: true` on the nine), 535 characters for the agents. A full review is five stages and more agents: not measured.
Overlap: `grilling` (questions before the design), `to-spec` (specification), `interrogate` (challenge a result). Install it for documents that several people must approve; not for a change of a few files.
Idea worth taking without the plugin: ask the fresh reviewer to restate the document in its own words first. A wrong restatement is a finding by itself, on the document and not on the reader.
Maintenance: created 2026-09-13, v0.2.0, latest commit read 2026-12-22, about 28 500 stars and 2 100 forks.
Files read: manifest, README.md, docs/claude.md, the headers of the nine skills and ten agents, egm-review and the comprehension reviewer in full.

## Unverified
- The other eight skills, seven reviewer prompts and the resources/ folder were not read in full. The scripts of the repository serve releases, its site and another agent (file listing, not read).
- No measurement of defects found against a single fresh-context review.
- Real token cost of a complete review.
