# Parallel-merge control: predeclared, not run

**Status: predeclared on 2026-12-24. Nothing has been run. There are no results here.**

The [single-agent baseline](../2026-12-24-v3.3.0-single-agent-baseline/results.md) showed no persona benefit. Its records suggested that Mode A's two extra passes came from having three independent first-round reviewers, not from the personas or the critique. That reading rests on two passes and three worker lines, so this record sets up a comparison that can test it.

## What it compares

| Arm | Subject |
| --- | --- |
| P | One agent with the task |
| M | Three agents that each answer alone, merged by a fourth. No personas, no critique |
| A | Mode A: one orchestrator and three persona workers with the full skill |

Four scenarios (B1, B2, and two new ones, D1 and D2), five repeats each: 60 reports and 180 judge runs.

## What changed from the baseline

| Baseline | This record | Why |
| --- | --- | --- |
| A criterion with several parts passed or failed as one | Each part is a coverage item ruled on its own | One missed part decided every B1 and B2 result |
| Arms P, R, A | Arms P, M, A | R matched P. M is the control the baseline lacked |
| B1, B2, B5, B7 | B1, B2, D1, D2 | Every B5 and B7 report passed in every arm |
| Three repeats | Five repeats | Mode A's repeats disagreed in two scenarios |
| A bare list entry could count as coverage | The report must say what goes wrong or what to check | One pass rested on two words in a list |

## Files

| File | Contents |
| --- | --- |
| [criteria.md](criteria.md) | Questions, arms, criteria, coverage items, measures, decision rule, known limits. Judge-only |
| [harness.md](harness.md) | Every prompt a subject receives |
| [judges/criteria-for-judges.md](judges/criteria-for-judges.md) | The criteria as the judges see them |
| [judges/judge-prompt.txt](judges/judge-prompt.txt) | The judge prompt |
| [prepare.sh](prepare.sh) | Builds the run folders and the blind judging layout, after checking every input hash |
| [manifest.json](manifest.json) | Hashes of the instruction files, fixtures, and this record's files |

The new fixtures are [d1-schema-change-rollout.md](../../fixtures/d1-schema-change-rollout.md) and [d2-experiment-readout.md](../../fixtures/d2-experiment-readout.md).

## Before a run

Changing any hashed file after this commit and before the run means a new record, not an edit to this one. `prepare.sh` refuses to build a workspace if a hash differs.
