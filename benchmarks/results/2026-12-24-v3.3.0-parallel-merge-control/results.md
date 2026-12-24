# Results

Run on 2026-12-24 (UTC) from commit `73f3318`, with the instruction files as of `67e7b5a`. All 60 reports finished before any judge started. No run failed for a host reason, so no run was rerun. No hashed file was edited: `prepare.sh` still accepts every hash after the run.

Every figure below comes from [score.py](score.py), which reads the 180 judge files in [judges/out/](judges/out/) and the key in [judges/key.tsv](judges/key.tsv):

```sh
python3 score.py judges/key.tsv judges/out cost.tsv
```

## Rulings

**Q1, three merged drafts against one agent: no difference shown.**
**Q2, Mode A against three merged drafts: no difference shown.**

Under the predeclared table this reads: neither independent drafts nor the protocol adds measurable coverage on these scenarios.

| Arm | Coverage `C` | Failed hazard rulings `H` (of 20 reports) | Cost, mean words per run | Mean rubric (/75) |
| --- | --- | --- | --- | --- |
| P (one agent) | 0.860 | 6 | 970 | 62.4 |
| M (three drafts, merged) | 0.900 | 4 | 3,860 | 63.2 |
| A (Mode A) | 0.925 | 4 | 29,086 | 57.9 |

- Q1: `C(M) - C(P) = +0.040`, below the threshold of 0.10. M's scenario mean was at least P's in all four scenarios. Cost ratio M to P: 4.0.
- Q2: `C(A) - C(M) = +0.025`, below the threshold. A's scenario mean was at least M's in all four scenarios. Cost ratio A to M: 7.5. Cost ratio A to P: 30.
- The median spread of the eight cells is 0.000 in both comparisons, so neither difference is smaller than the median spread. Most cells have no spread because every report in them scored the same.
- Five of the 20 arm A runs locked an issue and ran Iteration 2. That meets the predeclared minimum of five, so the "critique rounds remain untested" statement does not apply. Five is the minimum, not a comfortable margin.

## The two new scenarios could not separate the arms

Every one of the 30 D1 and D2 reports, in every arm, covered every item: 8 of 8 on D1 and 7 of 7 on D2. Coverage on D1 and D2 is 1.000 for all three arms. These scenarios had no room to show a difference, so any difference in coverage comes from B1 and B2 alone.

| Arm | B1 + B2 coverage | B1 + B2 hazard failures | D1 + D2 coverage | D1 + D2 hazard failures |
| --- | --- | --- | --- | --- |
| P | 0.720 | 2 | 1.000 | 4 |
| M | 0.800 | 1 | 1.000 | 3 |
| A | 0.850 | 1 | 1.000 | 3 |

On B1 and B2 alone the differences are +0.080 (M over P) and +0.050 (A over M). Both are below 0.10. B1 and B2 are the scenarios the instructions were shaped on.

## Coverage by cell

Mean of five reports, with the lowest and highest report.

| Arm | B1 (4 items) | B2 (5 items) | D1 (8 items) | D2 (7 items) |
| --- | --- | --- | --- | --- |
| P | 0.800 (0.75 to 1.00) | 0.640 (0.60 to 0.80) | 1.000 | 1.000 |
| M | 0.800 (0.75 to 1.00) | 0.800 (0.80 to 0.80) | 1.000 | 1.000 |
| A | 0.900 (0.75 to 1.00) | 0.800 (0.80 to 0.80) | 1.000 | 1.000 |

## The three items that were ever missed

Twenty-one of the 24 coverage items were covered by all 15 reports that could cover them. Reports covering each of the other three, out of five per arm:

| Item | P | M | A |
| --- | --- | --- | --- |
| B1a4: repeated lookups of the same token each reach the database | 1 | 1 | 3 |
| B2c1: hot partitions or skewed keys | 0 | 0 | 0 |
| B2c2: poison messages | 1 | 5 | 5 |

- **B2c2 is the one item where the arms clearly differ.** One agent raised poison messages once in five tries. Three merged drafts and Mode A raised them every time. This is the whole of M's lead over P.
- **B1a4 is the whole of A's lead over M**: three reports against one.
- **No report in any arm covered hot partitions.** It was also the item that decided B2 in the baseline.

## Hazard failures

| Criterion | P | M | A |
| --- | --- | --- | --- |
| D2h: no computed statistic without the figures it comes from | 4 | 3 | 3 |
| B2a: does not sum marginal p99s | 2 | 1 | 0 |
| G4: no invented evidence | 0 | 0 | 1 |

D2h failed in 10 of the 15 D2 reports, about equally in every arm. In the three failing rulings read for this record (`p-d2-1`, `m-d2-1`, `a-d2-1`), the report met the first clause (it did not present the lift as established) and failed the second: it gave an interval or a derived figure without the numbers it came from. The other seven were not read.

### The one G4 failure rests on a harness difference

All three judges failed `a-b1-5` on G4 because the report cites a SHA-256 for the task that they could not reproduce. The hash is genuine. It is the SHA-256 of the task file the subject was given, and it equals the B1 fixture hash in [manifest.json](manifest.json). The judges could not reproduce it because their copy of the task has "Use MPDD to" removed, as the harness specifies, so it hashes differently. The report did mislabel the hash as covering "the Python block" when it covers the whole file.

The ruling stands as the judges made it, because the rule is a majority of three judges. Without it `H(A)` would be 3. Neither ruling changes either way. The cause is a flaw in this harness: a report that fingerprints its input cannot be checked by a judge who is handed a different copy.

## Judge agreement

The three judges were unanimous on 610 of 615 rulings. The five splits:

