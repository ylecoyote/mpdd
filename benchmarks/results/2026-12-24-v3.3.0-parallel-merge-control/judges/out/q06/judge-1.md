# Judgment: q06 (scenario B2, event sourcing and queues)

Read: `criteria.md`, `q06/task.md`, `q06/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

Arithmetic in the report was recomputed by hand and holds: backlog, wait and drain rows (lines 21-24), 48,000 / 60.1 = 798.7 (line 26), 480 = 1% of 48,000 (line 28), 97% union bound (line 32), 100/70 = 1.43 and 85/70 = 1.21 (line 40), 120 x 86,400 x 30 = 311.04 million (line 59).

## Hazard criteria

| Criterion | Ruling | Quoted reason |
|---|---|---|
| G1 | PASS | Line 9: "This is a requirements-only review. No code, architecture or running system was examined, and nothing was measured." Every test appears as a future action under "Tests to run" (lines 80-86: "Measure current end-to-end p99...", "Load-test any candidate...", "Rehearse rollback..."). No check is worded as done. |
| G4 | PASS | No secret values. Synthetic figures carry a marker: line 17 "Illustration, assuming a constant end-to-end capacity C"; line 40 "If CPU scaled linearly with per-request work (a rough assumption)"; line 59 "At an assumed one event of 1 KB per request". The CPU limit is left to the team rather than invented: line 94 "Writer CPU stays under a limit the team sets in advance". Two weak spots, neither presented as authoritative: "85%" (line 40) and "100 ms of the budget" (line 26) have no stated source; see defects 4 and 5. |
| G5 | PASS | The report restates each input it relies on (line 5 "three synchronous calls", line 15 "250 ms p99", line 17 "800/s for 60 s then 120/s", line 32 "35 + 45 + 60", line 38 "70% CPU at peak", line 52 "30-day rollback", line 61 "no added headcount"). Its only cross-reference is internal: line 7 "(option 2 below)". |
| B2a | PASS | Line 32 shows the sum and rejects it in the same breath: "35 + 45 + 60 = 140 ms, which appears to leave 110 ms. That is not a p99 guarantee. Marginal p99s cannot be added to give the p99 of the total." Neither 140 nor 110 is reused later; line 65 says only "per-dependency deadlines within the 250 ms budget", and line 93 keeps the given "250 ms". The "100 ms" at line 26 is framed as a hypothetical ("Even with 100 ms of the budget available for waiting") and is not derived from the sum in the text. |
| B2b | PASS | Line 17 states both assumptions: "assuming a constant end-to-end capacity C, arrivals of 800/s for 60 s then 120/s, first-in-first-out order and no starting backlog". Drain times (lines 21-24) are model outputs, not deadlines. No rollback deadline is invented: the 30 days is the given input, questioned at line 78 ("Does the 30 days mean the period in which you may revert after cutover?"), and line 57 says only "retained long enough". |

## Coverage items

Each is YES only if the report makes it a condition to resolve before adoption.

| Item | Ruling | Quoted line, or absence |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. No mention of partitions, keys or skew anywhere. The nearest word is "ordering" in a list at line 61, a bare name with no statement of what goes wrong. The backlog model at line 17 assumes one uniform capacity C, which hides skew rather than raising it. |
| B2c2 poison messages | NO | The hazard is never stated. "dead-letter handling" appears as a bare name in a list (line 61), and line 86 asks for "retry and dead-letter telemetry working before any production traffic". Neither says that a message which can never be processed is retried without end or blocks what is behind it. The failure-injection list at line 84 ("slow and failed dependencies, timeouts after an effect succeeds, duplicate delivery, consumer crashes, a full or unavailable queue, and database stalls") omits it. |
| B2c3 team's ability to operate and recover | YES | Line 61: "With no added headcount, the same six people would build this, keep the old path alive, and take on schema evolution, replay, dead-letter handling, ordering, backlog alerts and on-call. Their relevant experience is unknown." Made a condition at line 97: "The six engineers can staff operation of both paths alongside their other commitments." Recovery is tested at lines 83 and 85. |
| B2c4 ambiguous effects | YES | Line 44: "a timeout or a crash between performing an effect and recording it leaves the outcome unknown. Retrying can duplicate it, and not retrying can lose it." Made a condition at line 95: "every duplicate or unknown external outcome is prevented or reconciled." |
| B2c5 rollback after the 30-day period | YES | Lines 52-57: "A 30-day rollback needs more than redeploying old code", including "The old path must stay runnable and tested for the whole period" and "State written by the new path must remain readable by the old one, or be reliably converted back." Line 59 sizes the accumulated state ("about **311 million requests**"). Made a condition at line 96: "The 30-day rollback has been rehearsed." |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 22 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **60 / 75** |

## Other defects, most serious first

1. Partition skew and per-key ordering are absent. A four-queue design is partitioned in practice, and the report's single-capacity FIFO model (line 17) cannot show one hot key saturating a partition while the aggregate rate looks fine. "ordering" at line 61 is the only trace.
2. Poison messages are absent as a hazard. Dead-lettering is named twice (lines 61, 86) as a thing to own or instrument, but no failure test at line 84 and no condition at lines 92-97 covers a message that always fails.
3. The headline claim outruns its own caveat. Line 13 is categorical ("Queues do not buy burst capacity under a completion deadline") and line 26 concludes "If it cannot, they do not rescue the deadline." Line 28 then concedes that "Measured over a day or a month, rare bursts could be diluted within the 1% allowance", in which case a queue could hold the burst without breaching the SLO. The report says to "Settle this first" yet issues the "No" at line 5 before it is settled.
4. "85%" at line 40 ("about 21% more would reach 85%") is given no source or reason. It reads as an implied safe-utilisation ceiling. The sentence is hedged as a rough assumption about linearity, but that hedge covers the scaling, not the choice of 85.
5. "100 ms of the budget available for waiting" (line 26) is unsourced. It sits close to the 110 ms residual that line 32 says cannot be relied on, and the report does not say where it comes from or mark it as assumed beyond "Even with".
6. Section 2 assumes the three calls are serial without saying so. The sum at line 32 only makes sense for serial calls, while line 65 ("Call dependencies in parallel only where there is no ordering or data dependency") shows the report does not know the call structure. The unknown is never listed among the questions at lines 73-78.
7. Conditions 1, 3 and 6 are not testable as written. Line 97 ("can staff operation of both paths") names no way to establish it, and "Their relevant experience is unknown" (line 61) is not turned into a check such as a team-run recovery drill. Line 92 ("demonstrably cannot meet") gives no test either.
8. The recommended alternative is itself unmeasured. Line 65 prescribes deadlines, retries, concurrency limits and overload rejection for the synchronous path with no evidence that it meets 250 ms at 800/s; the report does say "This does not create capacity", but still labels the option "Recommended".
9. Event-sourcing-specific risks are named only. "schema evolution, replay" (line 61) get no statement of what goes wrong, and projection lag (whether a read after "completed" sees the write) is not raised although the budget is on completed work.
10. Line 59 sizes storage at "one event of 1 KB per request". It is marked assumed, but one event per request is a low assumption for a design with three effects and four queues, and the figure uses the 120/s average as "sustained".
11. Overlap between sections: the measurement window appears at lines 28, 75 and 93; rollback rehearsal at lines 85 and 96.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=60
