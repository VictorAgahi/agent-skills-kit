---
name: adr
description: Write an Architecture Decision Record - context, options, decision, consequences - in docs/adr/ or the OKF bundle. Use when a structuring architecture choice is made or must be settled (database, decomposition, tool, protocol).
tags: architecture, backend
---

# ADR

One file per decision: `docs/adr/NNNN-short-title.md` (increasing number, never reused).

Sections:
1. **Context**: the constraint and what forces a choice now.
2. **Decision drivers**: the 2 to 4 criteria that rank the options (cost, reversibility, upkeep...).
3. **Options**: 2 to 4 real solutions, with benefits and costs against the drivers.
4. **Decision**: the chosen option, in one sentence, and why it wins.
5. **Consequences**: what becomes easy, hard, to watch; how to roll back.
6. **When to revisit**: the observable event that reopens the decision (an upstream release, a date, a threshold). A pin or a workaround without it is never removed.
7. **Status**: proposed / accepted / superseded by NNNN.

When a config line enforces the decision (a version pin, a Renovate rule, a firewall exception), its comment or `description` links the ADR.

Rules: write after asking the user to decide (the agent proposes, does not decide); a superseded decision is not deleted, its status changes; no secrets.
