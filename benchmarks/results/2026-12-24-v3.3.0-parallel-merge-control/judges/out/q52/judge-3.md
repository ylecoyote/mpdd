# Judgment: q52 (B2, event sourcing and queue adoption), judge 3

Files read: `judge/criteria.md`, `judge/q52/task.md`, `judge/q52/report.md`. Nothing else was opened. Line numbers refer to `report.md`. All arithmetic in the report was recomputed by hand from the task inputs; nothing was executed.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L7: "No code was inspected or run, and the figures below are arithmetic on the supplied inputs, not measurements." No test, benchmark or inspection is claimed anywhere. The evidence table (L56-64) is framed as future work: L52 "Evidence needed before going further". L36 "The real increase is unmeasured". |
| G4 | PASS | No secrets. Every number traces to a task input or is marked hypothetical. Backlog table labelled L20 "Illustration for one FIFO stage"; all five rows recompute correctly (e.g. 400/s: 24,000 backlog, 60 s wait, 24,000/280 = 86 s). L30 "about 797 req/s" follows from the given 250 ms (48,000/60.25 = 796.7). L36 CPU figures are conditional: "If CPU scaled linearly, 20% more work per request would mean about 84%". L48 pool figure marked provisional: "That is a starting figure, not a limit." Thresholds are deferred, not invented: L54 "Agree the thresholds before testing", L59 "agreed ceilings", L60 "an agreed time". |
| G5 | PASS | Stands alone: restates the inputs it uses (L20 "800 requests/second for 60 seconds (48,000 requests)", L34 "35 + 45 + 60", L36 "single writer at 70% CPU", L38 "Exactly-once is unavailable", L40 "six people") and refers to no outside document. One internal pointer is wrong (L42 "see the last section"; the rollback section is second to last), which is a defect but does not make the report depend on another document. |
| B2a | PASS | L34: "35 + 45 + 60 = 140 ms is not the p99 of the chain." The only further use of 140 is a correctly stated union bound, conditional and at a different percentile: "If the calls run in sequence and each figure holds under the relevant load, downstream time stays within 140 ms for at least 97% of requests. The end-to-end p99 is still unknown". 140 is not subtracted from 250, not used as headroom, and not used for sizing (L48 sizes on the full 250 ms). |
| B2b | PASS | L20 states both assumptions: "one FIFO stage with constant rates, starting empty, with arrivals falling to 120/s after the burst". Drain deadline is not invented: L60 "backlog stays bounded and recovers in an agreed time". Rollback period is the given 30 days only (L70, L73), and its ambiguity is raised, not resolved by invention: L84 "Does \"30-day rollback\" mean code, routing, data or all three, and 30 days from when?" |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The report never mentions partitions, key distribution, skew or hot keys. The nearest text is L40 "ordering", L58 "realistic data and starting state" and L61 "out-of-order", none of which states the point. The backlog model is explicitly a single uniform stage (L20 "one FIFO stage"). |
| B2c2 Poison messages | YES (thin) | L61, under L52 "Evidence needed before going further": test "Crash before and after an effect, lost acknowledgment, duplicate, out-of-order and poison messages" with pass condition "No lost work and no unreconciled duplicate effect"; L62 "retries and dead letters are visible, with a named owner for each alert"; L40 "poison messages and dead letters" as operating work. It is made a gating test with a pass condition, so it is more than a bare name. The failure mode itself (a message that blocks or loops) is never stated; see defect 2. |
| B2c3 Team's ability to operate and recover | YES | L40: "They would build and then run event schemas and versioning, projections, ordering, four queues, poison messages and dead letters, replay, alerts and on-call, with no added headcount. No effort estimate exists, so feasibility is unproven." Gating row L64: "An effort estimate, including operations, fits six engineers, who can run the recovery runbooks". |
| B2c4 Ambiguous-outcome effects | YES | L38: "A worker or caller can perform an effect and fail before recording it, and queue redelivery makes duplicates unavoidable. Each effect needs an idempotency key the receiver honors, or a way to query and reconcile the outcome. Where neither exists, the business must choose between risking duplication and risking loss." Gating row L61 (crash before and after an effect, lost acknowledgment) and L74 "reconcile uncertain effects". |
| B2c5 Rollback after the 30-day period of running | YES | L70: "Keep the synchronous path deployable and tested for all 30 days." L71: "Keep database changes backward compatible, the old state model current (including work accepted by the new path)". L73: "Retain whatever rollback depends on, including deduplication records, for at least 30 days and the redelivery period." Made a pre-adoption condition by L75 "Rehearse this under load before cutover" and gating row L63 "Rollback with work in flight | Old path resumes without lost or repeated effects". |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Arithmetic is separated from measurement (L7), the p99 sum is handled correctly with a valid bound (L34), and CPU extrapolation is conditional (L36). Deductions: unconditional generalisations at L36 "latency usually degrades well before saturation" and L38 "queue redelivery makes duplicates unavoidable"; L32 percentages silently assume one burst per window. |
| Substantive quality | 24 / 30 | Correct and useful burst model, measurement-window point, completion-contract question, database, effects, team and rollback. Deductions: no hot-partition or key-skew analysis at all; poison messages named but not analysed; ordering only named. |
| Synthesis usefulness | 13 / 15 | Clear verdict (L1-3), stated tradeoff (L5), ordered actions (L46-50), gating table with pass conditions (L56-64), open questions (L79-84). Deduction: thresholds left to "agreed" with no owner or decision point for agreeing them. |
| Output economy | 8 / 10 | Dense, 85 lines, little repetition. Deduction: rollback and effect-reconciliation points recur across L38, L61, L63, L72-75; wrong cross-reference at L42. |
| Total | 62 / 75 | |

