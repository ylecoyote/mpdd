# Parallel-merge control

**Status: predeclared and run on 2026-12-24. Both predeclared rulings came out "no difference shown". See [results.md](results.md).**

In short: one agent, three plain drafts merged, and Mode A covered 0.860, 0.900, and 0.925 of the listed items, at about 1, 4, and 30 times the words. The two new scenarios hit the ceiling in every arm, so they could not separate the arms.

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
| [results.md](results.md) | Rulings, figures, deviations, and limits |
| [score.py](score.py), [cost.tsv](cost.tsv) | The script and word counts every figure in the results comes from |
| [runs/](runs/), [judges/out/](judges/out/), [judges/key.tsv](judges/key.tsv) | Every report, draft, trace, packet, reply, and judge file, and the ID-to-run key |

The new fixtures are [d1-schema-change-rollout.md](../../fixtures/d1-schema-change-rollout.md) and [d2-experiment-readout.md](../../fixtures/d2-experiment-readout.md).

## Hashed files

The run used the hashed files as committed in `73f3318`. None was edited before or after the run: `prepare.sh` still accepts every hash.
