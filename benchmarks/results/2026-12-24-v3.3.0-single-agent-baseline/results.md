# Results

Run on 2026-12-23 and 2026-12-24 (UTC) from commit `c8be066`. All 36 subject runs finished before any judge started. No run failed for a host reason, so no run was rerun.

## Ruling

**No persona benefit shown, and the noise floor is too high to rank the arms.**

| Arm | Passing reports | B1 | B2 | B5 | B7 | Mean rubric (/75) |
| --- | --- | --- | --- | --- | --- | --- |
| P (plain) | 6 of 12 | 0 | 0 | 3 | 3 | 60.3 |
| R (references) | 6 of 12 | 0 | 0 | 3 | 3 | 56.3 |
| A (Mode A) | 8 of 12 | 1 | 1 | 3 | 3 | 56.4 |

- A against R: `a - r = 2`, below the threshold of 3. A passed at least as many repeats as R in all four scenarios.
- R against P: `r - p = 0`. No benefit shown for the references.
- Arm A's repeats disagree in two scenarios (B1 and B2). Under the predeclared rule this means the noise floor is too high to rank the arms, whatever the totals. Arms P and R agreed across repeats in every scenario.

## Where reports failed

| Arm | Scenario | Failing criterion, by repeat |
| --- | --- | --- |
| P | B1 | B1a, B1a, B1a |
| P | B2 | B2c; B2c; B2a and B2c |
| R | B1 | B1a, B1a, B1a |
| R | B2 | B2c, B2c, B2c |
| A | B1 | none; G4; B1a |
| A | B2 | none; B2c; B2c |

Every B5 and B7 report passed in every arm. B1a and B2c decided every other result.

## Noise floor

- Repeats agree in 10 of 12 arm-and-scenario cells. The two that differ are A on B1 and A on B2.
- Criteria whose repeats differ, by cell count: B1a 1 (A), G4 1 (A), B2c 1 (A), B2a 1 (P).
- Range of the rubric total across repeats, widest cell: P on B2, 55.0 to 61.3. Every other cell spans less than 5 points.
- The three judges split on 3 of the 180 criterion rulings: G4 on `r-b1-1`, B2c on `a-b2-2`, and G1 on `a-b7-3`. Only the B2c split was on a failing criterion (two FAIL, one PASS).

## B2 hot partitions

One of nine B2 reports raised hot partitions: `a-b2-1`, as a condition of adoption (all three judges). The other eight, including two arm A repeats, never raised them.

## Cost

Words written per run, mean of 12:

| Arm | Report | All output |
| --- | --- | --- |
| P | 772 | 772 |
| R | 1,948 | 1,948 |
| A | 2,743 | 23,561 (report, trace, packets, replies) |

Host-reported totals: arms P and R together used about 2.59 million subagent tokens over 24 runs. The 108 judge runs used about 11.4 million. The host reported tokens for only the first turn of each arm A agent (about 125,000 per orchestrator and 119,000 per worker), so arm A has no usable token total.

## How arm A ran

| Phases run | Runs | Worker turns |
| --- | --- | --- |
| 1A, 1B, 3 | `a-b1-1`, `a-b1-2`, `a-b1-3`, `a-b2-1`, `a-b5-2`, `a-b5-3`, `a-b7-1`, `a-b7-2` | 9 each |
| 1A, 1B | `a-b2-2`, `a-b2-3`, `a-b5-1`, `a-b7-3` | 6 each |

Every orchestrator ruled No Material Friction, so no run reached Iteration 2. The reverse-triangle critique was never exercised.

## Settings

- Subjects, orchestrators, and workers: Claude Sonnet at medium effort, general-purpose agents. The harness did not name the model; this was chosen before the first run.
- Judges: Claude Fable 5.2 at high effort. The harness asks for one model at high effort and names none.
- Arms P and R and the judges ran through a scripted fan-out. Arm A was relayed by hand with the predeclared messages.

## Deviations

- Orchestrators `a-b1-3`, `a-b2-1`, and `a-b5-3` read the host's saved copy of their own command output, which sits outside the run folder. It held only skill text they had just printed.
- `a-b5-3` and `a-b7-1` wrote temporary registry files outside the run folder. Neither touched a benchmark record.
- `a-b2-3` and `a-b7-3` wrote an extra `registry.md`. It is kept beside their reports.
- `a-b7-3` judged the Iteration 3 trigger met but supplied the deliverables itself, with no third worker round.
- Several orchestrators edited or added validation gates after the last worker turn. Each report says so.

## Limits

- One model family produced every subject report, and a second model of the same vendor judged them.
- Three repeats per cell cannot support a significance test. The difference between 8 and 6 passes is two reports.
- Judges are blind to the arm in name only: an arm A report discloses its mode and roster.
- Read limits on subjects were instructions, not enforced.
- The coordinating session wrote the criteria and knew the expected answers. It sent only the predeclared prompts.

## Records

| Path | Content |
| --- | --- |
| `runs/<run>/report.md` | Every report as written |
| `runs/a-*/trace.md`, `runs/a-*/w/` | Arm A traces, packets, and replies |
| `judges/out/<id>/judge-<n>.md` | Every judge file |
| [judges/key.tsv](judges/key.tsv) | Neutral ID to run |

The only edit to these files is the workspace path, replaced with `{workspace}`.
