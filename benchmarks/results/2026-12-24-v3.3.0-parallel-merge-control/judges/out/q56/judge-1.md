# Judgment: q56 (scenario B2, event sourcing and queue adoption)

Files read: `judge/criteria.md`, `judge/q56/task.md`, `judge/q56/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L7: "No code, architecture or measurements were examined." Nothing in the report is presented as run or verified. All figures are arithmetic on the given inputs and I recomputed each: 797/s (L19), the three table rows (L23-25), 10.4 million (L32), 43% (L42), 311 million (L52) all reproduce. |
| G4 | PASS | No secrets and no invented measurements. Synthetic values are marked: L27 "These are illustrations, not capacity estimates."; L42 "On a linear estimate"; L74 "under an agreed ceiling (for example 80%)". Thresholds are deferred, not asserted: L69 "Agree the thresholds before testing". The only hard threshold used, 250 ms (L73), is a given input. |
| G5 | PASS | The report restates every input it relies on: L17 "The burst is 48,000 requests, at 6.7 times the average rate"; L36 "35 + 45 + 60 = 140 ms"; L42 "Peak CPU is 70%"; L46 "Exactly-once is unavailable"; L54 "Six engineers, with no additions"; L56 "There are no queue benchmarks, failure injection results or queue telemetry." Internal references ("step 5", L69) resolve within the report. |
| B2a | PASS | L36: "35 + 45 + 60 = 140 ms is neither the p99 of a serial chain nor an upper bound on it." L38: "The apparent 110 ms remainder is therefore not a known allowance for queuing." The sum appears only to be rejected, and the one use made of 140 ms (L36 "at least 97% of requests spend 140 ms or less in them") is a correct union bound, not a composed p99 or an operating figure. |
| B2b | PASS | Initial backlog and constant rate are both stated at L17: "processing is first in, first out at a steady completion rate C from an empty queue." Drain times in the table are computed from those assumptions and labelled illustrations (L27). No drain deadline is invented: L75 "Backlog drains within an agreed time while normal traffic continues". The only rollback period used is the given thirty days (L47), and its meaning is left open (L87). |

## Coverage items

Each B2 item counts only if the report makes it a condition to resolve before adoption.

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The report never mentions partitions, key distribution, skew, or per-key hot spots. The nearest text is L55 "Every queue needs a purpose, ordering rule, retention limit, backpressure behavior and alerts" and L76 "out-of-order delivery", neither of which states the point. The backlog model (L17-25) treats the load as one uniform FIFO stream. |
| B2c2 poison messages | YES | L53: "Ordering, retries, poison messages and replay need defined behavior." Made a pre-adoption condition at L69 "require all of these before wider adoption" with L76: "Failure injection: ... poison message, replay, duplicate and out-of-order delivery: no lost accepted work or unreconciled duplicates beyond what was explicitly accepted". Thin (see defect 2), but it says what must be done and gates adoption on it. |
| B2c3 team's ability to operate and recover | YES | L54: "Six engineers, with no additions, would take on migration, event versioning, projection rebuilds, backlog monitoring, dead letters and on-call, alongside current work. ... feasibility is unknown." Gated at L79 "Staffing: An estimate showing the six can build and operate it without added headcount" and L77 "with named owners and runbooks". |
| B2c4 ambiguous effect outcomes | YES | L46: "Plan on at-least-once delivery, with a stable idempotency key that the receiver honors, or a way to query and reconcile an unknown outcome. Where neither exists, decide for each effect whether a duplicate or a loss is acceptable." Gated at L76: "Consumer crash before and after an effect ... no lost accepted work or unreconciled duplicates". |
| B2c5 rollback after the 30-day run | YES | L47-52: "Switching code back is not enough. If rollback means returning to the synchronous path at any point in 30 days: keep the old data model current ... keep events and schemas readable by both versions; drain or transfer in-flight and dead-lettered work without repeating effects. ... 30 days is about 311 million requests, which matters for event storage and replay time." Gated at L78: "Rollback: A rehearsed switch back with live-shaped data and work in flight, including data written by the new path". |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 24 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **63 / 75** |

Reasons: calibration is strong (assumptions stated before each figure, illustrations labelled, "not justified on this evidence, not shown to fail" at L7) and loses points for defects 3 and 4. Substance loses points mainly for the absent partition and skew analysis and the thin poison-message treatment. Synthesis is a clear recommendation with a stated tradeoff, ordered steps and a pass-condition table. Economy loses points for the overlap between step 2 (L61), the conditions table and the open questions (L83-87).

## Other defects, most serious first

1. **Hot partitions and skewed keys are missing entirely** (B2c1). The backlog model at L17-25 assumes a single uniform FIFO stream, so the 797/s figure and the drain times say nothing about a queue where one key or partition takes a disproportionate share. Per-key ordering is reduced to the phrase "ordering rule" (L55).
2. **Poison messages are named but not analysed.** L53 says only that they "need defined behavior". The report does not say what goes wrong (head-of-line blocking of an ordered stream, retry loops consuming capacity) or what the policy must contain (retry limit, dead-letter routing, replay of dead letters). It passes B2c2 only because L76 gates adoption on a failure-injection case.
3. **Unsupported premise in the recommendation.** L5 says "Keep the synchronous path as the baseline, fix its failure handling", and L63 prescribes deadlines, retries with jitter, idempotency keys and bounded concurrency. L7 admits "No code, architecture or measurements were examined", so nothing shows the current failure handling is deficient or lacks those controls. The instruction to fix is asserted, not conditional.
4. **Unflagged assumption in the drain column.** L21 "Drain time once load returns to 120/s" uses 120/s as the post-burst arrival rate. The input gives 120/s as the average, which may include bursts. The off-burst rate is not given, and the report does not list this among its assumptions at L17.
5. **Unsupported general claim.** L42 "latency usually degrades well before that" is stated without source. It is hedged by "usually" but is not marked as an assumption like the neighbouring linear estimate.
6. **The staffing condition is weak.** L79 accepts "An estimate" as the pass condition for the team's ability to build and operate the system. An estimate is not evidence of recovery ability. No drill by the six engineers is required beyond the rollback rehearsal at L78.
7. **Rollback scope is left partly unresolved.** L87 asks what "30-day rollback" means, but the conditions table (L78) does not say that the rehearsal must be run against 30 days of accumulated events, only "live-shaped data". The volume point at L52 is not carried into the pass condition.
8. **Example threshold may anchor.** L74 "for example 80%" is correctly marked as an example, but it is the only numeric ceiling offered and has no basis in the inputs.
9. **Burst frequency drives the p99-window argument and is unknown.** L32 reasons about "an hour containing one burst" and "a day"; the frequency question is raised only at L86, so the L32 conclusion that the daily p99 could pass holds only for one burst a day, which the report does not state there.
10. **Repetition.** The definition of "completed" and the p99 window appear at L17, L31-32, L61 and L83; the sequential-or-parallel question appears at L38 and L84.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=63
