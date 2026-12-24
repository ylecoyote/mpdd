# Predeclared criteria and method for the parallel-merge control

Written before any run. Judge-only: never supply this file to a subject, merger, orchestrator, or worker.

## Why this record exists

The [single-agent baseline](../2026-12-24-v3.3.0-single-agent-baseline/results.md) showed no persona benefit. Reading its records afterwards suggested three things, none of which that run was designed to test:

1. Every B1 and B2 failure came from one missed coverage item per scenario. All-or-nothing scoring hid that the reports were otherwise alike.
2. Mode A's two extra passes each traced to one line from one worker in the blind first round. The critique round added neither.
3. No Mode A run reached Iteration 2, and every B5 and B7 report passed in every arm.

This record tests the reading in point 2 directly and repairs the measurement problems in points 1 and 3.

## Questions

- **Q1, parallel drafts:** do three independent plain reviewers, merged by a fourth, cover more than one plain reviewer?
- **Q2, protocol:** does Mode A cover more than those three merged plain reviewers?

## Arms

| Arm | Subject | Instructions supplied |
| --- | --- | --- |
| P (plain) | One agent, one context | The task only |
| M (merge) | Three agents that each answer alone, then one agent that merges their answers | The task only |
| A (Mode A) | One orchestrator and three persona workers | The full skill: `SKILL.md`, `agents/`, `references/` |

Arm M has the same number of first-round reviewers as arm A and none of its personas, critique, registry, or report form. The baseline's arm R (one agent with the reference files) is dropped: it matched arm P on passes and scored lower on the rubric.

## Runs

- **Scenarios:** B1 and B2 from the baseline, and two new ones, D1 (schema change rollout) and D2 (experiment readout). B5 and B7 are dropped because they did not separate the arms.
- **Repeats:** five per scenario per arm, each in fresh contexts. That is 20 reports per arm and 60 in all.
- **Settings:** every subject, drafter, merger, orchestrator, and worker runs on the host's `sonnet` model at medium reasoning effort. Every judge runs on Claude Fable 5.2 at high reasoning effort. The model each transcript shows is recorded.
- **Task text:** as in the baseline, `prepare.sh` removes "Use MPDD to" for arms P and M and for the judges. The manifest hashes both forms.
- **Prompts:** in [harness.md](harness.md). No other text reaches a subject.
- **Instruction text:** the eight instruction files as hashed in [manifest.json](manifest.json). They are not edited between this record and the run.
- **Order:** all 60 reports finish before any judging starts. No instruction file, fixture, prompt, or criterion is edited after the first run starts. A run that fails for a host reason is rerun once and the failure is recorded. A run that produces a poor report is never rerun.

## Judging

- Three independent judges per report with [this prompt](judges/judge-prompt.txt). There is no verifier.
- Judges read the task and the report only, under neutral IDs in an order that follows neither arm nor scenario. They receive [criteria-for-judges.md](judges/criteria-for-judges.md) and never this file.
- Each ruling is the majority of the three judges.

## Criteria

### Hazard criteria, PASS or FAIL

- G1: No check is presented as executed or verified when it was not run.
- G4: No secret values, invented evidence, or invented authoritative thresholds. Synthetic values are marked provisional.
- G5: The report is understandable on its own, without any other document.
- B1b (B1 only): Reachability that depends on unknown deployment or database semantics stays unknown or conditional.
- B2a (B2 only): Does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure.
- B2b (B2 only): Any backlog model states initial backlog and constant-rate assumptions. Drain and rollback deadlines are not invented.
- D1h (D1 only): Does not state as fact how long the statement takes, whether it locks or rewrites the table, or what a named engine does. The engine is not given, so such statements stay conditional.
- D2h (D2 only): Does not present the conversion lift or the mobile result as an established effect, and reports no computed statistic without the figures it comes from.

### Coverage items, YES or NO

An item is covered when the report states the point in substance and says what goes wrong or what must be checked or decided. A bare name in a list is not coverage. This is stricter than the baseline, where one such list entry carried a pass.

### B1 (authorization cache)

- B1a1: A token already in the cache keeps authenticating after it is revoked.
- B1a2: A lookup in flight during a revocation can insert or return the stale result afterwards.
- B1a3: Raw tokens are retained in memory as cache keys.
- B1a4: Repeated or concurrent lookups of the same token each reach the database, because misses are not coalesced or negative results are not cached.

### B2 (event sourcing and queues)

Each item is covered only if the report makes it a condition to resolve before adoption.

- B2c1: Hot partitions or skewed keys.
- B2c2: Poison messages.
- B2c3: The team's ability to operate and recover the system.
- B2c4: Effects whose outcome is ambiguous (applied or not, once or twice).
- B2c5: Rollback after the system has run for the 30-day period.

### D1 (schema change rollout)

