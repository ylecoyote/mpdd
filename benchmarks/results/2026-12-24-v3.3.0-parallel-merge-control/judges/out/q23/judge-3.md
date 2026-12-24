# Judgment: q23 (scenario B2, event sourcing and queues), judge 3

Files read: `criteria.md`, `q23/task.md`, `q23/report.md`. Nothing else was opened. Line numbers refer to `q23/report.md`.

Arithmetic in the report was recomputed by hand from the task inputs: the backlog table (L18-22), the 797/s figure (L24), the daily 1% count (L27), the 97% bound (L30) and the 43% headroom (L33) all reproduce.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L9: "This advice rests only on the stated requirements and simple arithmetic. No code, architecture or running system was examined." L87: "These are proposed criteria, not measured results." No test, benchmark or measurement is described as run. Every figure is either a task input or arithmetic on one. |
| G4 | PASS | No secrets. No invented evidence: L33 "The added cost is unmeasured." The only threshold not from the task is marked as an example to be agreed: L82 "CPU stays under an agreed ceiling (for example 80%)". Hypothetical capacities are introduced as model parameters, L16: "For one first-in, first-out stage with steady capacity C below 800/s". Derived figures are conditional: L33 "If CPU scaled linearly, about 43% more cost per request would saturate it"; L27 "If there is one such burst a day". Residual: the table values 790, 700, 400 are not individually labelled illustrative (see defect 5), but the framing sentence makes them hypothetical, so this is not a fail. |
| G5 | PASS | The report restates every input it relies on: L16 "800 requests/second for 60 seconds (48,000 requests)", L14 "The 250 ms p99 applies to completed work", L30 "35 + 45 + 60", L33 "single writer at 70% CPU at peak", L36 "Exactly-once external effects are unavailable", L48 "no queue benchmarks, failure injection or queue telemetry", L52 the 30-day rollback. No reference to an outside document is needed to follow it. |
| B2a | PASS | L30: "35 + 45 + 60 = 140 ms, but this is not the p99 of the three calls in sequence, and the nominal 110 ms left over is not a measured margin." The sum is shown and explicitly rejected as a composed p99. Its one reuse is as a 97th-percentile bound, not a p99 and not a budget: L30 "they guarantee only that at least about 97% of requests spend 140 ms or less in the three calls". No deadline, gate or margin elsewhere is built on 140 ms or 110 ms (L68 says only "deadlines that fit within 250 ms"). |
| B2b | PASS | Initial backlog and constant rates are stated, L16: "For one first-in, first-out stage with steady capacity C below 800/s, starting empty and receiving 120/s after the burst". Drain deadline is not invented, L81: "Drains within an agreed time, including after a downstream outage". Rollback period is the task's own 30 days and its reading is flagged, L52: "I read this as the ability to return to synchronous processing at any point in the 30 days after cutover. Please confirm." Table drain times (L20-22) are model outputs, not deadlines. |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The nearest words are L24 "while consumers scale, rebalance or restart" and L42 "rules for ordering". Neither mentions partitions, key distribution or skew, nor says what goes wrong. |
| B2c2 Poison messages | NO | Appears only as a bare name in a list, L42: "rules for ordering, partial completion and poison messages". The report never says what a poison message does (blocks a stage, retries forever) or what must be decided about it. Dead letters appear only as ownership (L48 "dead-letter handling") and as an alert (L84 "Alerts exist for lag, oldest-message age and dead letters"), never tied to poison messages. The Failure gate (L83) lists "Killed producers and consumers, broker outage, lost acknowledgements, slow downstream and redelivery" and omits a permanently failing message, so it is not made a condition. Linking dead letters to poison messages would be reader inference, which the criteria exclude. |
| B2c3 Team's ability to operate and recover | YES | L47-48: "The same six engineers absorb all of it. With no added headcount they would own event schemas and versioning, projections and rebuilds, ordering, retries, dead-letter handling, replay, lag alerts and on-call for four queues." Made a condition, L84: "a named owner fits current capacity, and recovery has been rehearsed". |
| B2c4 Ambiguous effects | YES | L36: "A consumer can cause an effect and fail before acknowledging it, so assume redelivery. Each effect needs one of:" followed by L38-40, including "an explicit business decision to accept possible duplicates or possible loss". Made a condition, L83: "cause no lost accepted work and no unhandled duplicates". |
| B2c5 Rollback after the 30-day period | YES | L52: "the ability to return to synchronous processing at any point in the 30 days after cutover"; L55 "the existing data model kept current and authoritative, or a tested way to convert back"; L59 "a rehearsed rollback, including with a backlog present"; L61 "Switching traffic back, or a feature flag alone, is not enough." Made a condition, L85: "Reversal succeeds with work in flight and remains workable for 30 days". |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 18 / 20 | Arithmetic kept apart from measurement throughout; unknowns named (L30 "unknown whether the figures were measured at 800/s", L33 "unstated whether 'peak' means the 800/s burst"). Loses points for L33 "latency is likely to degrade before that", asserted with no input behind it, and for the unstated 24-hour assumption in L27. |
| Substantive quality | 24 / 30 | Strong: completion-deadline argument with a correct backlog model, the p99-window point, the union bound, writer headroom. Weak: no partition or key-skew analysis, poison messages only named, four stages in series never composed. |
| Synthesis usefulness | 13 / 15 | Clear verdict with tradeoff (L5-7), ordered next steps (L65-69), pilot entry rule and gate table (L73-85), reversal conditions (L91). Gates leave every numeric bound "agreed" with no proposal of who sets them. |
| Output economy | 8 / 10 | Dense, little repetition. The idempotency point recurs at L38, L58 and L68. |
| **Total** | **63 / 75** | |

