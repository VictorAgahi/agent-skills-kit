---
name: move-37
description: "Step back from a proposed solution to the real problem, ban the obvious high-prior answers, search five orthogonal structural axes, and present three moves (direct, upstream, low-prior Move 37) before any code; stops for the user to choose. Invoke with /move-37 <problem>. Not for routine edits, formatting or settled architectures."
tags: general, architecture
disable-model-invocation: true
---

# Move 37

Named after AlphaGo's 37th move against Lee Sedol: a move with a tiny human prior that won the game. The mechanism, not "be creative": know the usual prior, search branches outside it, and keep only moves that actually beat the baseline.

## Input

The problem is whatever follows `/move-37`. If nothing follows, use the user's most recent request in this conversation. If there is none, ask for the problem in one line and stop.

In a codebase, look briefly at the relevant files first so every move names what actually exists.

## 1. Direct-Move trap check

First check whether the request is a concrete bug fix, a standard security or compliance flag, or a fixed external contract (RFC escaping, cookie flags, webhook signature checks) where the conventional fix is already small, deterministic and near-optimal.

If so: state the real problem and why the conventional fix dominates, name one upstream check (lint rule, library swap, regression test) so the class of bug does not recur, decline to manufacture a Move 37, and stop for confirmation.

## 2. Real problem and banned set

- In 2 to 3 sentences, state the underlying outcome and its measurable pain without mentioning the user's proposed mechanism.
- **Hidden assumptions (2 to 3):** the unspoken constraints in the framing (timing, ownership, data model, trust boundary, who does the work).
- **Banned set (3 to 4):** the obvious senior-engineer answers, including standard best-practice alternatives, not only the user's idea. Move 37 may not be one of them or a reskin of one.

## 3. Orthogonal search and kill log

One concrete candidate per axis, one or two lines each (`Axis -> Candidate -> Verdict`):

1. **Binding time:** move the work to another lifecycle stage (compile, write, ingest, deploy, post-hoc audit instead of runtime, or the reverse).
2. **Representation or substrate:** change the data structure, file format or execution substrate so the hard problem disappears (a live service becomes a static artifact, a UI becomes a diffable file, a query becomes a pre-shaped log).
3. **Agency inversion:** flip who initiates, who holds state, or which way data and authority flow (pull vs push, client vs server, optimistic-with-receipt vs pessimistic gate).
4. **Contract dissolution:** change the product rule, SLA or interface boundary so the expensive requirement stops existing.
5. **Cross-domain transplant:** borrow a proven mechanism from another field (compilers, double-entry ledgers, game engines, aviation checklists, shadow replay, capability tokens, property proofs).

Kill rules, applied without mercy:
- **Cliche:** anything in the banned set, generic "put an LLM in the loop", or a buzzword rewrite (event sourcing, microservices, CRDTs) unless it uniquely collapses complexity.
- **Leverage:** anything that does not beat the direct move by a step change (deletes a subsystem, removes a failure class, ~10x on cost, latency or effort).
- **Grounding:** anything vague, untestable within one day, or dressed in borrowed jargon that does not fit the mechanism.

Promote the sharpest survivor to Move 37.

## 4. Three moves

1. **Direct move (baseline):** the strongest version of the conventional approach; it anchors the comparison.
2. **Upstream or elimination move:** dissolve the problem by fixing an upstream cause or deleting a layer.
3. **Move 37:** the survivor of step 3; surprising to an experienced practitioner, yet defensible once explained.

For each: the core mechanism (real files, protocols, data shapes), the assumption it breaks (moves 2 and 3), why it beats the baseline, its sharpest failure mode, and a first cheap test that fits in one day.

## 5. Recommend and stop

Recommend one move or a hybrid in 2 to 3 sentences. If the direct or upstream move genuinely wins, say so. Then ask which move to pursue; write no code until the user chooses.
