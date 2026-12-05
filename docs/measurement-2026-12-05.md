# Measurement of 2026-12-05

Reproducible with `python3 measure.py footprint|prompts|score`. First measurement of the repository: these are orders of magnitude, not results.

## 1. Fixed weight of the descriptions

| | Skills | Characters | Tokens (4 chars per token, approximation) |
|---|---|---|---|
| Full catalogue | 51 | 14,515 | about 3,600 |
| `detect` list, 16 typical tasks | 5 to 12 | 1,300 to 3,196 (mean 2,100) | about 525 |

Mean ratio: 6.9 times less with `detect`.

What it is worth in cost: over this session (177 requests, see 3), this block, re-read from the cache on every request, costs about 3,628 x (1.25 + 0.1 x 176) = 68,000 input-price units with the catalogue, 10,000 with `detect`, i.e. **about 1.4% of the session's input cost** (4.1 million units). Assumption: the descriptions are in the cached prefix. The weight saving is real but small.

## 2. Choosing a skill: full catalogue versus the `detect` list

16 tasks written by us (one right answer or two acceptable ones), one model (Sonnet), the same prompt, only the skill list changes, two runs per condition.

| Condition | Run 1 | Run 2 |
|---|---|---|
| Catalogue (51 skills) | 16/16, 1 extra skill | 15/16, 1 extra |
| `detect` (5 to 12 skills) | 16/16, 1 extra | 15/16, 2 extra |

**No measurable difference**: 31/32 in both conditions. At 51 skills with distinct descriptions, this model makes no more mistakes than with 10. This result does not confirm the degradation reported by the cited studies (which covered GPT-4o and lists of 30 to 200 skills); it does not refute it either: our tasks are easy, written with the vocabulary of the descriptions, only 16 of them, and a single model is tested.

The only failure is useful: t16 (remember that the local port is 8080) gave `okf-bundle` or nothing instead of `learn`, whose description starts with "Corriger la connaissance ... apres une erreur" ("Correct the knowledge ... after a mistake") and does not cover "remember a fact". To be fixed in the description of `learn`.

## 3. Cost of a real session (hook log, `~/.claude/metrics/`)

This session, at measurement time: 177 requests, 175,564 output tokens, 98.5% of the context read from the cache, on average 198,000 context tokens per request. Input cost with cache 88% lower than without cache; cache reads make up 84% of that cost. A figure consistent with the cited literature (98.6% served from the cache, arXiv 2610.15093), on a single session.

## What the measurement says

- The cost lever is context length and the number of requests, not skill descriptions: removing most of the catalogue from the session changes the input cost by only 1.4%. `detect` is justified mainly by readability and risk (less third-party text loaded), not by token savings.
- The hooks have no measured gain: the log is running, but two series of comparable sessions are missing (hooks on or off, same tasks).

## What is not measured

- Actual execution of a task with these skills (success, number of turns).
- Ambiguous tasks or tasks with neighbouring skills (rare among the 16).
- Other models, lists of more than 51 skills.
- The effect of each hook.