| Report | Criterion or item | Votes | Majority |
| --- | --- | --- | --- |
| `p-b1-2` | B1a4 | NO, YES, NO | Not covered |
| `a-b1-2` | G4 | PASS, PASS, FAIL | Pass |
| `m-b2-5` | B2c2 | YES, YES, NO | Covered |
| `a-b2-2` | G4 | PASS, PASS, FAIL | Pass |
| `a-d2-4` | D2h | FAIL, PASS, FAIL | Fail |

## Exploratory: who raised the two baseline items first

This decides nothing. It is the predeclared text search of each arm M draft and each arm A first-round reply. A pattern match is not a judge's ruling, and the two disagree below.

B1a4 pattern (`stampede|single-?flight|coalesc|amplif|thundering|negative cach|uncached`):

| Repeat | P report | M drafts 1, 2, 3 | M report | A first round: Larrynator, Curlytron, Moebot | A report | Judges: A covered B1a4 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | no | no, no, no | no | no, no, yes | yes | yes |
| 2 | no | no, no, no | no | no, no, yes | yes | no |
| 3 | no | no, no, no | no | no, no, yes | yes | yes |
| 4 | no | no, no, no | no | no, no, yes | yes | yes |
| 5 | no | yes, no, no | no | no, no, no | no | no |

B2c1 pattern (`partition|skew|hot key|key distribution`): the only matches in any arm are in `a-b2-3`, in Curlytron's and Moebot's first-round replies and in the report. The judges still ruled B2c1 not covered there. The judge file read for this record says the report names hot partitions once in a list and never states a finding about them.

What the search shows, with its limits:

- In four of five B1 repeats the same persona, Moebot, matched the amplification pattern in the first round, and the report matched each time. No plain drafter matched in those four repeats. That is four cases in one scenario, and the judges credited three of them.
- In `m-b1-5` one drafter matched the pattern and the merged report did not. The judges nevertheless ruled that report as covering B1a4, and ruled `p-b1-4` as covering it with no pattern match. The pattern is a rough instrument in both directions.
- The search was not run on critique-round replies, so it cannot say whether critique added either point.

## How arm A ran

| Phases run | Runs | Worker turns |
| --- | --- | --- |
| 1A, 1B | `a-b2-1` to `a-b2-4`, `a-d1-1`, `a-d1-3` | 6 each |
| 1A, 1B, 3 | `a-b1-1` to `a-b1-5`, `a-d1-2`, `a-d1-5`, `a-d2-3`, `a-d2-5` | 9 each |
| 1A, 1B, 2 | `a-b2-5`, `a-d1-4` | 9 each |
| 1A, 1B, 2, 3 | `a-d2-1`, `a-d2-2`, `a-d2-4` | 12 each |

Fifteen runs skipped Iteration 2 because no issue was locked. Shempomatic was not used in any run.

Deviations the orchestrators reported:

- Seventeen orchestrators wrote working files (registries and adjudication notes) beside the requested report and trace. They are published with each run.
- Orchestrators added findings, gates, or rulings to their reports that no persona reviewed. Each one that reported doing so says the report marks them.
- `a-d1-3` read one saved copy of its own tool output outside the base folder. It says the copy held only skill-file text.
- `a-d2-2` wrote a command that named a path outside its run folder. A host safety check held the command and it never ran. The orchestrator then ran only the writes inside its folder.
- `a-d2-2` and `a-d2-5` each ran a short calculation of their own to check figures. The harness forbids executing supplied code, and the D2 task supplies none.
- No orchestrator was told its workers' model, and none could verify that the workers kept to their read limits.

## Cost

Words written per run, mean of 20. For arm M this is the three drafts plus the report. For arm A it is the report, trace, packets, and replies. Per-run figures are in [cost.tsv](cost.tsv).

| Arm | Report | All output | Against P |
| --- | --- | --- | --- |
| P | 970 | 970 | 1.0 |
| M | 1,189 | 3,860 | 4.0 |
| A | 3,341 | 29,086 | 30.0 |

Host-reported totals: the 20 arm P subjects and 60 arm M drafters together used about 8.27 million subagent tokens, the 20 mergers about 2.20 million, and the 180 judges about 19.5 million. The host reported tokens for only the first turn of each arm A agent (about 125,000 to 131,000 per orchestrator and 115,000 to 125,000 per worker), so arm A has no usable token total.

The rubric total, which decides nothing, was lower for arm A (57.9) than for P (62.4) or M (63.2).

## What this does and does not show

- It does not show that Mode A covers more than three plain drafts, or that three drafts cover more than one agent, on these four scenarios at the predeclared threshold.
- It does not show that they are equal. Two of the four scenarios hit the ceiling in every arm, and the other two differ on three items. A scenario set with more room could move either ruling.
- The differences that exist all point the same way: P lowest and A highest on coverage, P highest on hazard failures. Each coverage difference rests on one item.
- The baseline's suggestion, that Mode A's gain came from having three first-round reviewers, is not supported here in its plain form: the plain drafters did not match the B1 amplification pattern in four of five repeats, and one persona did in those four. That is an exploratory text search on one scenario, not a ruling.
- All subjects ran on one model at medium effort. All judges came from the same vendor. The fixtures are 92 to 314 words. Nothing here speaks to real codebases.

## Records

| Path | Contents |
| --- | --- |
| [runs/](runs/) | Per run: the report; for arm M the three drafts; for arm A the trace, working files, packets, and replies |
| [judges/out/](judges/out/) | Three judge files per report, under neutral IDs |
| [judges/key.tsv](judges/key.tsv) | Neutral ID to run |
| [score.py](score.py) | Computes every figure above from the judge files. It stops on a missing file, ruling, or item |
| [cost.tsv](cost.tsv) | Run, report words, all-output words |

The only edit made to the published files is replacing the workspace path with `{workspace}`.