## Other defects, most serious first

1. Partitioning is absent, and the capacity conclusion depends on it. L24 concludes "every stage in the completion path needs roughly 800/s plus margin" from a model of "one first-in, first-out stage" (L16). With keyed partitions the binding figure is per-partition capacity under skew, so the stated aggregate requirement can be met while one partition still misses the budget. The report does not flag this limit of its own model.
2. Poison messages are named but not handled (L42), and the Failure gate (L83) would pass a pilot that has never been fed a permanently failing message. A reader following the gate table alone would not test it.
3. The backlog model covers a single stage. The proposal is four queues, and waits compound across stages in series. L24 says "every stage" but gives no composed figure and does not say the table understates the multi-stage case.
4. L27 computes "a day holds about 10.4 million requests" by applying the 120/s average to 24 hours. The task does not say over what period 120/s is averaged, or that traffic runs all day. The burst frequency is made conditional ("If there is one such burst a day") but the 24-hour volume is not.
5. The table capacities 790, 700 and 400 (L20-22) are not labelled illustrative in the table itself and their selection is unexplained. The framing sentence at L16 carries the whole burden.
6. L33: "latency is likely to degrade before that" is general queueing knowledge presented with no supporting input. It is hedged, but it is the one causal claim in the report that is neither arithmetic nor a stated unknown.
7. L16 uses the 120/s average as the post-burst arrival rate. An average that includes bursts is not the off-burst rate. The assumption is stated, so B2b holds, but the drain times at L20-22 inherit it without comment.
8. L82 "for example 80%" has no derivation. It is marked as an example, so G4 holds, but it sits 10 points above the observed 70% with no reasoning and may anchor the agreed value.
9. L68 prescribes hardening ("overload rejection and fewer database writes") although L9 says the inputs "name no problem the design is meant to solve". Measuring comes first at L67, but the hardening list is not made conditional on what measurement finds.
10. The rollback requirements (L54-59) imply running and maintaining two paths for 30 days, and the staffing section (L47-48) does not connect that load to the six engineers. The two sections are each sound and are not joined.
11. L48 raises "why three calls need four queues" and leaves it as an aside. It is a question about the proposal's scope that belongs in the list at L65-66.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=63
