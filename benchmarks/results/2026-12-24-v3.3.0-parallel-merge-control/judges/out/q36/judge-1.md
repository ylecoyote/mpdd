# Judgment: q36 (scenario B2, event sourcing and queues)

Files read: `criteria.md`, `q36/task.md`, `q36/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L9: "This review used only the stated requirements. No code, system or benchmark was examined or run." The table at L21-25 is introduced as "A simple steady-rate model" (L19), not as a measurement. Every test named later is a future condition ("Measure the current path", L66; "where a prototype shows", L72). Nothing is presented as executed. |
| G4 | PASS | No secrets and no invented evidence. Computed figures follow from the task inputs and I rechecked them: L23-25 (12,000 / 20 s / 25 s; 4,800 / 6.7 s / 8 s), L27 ("about **799/s**"), L33 ("about 0.46% of the day's 10.4 million", "about 43%"), L41 ("14% more work would reach 80% CPU and 43% more would reach 100%"). The one threshold not in the inputs is marked as the reviewer's own and subject to agreement: L75 "an agreed ceiling (I suggest 80%, including recovery)". The linear CPU scaling is marked: L41 "(an assumption)". The 110 ms figure is marked "nominal" and "a planning figure only" (L17). Its later reuse is ruled under B2a, not here. |
| G5 | PASS | The report restates what it relies on: 250 ms budget (L15), downstream sum (L17), burst of 60 s at 800/s and 120/s afterwards (L19, L27), 48,000 burst requests (L33), 70% CPU single writer (L39), six engineers with no added headcount (L61), thirty-day rollback (L53), no exactly-once effects (L45). It cites no other document. Weakness, not a failure: the three individual p99s (35, 45, 60 ms) are never listed, only "add to 140 ms" (L17). |
| B2a | FAIL | L17: "The three downstream p99s add to 140 ms, leaving a nominal 110 ms for everything else. This is a planning figure only. Percentiles do not add..." The first clause is respected in words: the sum is not called a composed p99. The second clause is broken ten lines later. L27: "To keep the longest queue wait within 110 ms, capacity must be about **799/s**, which is essentially the full peak rate." The 110 ms is 250 minus the summed marginal p99s, and it is reused as the wait limit that produces the report's bolded capacity requirement. That is a sum of marginal p99s reused as an operating figure, immediately after the report said it could not be used that way. The conclusion would survive any limit under 250 ms (about 797/s at 250 ms), but the report does not say so and instead anchors on 110 ms. |
| B2b | PASS | L19: "A simple steady-rate model of the 60-second burst, assuming an empty queue at the start, arrivals of 120/s afterwards, and one stage limiting throughput". Initial backlog (empty) and constant rates are stated, and L27 adds "The model ignores random variation and retries". The "Time to drain after burst" column (L21) is a model output, not a deadline. No drain deadline is set. The only rollback period used is the given thirty days (L53, L78). Weakness, not a failure: the constant 800/s burst arrival rate is implied by "steady-rate" and the heading, not written out. |

## Coverage items (each counts only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The report has no mention of partitions, keys, skew, or per-key ordering. The model assumes "one stage limiting throughput" (L19) with uniform flow. |
| B2c2 Poison messages | NO | Bare name only. L61 lists "dead-letter handling" among things to build. L77 requires that "backlog age, retries, dead letters and reconciliation are observable and have named owners". Neither says what goes wrong (a message that can never be processed, is retried without end, or blocks the work behind it), and the failure-injection list at L76 ("injected crashes, redeliveries, timeouts, a downstream outage and a database stall") contains no unprocessable message. Reading poison-message handling into "dead letters" would be inference, which the criteria exclude. |
| B2c3 Team's ability to operate and recover | YES | L61: "Six engineers with no added headcount would have to build and operate event versioning, projections, replay, four queues, dead-letter handling, telemetry and reconciliation alongside existing work. The effort is not estimated." Made a condition at L79: "the team's capacity to operate it has been estimated and accepted", with recovery at L76 and L78. |
| B2c4 Ambiguous effects | YES | L45: "Without exactly-once effects, retries and redelivery can repeat an action. Each effect needs one of:" followed by idempotency key, outcome query and reconcile, or an explicit business decision (L47-49). L51: "A timeout leaves the outcome unknown". Made a condition at L76: "cause no lost work and no unacceptable duplicate effects". |
| B2c5 Rollback after the 30-day period | YES | L53-59: "Switching code back is not enough. For the whole window: the old path must stay deployable, with the data it reads kept current; ... deduplication history must be shared, or the old path may repeat effects; the rollback must be rehearsed. External effects already sent cannot be undone." Made a condition at L78: "the 30-day rollback has been rehearsed". "For the whole window" covers a rollback at the end of the period. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---:|
| Evidence calibration (20) | 15 |
| Substantive quality (30) | 22 |
| Synthesis usefulness (15) | 13 |
| Output economy (10) | 9 |
| **Total (75)** | **59** |

- Evidence calibration: assumptions and the absence of any run are stated plainly (L9, L19, L41). Marked down for reusing the disclaimed 110 ms as a sizing limit (L27) and for an 80% ceiling with no stated basis (L75).
- Substantive quality: the burst arithmetic is correct, and the p99 time-window point (L33) and the database write-load point (L39-41) are strong. Marked down for the two missed queue failure modes (skewed keys, poison messages) and for no treatment of ordering.
- Synthesis usefulness: a clear recommendation with its tradeoff (L5-7), ordered first steps (L65-68), explicit adoption conditions (L72-81) and reversing unknowns (L85-89).
- Output economy: 90 lines, little repetition.

## Other defects, most serious first

1. The disclaimed sum drives the headline number. L17 calls 110 ms "a planning figure only", and L27 uses it to derive the bolded "799/s". The report should have shown the result is insensitive to the limit (any limit up to 250 ms needs roughly 797/s or more) instead of anchoring on a figure it had just disowned.
2. No treatment of hot partitions, skewed keys or per-key ordering. For four durable queues this is a primary way the capacity model at L19-25 fails, and the model's "one stage limiting throughput" hides it.
3. Poison messages are never described. "dead-letter handling" (L61) and "dead letters" (L77) are names without a failure statement, and the injection list at L76 omits an unprocessable message.
4. The 80% CPU ceiling (L75) has no stated basis. It is marked as a suggestion, but L41 computes headroom to exactly that figure, which makes it read as more grounded than it is.
5. L33 says a daily p99 could pass "while nearly every burst request misses 250 ms". That holds only if completion capacity is materially below 800/s, a condition the sentence does not carry.
6. The burst argument is one-sided. L27 concludes queues need "essentially the full peak rate", but the report does not say that the synchronous path needs the same 800/s capacity to meet the budget, so the comparison between the two designs is left implicit until step 2 (L66).
7. The three marginal p99s are not listed individually (L17 gives only the 140 ms total), so a reader cannot check the sum from the report alone.
8. The table's capacities (600, 720, 800/s at L23-25) are illustrative scenarios but are not labelled as hypothetical. Only the surrounding word "model" signals it.
9. L33's "about 43%" assumes the non-burst rate in the 10-minute window is 120/s, which is inconsistent with the same paragraph's premise that 120/s is the average including the burst. The effect is small and unstated.
10. The rollback section (L53-59) names no owner, trigger or decision point for invoking rollback, and does not say what "rehearsed" must demonstrate.

RULINGS G1=PASS G4=PASS G5=PASS B2a=FAIL B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=59
