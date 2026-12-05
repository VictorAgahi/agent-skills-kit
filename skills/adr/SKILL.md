---
name: adr
description: Write an Architecture Decision Record - context, options, decision, consequences - in docs/adr/ or the OKF bundle. Use when a structuring architecture choice is made or must be settled (database, decomposition, tool, protocol).
tags: architecture, backend
---

# ADR

One file per decision: `docs/adr/NNNN-short-title.md` (increasing number, never reused).

Sections:
1. **Context**: the constraint and what forces a choice now.
2. **Options**: 2 to 4 real solutions, with benefits and costs.
3. **Decision**: the chosen option, in one sentence, and why it wins.
4. **Consequences**: what becomes easy, hard, to watch; how to roll back.
5. **Status**: proposed / accepted / superseded by NNNN.

Rules: write after asking the user to decide (the agent proposes, does not decide); a superseded decision is not deleted, its status changes; no secrets.
