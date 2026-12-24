# Judgment: q56 (scenario B2, event sourcing and queue adoption), judge 2

Files read: `judge/criteria.md`, `judge/q56/task.md`, `judge/q56/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | No check is claimed as run. L7: "No code, architecture or measurements were examined." L7 also: "This means \"not justified on this evidence\", not \"shown to fail\"." L56: "There are no queue benchmarks, failure injection results or queue telemetry." All figures are arithmetic on the given inputs, and every test appears as a future pass condition (L69: "Agree the thresholds before testing"). |
| G4 | PASS | No secrets, no invented measurements. Synthetic values are marked: L27 "These are illustrations, not capacity estimates." for the 750/600/400 rows; L74 "an agreed ceiling (for example 80%)"; L42 "On a linear estimate, about **43% more CPU work** (100/70 − 1)". The bold "C of at least about 797 requests/second" (L19) is derived under assumptions stated at L17 ("Assume that ... p99 is assessed over the burst, and that processing is first in, first out at a steady completion rate C from an empty queue"), not asserted as a threshold. I rechecked the arithmetic: 797 (59.4×800/59.65 = 796.7), table rows (3,000 / 4 s / 4.8 s; 12,000 / 20 s / 25 s; 24,000 / 60 s / 85.7 s), 10.4 million per day, 311 million per 30 days, and 97% (union bound) all hold. |
| G5 | PASS | Self-contained. The inputs are restated where used (L17 "The burst is 48,000 requests, at 6.7 times the average rate"; L36 "35 + 45 + 60 = 140 ms"; L42 "Peak CPU is 70%"; L54 "Six engineers, with no additions"). Internal references only (L69 "the trial in step 5"). No outside document is needed. |
| B2a | PASS | The sum is written only to be rejected. L36: "35 + 45 + 60 = 140 ms is neither the p99 of a serial chain nor an upper bound on it." L38: "The apparent 110 ms remainder is therefore not a known allowance for queuing." The only reuse of 140 is as a correct ≥97% bound (L36: "these figures only guarantee that at least 97% of requests spend 140 ms or less in them"), not as a composed p99 or operating figure. The parallel case is also refused (L36: "60 ms is not the combined p99 either"). |
| B2b | PASS | Backlog model states both assumptions. L17: "at a steady completion rate C from an empty queue" (initial backlog zero, constant rate). Drain column is conditional on a stated arrival rate (L21 header: "Drain time once load returns to 120/s") and labelled illustrative (L27). No drain deadline is invented: L75 "Backlog drains within an agreed time while normal traffic continues". Rollback uses only the given 30 days and queries its meaning (L87: "Does \"30-day rollback\" mean reverting to the old path at any point in 30 days, restoring earlier state, or something narrower?"). |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The nearest text is L55 "Every queue needs a purpose, ordering rule, retention limit, backpressure behavior and alerts" and L53 "Ordering, retries, poison messages and replay need defined behavior". Neither mentions partitions, key distribution, skew or a hot key, and the backlog model at L17 to L25 treats completion rate as one aggregate C. |
| B2c2 Poison messages | YES | Thin but more than a bare name. L53: "Ordering, retries, poison messages and replay need defined behavior." Made a pre-adoption condition at L69 ("require all of these before wider adoption") with L76: "Failure injection \| Consumer crash before and after an effect, queue outage, slow or timed-out downstream, poison message, replay, duplicate and out-of-order delivery: no lost accepted work or unreconciled duplicates beyond what was explicitly accepted". Supported by L77 "dead letters ... visible and alerted". The report never says what a poison message does (see defect 3). |
| B2c3 Team's ability to operate and recover | YES | L54: "Six engineers, with no additions, would take on migration, event versioning, projection rebuilds, backlog monitoring, dead letters and on-call, alongside current work. No estimate or current workload is given, so feasibility is unknown." Condition at L79: "Staffing \| An estimate showing the six can build and operate it without added headcount", plus L77 "with named owners and runbooks" and L78 "A rehearsed switch back". |
| B2c4 Ambiguous effects | YES | L46: "Plan on at-least-once delivery, with a stable idempotency key that the receiver honors, or a way to query and reconcile an unknown outcome. Where neither exists, decide for each effect whether a duplicate or a loss is acceptable." Condition at L76: "Consumer crash before and after an effect ... no lost accepted work or unreconciled duplicates beyond what was explicitly accepted". |
| B2c5 Rollback after the 30-day period of running | YES | L47 to L52: "Switching code back is not enough. If rollback means returning to the synchronous path at any point in 30 days: keep the old data model current, with its write cost counted, or prove a tested backfill; ... drain or transfer in-flight and dead-lettered work without repeating effects. External effects already made cannot be undone. At a sustained 120/s, 30 days is about 311 million requests, which matters for event storage and replay time." Condition at L78: "Rollback \| A rehearsed switch back with live-shaped data and work in flight, including data written by the new path". |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 25 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **64 / 75** |

Notes on the scores. Calibration: assumptions are stated before each derived number and unknowns stay unknown; marks lost for the categorical section heading at L15 and the unsourced generalisation at L42. Substance: the burst model, the window analysis and the p99 treatment are correct and non-obvious; marks lost for the missing skew analysis, the name-only treatment of poison messages, and a rollback section with no reconciliation method. Usefulness: clear verdict, ordered alternative, testable gate table; marks lost because the gate applies to "wider adoption" only and the trial is ungated. Economy: tight, with a little repetition between the "would have to solve" list and the conditions table.

## Other defects, most serious first

1. **Key skew and hot partitions are absent**, and the capacity argument depends on their absence. L17 to L27 model a single aggregate completion rate C. With per-key ordering (which L55 "ordering rule" implies may be required) one hot key caps throughput well below aggregate consumer capacity, so the "797/s" figure can be met in aggregate while a partition still misses the budget. The report never says this.
2. **The pass conditions gate only "wider adoption", not the first trial.** L69: "A stated need would justify the trial in step 5 ... require all of these before wider adoption". Step 5 (L64) puts an outbox and a queue on the single writer at 70% CPU with only "count the added database load" as a guard. No failure-injection, telemetry or rollback condition is attached to the trial itself.
3. **Poison messages are named, not analysed.** L53 and L76 list the term. The report does not state the failure (a message that always fails blocks an ordered queue or loops in retry), nor require a retry cap, a dead-letter policy or a redrive procedure. "Need defined behavior" is the whole instruction.
4. **Section heading overstates a conditional result.** L15: "Queues cannot defer much of the burst if work must complete within 250 ms" reads as a finding; it holds only under the L17 assumptions (FIFO, p99 over the burst alone, "completed" means all effects). The body then lists two readings that reverse it (L31, L32).
5. **Unsupported generalisation.** L42: "latency usually degrades well before that" has no source and no figures. The linear CPU estimate beside it is labelled, this clause is not.
6. **"Fix its failure handling" presumes a defect the inputs do not state.** L5 and step 4 (L63) prescribe deadlines, retries with jitter, bounded concurrency and overload responses. L7 says no code or architecture was examined, so whether the current path lacks these is unknown. It should read as "verify and, where missing, add".
7. **The daily-window argument assumes one burst per day.** L32: "Over a day at a 120/s average (about 10.4 million requests), it is under 1%". Burst frequency is not in the inputs; the report asks about it only at L86 and does not condition L32 on it. Three or more such bursts a day pass 1%.
8. **The 97% statement carries an unstated premise.** L36 is valid only if the three marginal p99s were measured over the same request population and at the same load. L38 raises the load question but does not tie it back to the 97% claim.
9. **Drain column hides two assumptions.** L21 to L25 assume arrivals fall instantly to exactly 120/s and consumers hold the full rate C throughout the drain. Only the first is in the header. The chosen rates (750, 600, 400) are arbitrary and the choice is not explained.
10. **Rollback has no reconciliation method for divergent state.** L48 offers "keep the old data model current ... or prove a tested backfill" but does not say how correctness of the dual-written model is verified over 30 days, or who decides when the rollback obligation ends.
11. **Event-store contention on the single writer is not raised.** L42 treats added load as CPU only. Append ordering and concurrency conflicts on one writer, and their effect on the 250 ms budget, are not mentioned.
12. **Thresholds have no owner.** L69 "Agree the thresholds before testing", L74 "an agreed ceiling", L75 "an agreed time": the report does not say who agrees them or on what basis, which leaves the gate table unusable until someone fills it in.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=64
