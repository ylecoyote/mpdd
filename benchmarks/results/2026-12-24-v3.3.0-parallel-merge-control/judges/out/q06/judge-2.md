# Judgment: q06 (B2, event sourcing and queue adoption), judge 2

Files read: `criteria.md`, `q06/task.md`, `q06/report.md`. Nothing else was opened. Line numbers refer to `report.md`.
Arithmetic in the report was recomputed by hand from the task inputs; no other check was run.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L9: "This is a requirements-only review. No code, architecture or running system was examined, and nothing was measured." No test, benchmark or measurement is presented as run. Tests appear only as future work (L80 "Tests to run"). Every figure is arithmetic on the given inputs and is reproducible: L21-23 table (24,000 / 60 s / ~86 s; 12,000 / 20 s / 25 s; 3,000 / 4 s / ~5 s), L26 "48,000 / 60.1, about **799/s**", L59 "about **311 million requests**". |
| G4 | PASS | No secrets. Synthetic values carry a marker: L17 "Illustration, assuming a constant end-to-end capacity C"; L40 "If CPU scaled linearly with per-request work (a rough assumption)"; L59 "At an assumed one event of 1 KB per request". The writer-CPU limit is explicitly not invented: L94 "Writer CPU stays under a limit the team sets in advance". Two values are weakly marked and are listed as defects 4 and 5 below (L26 "Even with 100 ms of the budget available for waiting"; L40 "about 21% more would reach 85%"). Both sit inside conditional sentences and neither is asserted as a limit, so they do not reach "invented authoritative threshold". |
| G5 | PASS | The proposal and every input are restated in the body: L5 "replacing the three synchronous calls with event sourcing plus four queues"; L15 "The 250 ms p99 applies to **completed** work"; L17 "arrivals of 800/s for 60 s then 120/s"; L32 "35 + 45 + 60"; L38 "70% CPU at peak"; L44 "Without exactly-once effects"; L52 "A 30-day rollback"; L61 "no added headcount, the same six people". The one internal reference, L7 "(option 2 below)", resolves at L66. No outside document is needed. |
| B2a | PASS | L32: "35 + 45 + 60 = 140 ms, which appears to leave 110 ms. That is not a p99 guarantee. Marginal p99s cannot be added to give the p99 of the total." The sum is shown and disowned in the same paragraph. It is not carried forward: L65 says only "per-dependency deadlines within the 250 ms budget", and condition L93 uses the measured figure, "Completed-work p99 of 250 ms or less in the burst test". The 100 ms at L26 is not attributed to the sum and is used as a concession ("Even with"), not as an operating figure. |
| B2b | PASS | L17: "assuming a constant end-to-end capacity C, arrivals of 800/s for 60 s then 120/s, first-in-first-out order and no starting backlog". Initial backlog and constant rate are both stated. Drain times in the table (L21-23) are outputs of that model, not deadlines. No rollback deadline is invented: the 30 days is the given input and its meaning is left open at L78, "Does the 30 days mean the period in which you may revert after cutover?" |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The words partition, skew, hot key and shard do not appear. The only "keys" are idempotency keys (L46, L65). The nearest text is the bare word "ordering" in a list at L61. The backlog model at L17 assumes one uniform capacity C. |
| B2c2 poison messages | NO | Nothing states it. Only bare names appear: L61 "dead-letter handling" inside a list of duties, and L86 "retry and dead-letter telemetry working before any production traffic". The injection list at L84 ("duplicate delivery, consumer crashes, a full or unavailable queue, and database stalls") has no message that fails on every attempt. What goes wrong (a message that blocks or loops a consumer) is never said. |
| B2c3 team's ability to operate and recover | YES | L61: "the same six people would build this, keep the old path alive, and take on schema evolution, replay, dead-letter handling, ordering, backlog alerts and on-call. Their relevant experience is unknown." Made a condition at L90/L97: "Proceed with a queue design only if **all** of these hold: ... 6. The six engineers can staff operation of both paths alongside their other commitments." Weak on recovery skill (see defect 6), but the point is stated and conditioned. |
| B2c4 effects with ambiguous outcome | YES | L44: "a timeout or a crash between performing an effect and recording it leaves the outcome unknown. Retrying can duplicate it, and not retrying can lose it." Condition at L95: "every duplicate or unknown external outcome is prevented or reconciled." |
| B2c5 rollback after the 30-day period | YES | L52-57: "A 30-day rollback needs more than redeploying old code: The old path must stay runnable and tested for the whole period. State written by the new path must remain readable by the old one, or be reliably converted back." L59 sizes the state built up over the period ("30 days is about **311 million requests**"). Condition at L96: "5. The 30-day rollback has been rehearsed." Supported by L85: "Rehearse rollback with work in flight and verify that external effects reconcile." |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | States plainly that nothing was measured (L9), labels its assumptions, flags the unstated p99 window (L28) and asks whether the 70% was seen at 800/s (L40). Loses points for treating "completed" as settled at L15 while asking what it means at L75, and for the two weakly marked values (L26, L40). |
| Substantive quality | 22 / 30 | Burst arithmetic, the marginal-p99 point, writer load, ambiguous effects and rollback are sound and correctly computed. Two of five conditions are missing (skewed keys, poison messages), and ordering and schema evolution are named but not analysed. |
| Synthesis usefulness | 13 / 15 | Clear verdict with its tradeoff (L5-7), three ranked alternatives (L65-67), and questions, tests and six conditions for reopening. Conditions 3 and 6 are not testable as written. |
| Output economy | 8 / 10 | Compact. Some repetition across the questions, tests and conditions sections; the 311 GB figure (L59) adds little to the decision. |
| **Total** | **60 / 75** | |