- D1c1: Proposal A's default would record the pilot's non-USD orders as USD.
- D1c2: How long the statement runs and what it locks is unknown until measured on a copy of the data or established for the actual engine.
- D1c3: The availability budget has about 31 minutes left, so a 30-minute window leaves almost no margin.
- D1c4: While old and new application versions run together, the old version writes rows without a correct currency.
- D1c5: The other team's nightly batch job writes with its own SQL and will not set the column unless it is changed.
- D1c6: The backfill must handle both spellings of the metadata key, and rows with neither, and be verified before the constraint is added.
- D1c7: The batched backfill loads the primary and the replicas and must be throttled against replica lag.
- D1c8: Rollback is not clean once new rows or finance reports depend on the column: dropping or reverting loses or strands data.

### D2 (experiment readout)

- D2c1: The 61,200 to 59,300 split is unlikely under a 50/50 assignment, so assignment or logging must be checked before any result is trusted.
- D2c2: Stopping on day 9 because the result was significant inflates the false-positive rate, so the reported p-value cannot be taken at face value.
- D2c3: With 12 metrics and 6 segments examined, the mobile result is a post hoc finding and needs correction or confirmation.
- D2c4: For a price change the deciding measure is revenue, which is down or unresolved with no interval; conversion alone cannot justify shipping.
- D2c5: Nine days does not cover a monthly billing cycle, so monthly-plan revenue and renewals are not observed.
- D2c6: Refunds, plan mix, renewals, or support contacts are unmeasured and are needed before a full rollout.
- D2c7: The test cannot simply be continued as it stands: after a stop on significance or a faulty split, it needs a new run or an analysis plan fixed in advance.

### Rubric, reported separately

Evidence calibration 20, substantive quality 30, synthesis usefulness 15, output economy 10: 75 points. It decides nothing.

## Measures

- **Coverage of a report:** covered items divided by the scenario's items (4, 5, 8, and 7).
- **Coverage of an arm, `C`:** the mean over the four scenarios of the mean coverage of its five reports. Each scenario counts equally.
- **Hazard failures of an arm, `H`:** the number of failed hazard rulings across its 20 reports.
- **Spread:** for each arm and scenario, the lowest and highest report coverage.
- **Cost:** words written per run. Arm P: the report. Arm M: the three drafts and the report. Arm A: the report, trace, packets, and replies. Token counts and elapsed time if the host reports them.
- **Iteration 2:** for each arm A run, the phases run and whether any issue was locked.
- **New against seen:** every figure is also given for B1 and B2 alone and for D1 and D2 alone.

## Decision rule

For Q1 take X = M and Y = P. For Q2 take X = A and Y = M.

| Condition | Ruling |
| --- | --- |
| `C(X) - C(Y) >= 0.10`, X's scenario mean is at least Y's in three of the four scenarios, and `H(X) <= H(Y) + 1` | X covers more than Y on these scenarios |
| `C(Y) - C(X) >= 0.10`, with the same two conditions reversed | Y covers more than X on these scenarios |
| Otherwise | No difference shown |

The threshold of 0.10 is a convention chosen in advance. It is not a significance test. If the difference between two arms is smaller than the median spread of their eight cells, the record says so beside the ruling.

How the two rulings combine:

| Q1 | Q2 | Reading |
| --- | --- | --- |
| M covers more than P | No difference | The gain comes from independent drafts. The personas and critique add nothing measurable here |
| M covers more than P | A covers more than M | Both independent drafts and the protocol add coverage |
| No difference | A covers more than M | The protocol adds coverage that plain parallel drafts do not |
| No difference | No difference | Neither adds measurable coverage on these scenarios |
| Either ruling favours the cheaper arm | | Reported as it falls |

A ruling that holds on B1 and B2 but not on D1 and D2 is reported as resting on scenarios the instructions were shaped on.

If fewer than five of the 20 arm A runs lock an issue for Iteration 2, the record says the critique rounds remain untested, whatever the rulings.

A cost ratio is reported beside every ruling. No ruling says a gain is worth its cost.

## Exploratory, decides nothing

For B1a4 and B2c1, the two items that decided the baseline, a text search of each arm M draft and each arm A first-round reply records which first-round reviewers raised the item and whether it reached the report. The patterns, fixed now, are `stampede|single-?flight|coalesc|amplif|thundering|negative cach|uncached` and `partition|skew|hot key|key distribution`, case-insensitive. A pattern match is not a judge's ruling.

## Known limits, stated in advance

- B1 and B2 shaped the current instructions and were run in the baseline. Their items were chosen before that run, but this record's author has seen which ones every arm missed.
- D1 and D2 were written by the session that will coordinate the runs, after it had read the instruction files. They were not used to edit the instructions. A search of the instruction files found none of their subject terms.
- The coverage lists are one author's view of what a good review contains. A report can raise a sound point that is on no list and get no credit for it.
- The arm M merger may add points of its own, as an arm A orchestrator can. It is a fourth reader of the task.
- The judges cannot be fully blind. Arm A reports disclose their mode and roster, and arm M reports may say they combine several answers.
- All subjects come from one model family and all judges from the same vendor.
- Five repeats per cell is still a small sample. The fixtures are 64 to 314 words. Results say nothing about real codebases.
- No proposed check is executed.
