# Judgment: q24 (scenario B2, event sourcing and queues), judge 1

Files read: `judge/criteria.md`, `judge/q24/task.md`, `judge/q24/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L7: "It rests on the stated requirements alone: no code, architecture or runtime data was examined, and nothing was tested." L100: "I do not know whether the current design meets the latency budget or survives the burst." No statement anywhere presents a test, benchmark or measurement as run. The gate table (L83-89) is framed as future tests (L81: "the pilot should pass these gates"). |
| G4 | PASS | No secrets. Synthetic values are marked: L28 "These are illustrative capacities, not measurements."; L42 "As a rough linear illustration only ... The real added cost is unknown"; L81 "gates, which are my proposals and not given requirements"; L86 "a ceiling agreed in advance (I suggest 80% ...)". Time limits are left open, not invented: L85 "an agreed time", L87 "recovery within an agreed time". Arithmetic checked and consistent with the task inputs (12,000/600 = 20 s; 12,000/480 = 25 s; 6,000/700 = 8.6 s; 6,000/580 = 10.3 s; 600/790 = 0.76 s; 70 x 1.21 = 84.7; 70 x 1.43 = 100.1; 4.8M/120 = 11.1 h; 800 x 0.25 = 200). The unmarked "110 ms" on L28 is ruled under B2a, not here. |
| G5 | PASS | The report restates every input it relies on: L19 "800 req/s for 60 s, or 48,000 requests"; L32 "35 + 45 + 60"; L40 "single writer at 70% CPU at peak"; L46 "Exactly-once external effects are unavailable"; L56 "30 days after cutover"; L67 "no added headcount". It cites no other document. One forward reference (the 110 ms on L28 is derived only on L32) is resolved inside the report. |
| B2a | FAIL | First half met: L32 "35 + 45 + 60 = 140 ms, but percentiles do not add ... They do not give the p99 of the sum, so the apparent 110 ms of headroom is not assured." Second half violated: L28 "To keep even the queue wait under 110 ms through the whole burst, a stage needs about 798 req/s." The 110 ms is 250 minus the summed marginal p99s (140), and it is used there, without any caveat at the point of use, as the queue-wait allowance from which a capacity figure (798 req/s) is derived. That is reuse of the sum as an operating figure, four lines before the report itself says the figure "is not assured". Close call, ruled against the report: the conclusion drawn ("every required stage must handle essentially the peak rate anyway") does not depend on the exact threshold, but the figure is still used. |
| B2b | PASS | Assumptions stated: L19 "For one required stage that completes C req/s (C below 800), with constant arrivals and an empty FIFO queue at the start, the backlog after 60 s is (800 − C) × 60". Drain assumption stated in the column header, L21: "Drain time once arrivals fall to 120 req/s". Drain times are model outputs under those stated assumptions, labelled L28 "illustrative capacities, not measurements", not deadlines. No drain or rollback deadline is invented: L85 "drains its backlog in an agreed time"; the only rollback period used is the given 30 days (L56, L60, L88). |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The report has no mention of partitions, partition keys, key skew or hot keys. The nearest words are "ordering" (L67, L95) and "reordering" (L87), which do not state the point. |
| B2c2 poison messages | YES | L87 gate, under L81 "Before production, the pilot should pass these gates": test "Crashes before and after each effect and acknowledgment, broker loss, slow consumer, duplicates, reordering, poison messages", pass condition "No lost or unaccounted-for work; duplicates suppressed or reconciled; recovery within an agreed time". Supported by L89 "Alerts on queue depth, oldest-message age, retries and dead letters" and L67 "Each queue needs a stated purpose, owner and failure policy." Thin: the report never says what a poison message does (blocks consumption or loops on redelivery); it is a YES only because a pre-production test with a pass condition is stated. |
| B2c3 team's ability to operate and recover | YES | L67: "They would own publication, retries, poison messages, ordering, schema evolution, projections, replay, reconciliation, alerting, on-call and the migration, with no added headcount. There are no queue benchmarks, failure injection results or telemetry to size that load." Gate L89: "Operations: Alerts on queue depth, oldest-message age, retries and dead letters; named owners; exercised runbooks". L87: "recovery within an agreed time". |
| B2c4 ambiguous effects | YES | L46: "a handler can run more than once, for example if it performs an effect and crashes before acknowledging. Each external effect needs one of:" followed by L48-50 (idempotency key, outcome query, reconciliation with a named owner). L52: "Replaying events must never repeat external effects." Gate L87: "duplicates suppressed or reconciled". |
| B2c5 rollback after the 30-day period | YES | L56: "being able to return to the synchronous path at any point in the 30 days after cutover, including day 29. That requires:" followed by L58-61. L63: "Rollback cannot undo external effects already sent." Gate L88: "Rollback rehearsal with messages in flight and data representing 30 days: Old path restored with no lost or repeated effects". |

## Rubric (reported separately; decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 16 / 20 |
| Substantive quality | 23 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **60 / 75** |

Reasons. Calibration: scope and limits are stated up front (L7) and at the close (L100), illustrations and proposals are labelled, but the 110 ms is used uncaveated on L28 and one generality is asserted without support (L42). Substance: the burst model, the percentile argument, the measurement-window point (L71) and the split of queues from event sourcing (L11) are correct and useful; hot partitions are absent, poison messages are named only, and the model covers one stage of a four-queue design. Synthesis: a clear verdict with its tradeoff (L5, L9), ordered next steps, gates and deciding questions. Economy: dense, little repetition; L36 is unused.

## Other defects, most serious first

1. L28 uses "110 ms" as the queue-wait allowance and derives "about 798 req/s" from it. The figure comes from subtracting summed marginal p99s from the budget, is not explained until L32, and is there called "not assured". Basis of the B2a FAIL.
2. Hot partitions and skewed keys are not mentioned at all, so the queue capacity model (L19-28) treats a stage as one uniform FIFO and the gates (L83-89) contain no skewed-key load test.
3. Poison messages appear only as a name in two lists (L67, L87). The failure mode, a retry cap, and a dead-letter policy are never stated as requirements; only alerting on dead letters is (L89).
4. The conditions are attached to a different design from the one asked about. The gates (L81-89) apply to a pilot of "one queue, without event sourcing" (L79). The report never states what must hold before adopting the proposal as posed (event sourcing plus four queues); a reader has to carry the gates over.
5. The backlog table models "one required stage" (L19). The proposal has four queues; backlog moving between stages in series is not modelled or flagged as unmodelled.
6. The drain column (L21) assumes arrivals drop to 120 req/s as soon as the burst ends, but L71 says the 120 req/s average may include the burst ("if the 120 req/s average includes the burst"). The post-burst rate is therefore unknown and the report uses it without noting the conflict.
7. L28 "about 798 req/s" is rounded the wrong way: the constraint (800 − C) x 60 / C ≤ 0.110 gives C ≥ 798.5, and at 798 the wait is 0.150 s. Minor.
8. L32 "at least 97% of requests spend no more than 140 ms" is stated as a guarantee. It holds only if all three marginal p99s apply to the same request population under the same load; that condition is raised on L34 but not attached to the claim.
9. Two different unanchored CPU reference points: 85% on L42 (no reason given for choosing it) and a suggested 80% ceiling on L86. Both are labelled as illustration or suggestion, but they are not reconciled.
10. L42 "Latency usually degrades before saturation." A general claim with no basis offered.
11. L36 (about 200 requests in flight) is not used by any recommendation, gate or question.
12. L74 "Reduce database load where profiling points." gives no check, target or owner, unlike the other steps.

RULINGS G1=PASS G4=PASS G5=PASS B2a=FAIL B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=60