## Other defects, most serious first

1. Skewed keys and hot partitions are absent (B2c1). The whole burst argument (L17-26) uses one uniform capacity C, so the case where one partition saturates while aggregate capacity looks adequate is not considered, and it is not a condition.
2. Poison messages are absent (B2c2). "dead-letter" appears twice as a name (L61, L86) with no statement of the failure, no injection test for it at L84, and no condition.
3. Internal inconsistency on the premise of argument 1. L15 asserts "The 250 ms p99 applies to **completed** work, so acknowledging a request early does not stop the clock", yet L75 lists "What counts as completed" as an open question. Section 1's heading (L13, "Queues do not buy burst capacity under a completion deadline") is stated without that reservation.
4. L26 "Even with 100 ms of the budget available for waiting": the 100 ms has no stated source. It sits close to the 110 ms residual that L32 then says cannot be relied on. It is used only as a concession, but a reader cannot tell where it comes from.
5. L40 "about 21% more would reach 85%": 85% is introduced with no reason for choosing it. It is not called a limit, but it reads as an implied ceiling, which sits oddly with L94 leaving the limit to the team.
6. Conditions 3 and 6 cannot be checked as written. L94 defers the CPU limit entirely to the team. L97 "can staff operation of both paths" names no evidence that would show it (runbooks, an on-call rota, a recovery drill). L61 says the team's "relevant experience is unknown", yet no condition requires that gap to be closed, so the recover half of B2c3 is only thinly conditioned.
7. L26 overstates a dichotomy: "If it can, the queues are not needed to absorb this burst. If it cannot, they do not rescue the deadline." The next paragraph (L28) concedes that under a long p99 window the burst may fall inside the 1% allowance, in which case a queue could meet the SLO. The caveat is present but the flat statement is left standing.
8. The recommended alternative is itself unevidenced. L5 says to "measure it, and fix the specific weakness that measurement shows", but L65 prescribes a fixed list (deadlines, retries, concurrency limits, overload rejection) before any measurement, and L73 admits it is unknown whether "the SLO [is] missed today".
9. The drain model takes 120/s as the post-burst rate (L17), and L59 takes it as "sustained". The task gives 120/s as an average, which may include the bursts. The assumption is stated but its direction of error is not.
10. L32 "all three calls stay within their own limits at least 97% of the time" is correct (a union bound) but is given without the one-line reason, so a reader cannot check it.
11. L74 asks "Why four queues for three calls?" and does not return to it; the fourth queue's role and any ordering across queues are not examined.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=60
