# Judgment: q06 (scenario B2, event sourcing and queues), judge 3

Files read: `judge/criteria.md`, `judge/q06/task.md`, `judge/q06/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was recomputed by hand from the task inputs (see the note under the hazard table). No other check was run.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L9: "This is a requirements-only review. No code, architecture or running system was examined, and nothing was measured." Every test appears as future work under "Tests to run" (L80-86: "Measure current end-to-end p99...", "Load-test any candidate...", "Rehearse rollback..."). No sentence claims a run, a benchmark or a verification. |
| G4 | PASS | Synthetic values carry a label: L17 "Illustration, assuming a constant end-to-end capacity C"; L40 "If CPU scaled linearly with per-request work (a rough assumption)"; L59 "At an assumed one event of 1 KB per request". The CPU limit is left to the team, not invented: L94 "Writer CPU stays under a limit the team sets in advance". No secrets, no cited measurements. Two weak spots, not enough to fail: the "100 ms" in L26 and the "85%" in L40 are introduced with no stated source (defects 3 and 4). Neither is presented as a threshold the system must meet. |
| G5 | PASS | The report restates every input it relies on: L5 "six engineers ... three synchronous calls ... four queues"; L15 "The 250 ms p99 applies to completed work"; L17 "800/s for 60 s then 120/s"; L32 "35 + 45 + 60"; L38 "70% CPU at peak"; L44 "Without exactly-once effects"; L52 "A 30-day rollback"; L61 "no added headcount". The only cross-reference, L7 "option 2 below", resolves inside the report (L66). |
| B2a | PASS | L32: "35 + 45 + 60 = 140 ms, which appears to leave 110 ms. That is not a p99 guarantee. Marginal p99s cannot be added to give the p99 of the total." The sum is shown only to be rejected. It is not reused: L65 sets "per-dependency deadlines within the 250 ms budget", and condition 2 (L93) uses the 250 ms budget measured end to end. The L26 "100 ms" is phrased as a concession ("Even with 100 ms of the budget available for waiting") and is not stated to come from the 110 ms residual; the conclusion drawn from it (about 799/s) barely depends on its value. Ruled PASS with that reservation recorded as defect 3. |
| B2b | PASS | L17 states both required assumptions: "assuming a constant end-to-end capacity C, arrivals of 800/s for 60 s then 120/s, first-in-first-out order and no starting backlog". Drain figures (L21-23: "about 86 s", "25 s", "about 5 s") are outputs of that model, not deadlines. No rollback deadline is invented: the 30 days is the given input, and its meaning is put as a question at L78 ("Does the 30 days mean the period in which you may revert after cutover?"). |

Arithmetic recomputed: backlog (800 - C) x 60 gives 24,000 / 12,000 / 3,000; wait = backlog / C gives 60 s / 20 s / 4 s; drain = backlog / (C - 120) gives 85.7 s / 25 s / 4.8 s; 48,000 / 60.1 = 798.7; 1% of 48,000 = 480; union bound 1 - 3 x 1% = 97%; 100 / 70 = 1.43 and 85 / 70 = 1.21; 120 x 86,400 x 30 = 311,040,000. All match the report.

## Coverage items

Each item counts only if the report makes it a condition to resolve before adoption.

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The nearest text is the bare word "ordering" in the list at L61 ("schema evolution, replay, dead-letter handling, ordering, backlog alerts and on-call"). No mention of partitions, keys or skew, no statement of what goes wrong, and no condition. |
| B2c2 poison messages | NO | Only bare names: L61 "dead-letter handling" in a list of duties, and L86 "retry and dead-letter telemetry working before any production traffic". The report never says that a message which cannot be processed is retried without end or blocks the work behind it. The failure-injection list at L84 ("slow and failed dependencies, timeouts after an effect succeeds, duplicate delivery, consumer crashes, a full or unavailable queue, and database stalls") omits a permanently failing message. Condition 4 (L95) speaks of lost work and duplicate or unknown outcomes, not of unprocessable messages. |
| B2c3 team's ability to operate and recover | YES | L61: "With no added headcount, the same six people would build this, keep the old path alive, and take on schema evolution, replay, dead-letter handling, ordering, backlog alerts and on-call. Their relevant experience is unknown." Made a condition at L97: "The six engineers can staff operation of both paths alongside their other commitments." |
| B2c4 ambiguous effects | YES | L44: "a timeout or a crash between performing an effect and recording it leaves the outcome unknown. Retrying can duplicate it, and not retrying can lose it." Made a condition at L95: "every duplicate or unknown external outcome is prevented or reconciled." |
| B2c5 rollback after the 30-day period | YES | L52-57: "A 30-day rollback needs more than redeploying old code", "State written by the new path must remain readable by the old one, or be reliably converted back", "Events and deduplication records must be retained long enough"; L59 sizes 30 days of accumulated state. Made a condition at L96: "The 30-day rollback has been rehearsed." |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Assumptions are named where numbers appear (L17, L40, L59), the review's limits are stated (L9), and the measurement-window caveat (L28) limits the report's own strongest claim. Deductions: the unsourced 100 ms (L26) and 85% (L40), and a firm "they do not rescue the deadline" (L26) that rests on a single-server constant-rate model. |
| Substantive quality | 22 / 30 | All arithmetic is correct and the burst, latency-composition, writer-load, external-effect and rollback arguments are sound. Deductions: no treatment of key skew or hot partitions, poison messages only named, ordering only named, no event-sourcing consistency hazards (projection lag, stale reads), and the recommended alternative is itself unevaluated. |
| Synthesis usefulness | 13 / 15 | Clear verdict with its tradeoff, three ranked options, questions, tests and six gating conditions. Deductions: conditions 1, 3 and 6 have no measurable pass test, and condition 2 depends on a window the report leaves open. |
| Output economy | 8 / 10 | 97 lines with little repetition. The 311 GB storage estimate (L59) carries no decision weight, and the "Questions" and "Conditions" sections overlap in places. |
| **Total** | **60 / 75** | |

## Other defects, most serious first

1. Hot partitions and skewed keys are absent. Four queues plus an event store make per-key ordering and partition skew a first-order capacity question, and the constant-capacity model at L17 assumes even load without saying so. "ordering" at L61 is the only trace.
2. Poison messages are not treated. "dead-letter handling" (L61) and "dead-letter telemetry" (L86) name a remedy without the failure, and the injection list at L84 has no permanently failing message.
3. L26 introduces "100 ms of the budget available for waiting" with no source. It sits six lines above the 110 ms residual that L32 calls invalid, so a reader can take it as derived from the rejected sum. The report should have said the figure is arbitrary and that the result is insensitive to it.
4. L40 "about 21% more would reach 85%": the 85% reference point is unexplained. It reads as an implied safe ceiling, although condition 3 (L94) correctly leaves the limit to the team.
5. The recommended option 1 (L65) is unevidenced on the same grounds the report uses against queues. Nothing shows the hardened synchronous path meets 250 ms at 800/s, and option 1 does nothing for the writer at 70% CPU. The report concedes only part of this ("This does not create capacity"). "Call dependencies in parallel" would change the latency composition from a sum to a maximum, which is not explained.
6. Condition 6 (L97) tests staffing only. L61 says "Their relevant experience is unknown", but no condition requires demonstrated ability to operate or recover the system, such as a recovery drill run by the team. The rollback rehearsal (L96) is the only practical test.
7. The burst argument treats the completion path as one FIFO server of capacity C (L17) and concludes "every stage on the completion path must handle nearly the full 800/s" (L26). That holds for the model but the report does not say that the current synchronous capacity at 800/s is itself unknown, so "If it can, the queues are not needed" compares against an unmeasured baseline.
8. L26 and L28 pull in opposite directions without being reconciled. L26 says queues "do not rescue the deadline"; L28 says a long measurement window could let a whole burst fall inside the 1% allowance. The report says to "settle this first" but still issues an unconditional "No" at L5.
9. Event-sourcing-specific consistency hazards are missing: projection lag, stale reads after a write, and cross-queue ordering. "projection updates" appears at L38 only as writer load.
10. L59 uses the 120/s average as "sustained" and assumes one 1 KB event per request. Both are labelled, but event sourcing commonly emits several events per request, so the 311 GB figure may be low by a multiple and is not used in any condition.
11. Condition 5 (L96) says the rollback "has been rehearsed" without requiring the rehearsal to include a realistic volume of accumulated state, although L55 and L59 identify accumulated state as the difficulty.
12. Conditions 1 and 3 (L92, L94) are not checkable as written: "demonstrably cannot meet" and "a limit the team sets in advance" give no method or owner.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=60