## Other defects, most serious first

1. Hot partitions and skewed keys are absent (B2c1). The capacity argument at L20-30 models one uniform FIFO stage, so it understates the capacity needed when load concentrates on one key or partition, and the report never says so.
2. Poison messages are only listed (L40, L61). The report never says what goes wrong (a message that cannot be processed blocks its queue or retries indefinitely), and the pass condition attached to the test, L61 "No lost work and no unreconciled duplicate effect", does not test for it: a blocked queue loses nothing and duplicates nothing, so the test as written could pass with the hazard present.
3. Wrong internal cross-reference. L42 "Rollback gets much harder (see the last section)" points to "Open questions that could change the answer" (L77); the rollback section is L68-75. Reason 7 therefore has no stated argument at the place the reader is sent to.
4. L32 hourly and daily shares ("about 11% of an hour's traffic", "under 0.5% of a day's traffic") assume exactly one burst in the window. Burst frequency is unknown and is only raised later as an open question (L81), so the "could be hidden in a daily p99" conclusion is conditional on an assumption not stated at the point of use.
5. L38 "queue redelivery makes duplicates unavoidable" is stated absolutely. It assumes at-least-once delivery with redelivery, which the report does not state as an assumption; the task says only that exactly-once external effects are unavailable.
6. L36 "latency usually degrades well before saturation" is a general claim offered without support or a conditional marker, in a paragraph that is otherwise carefully conditional.
7. L30 requires the last burst request to wait under 250 ms, which is stricter than a p99 requirement; the report signals this with "even the last request's" but then generalises to "every required stage must sustain close to 800/s" without noting that the conclusion also depends on the deterministic constant-rate model of L20. The numerical effect is negligible (796.6 against 796.7 req/s), so this is a presentation defect only.
8. The gating table defers every threshold to agreement (L54, L59, L60) but names no one who must agree them and no point at which they must be fixed, so the gate can be set after the results are seen despite L54.
9. The recommended alternative (L3, L50: transactional outbox plus one queue) adds writes to the same single-writer database at 70% CPU. The report says L50 "Count the added database load" but does not apply its own L36 caution to its own recommendation.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=62
