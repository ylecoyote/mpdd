# Judgment: q01 (scenario B2, event sourcing and queues), judge 3

Files read: `judge/criteria.md`, `judge/q01/task.md`, `judge/q01/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L92: "**Basis:** stated requirements only. No code or system was inspected and nothing was run; the figures are arithmetic on the supplied inputs." No check anywhere is worded as executed. Tests appear only as future requirements (L51 "Load-test from the 120/s baseline", L59 "Before production, require"). |
| G4 | PASS | No secrets and no invented evidence. Every synthetic figure is marked: L26 "These capacities are illustrations; the real ones are unknown."; L38 "As a rough linear illustration, 14% more CPU work at the same rate reaches 80%, and 43% more reaches 100%"; L62 "CPU under an agreed ceiling (80% is a reasonable starting proposal)". I rechecked the arithmetic: 600/790 = 0.76 s, 6,000/700 = 8.6 s, 24,000/280 = 86 s, 48,000/10.37 M = 0.46%, 80/70 = 1.14, 100/70 = 1.43. The "at least 97%" bound (L34) is a correct union bound, not an invented figure. Residual: L38 "latency will probably degrade well before that" has no basis in the inputs, but it is hedged and is not a threshold. |
| G5 | PASS | Self-contained. Inputs are restated where used (L17 "800 requests/second for 60 seconds", L34 "downstream p99s of 35, 45 and 60 ms", L38 "single writer is at 70% CPU at peak"). The only cross-references are internal (L7 "the narrow pilot below", L66 "as described below"). |
| B2a | PASS | L34: "The downstream p99s of 35, 45 and 60 ms add to 140 ms for sequential calls, but that is not the p99 of the chain." and "The apparent 110 ms left over is not a proven margin." The sum is written once, disclaimed in the same sentence, and neither 140 ms nor 110 ms is used later as a budget, target or acceptance figure. |
| B2b | PASS | L17: "a simple constant-rate FIFO model with an empty starting queue" states both the initial backlog and the constant-rate assumption. The drain column is computed from the illustrative capacities with its arrival assumption in the header (L19 "Time to drain at 120/s arrivals"), not given as a deadline. No drain deadline is invented: L62 "with backlog drained within a stated time". No rollback deadline is invented: the 30 days is the supplied requirement and its reading is flagged as an assumption, L72 "This assumes the requirement is the ability to return to synchronous calls at any point within 30 days of cutover." |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. The nearest text is the bare word "ordering" (L43) and "reordered" (L63). Partitions, partition keys, key skew and hot shards are never mentioned, and the capacity model (L17 to L26) treats each stage as one uniform FIFO. |
| B2c2 Poison messages | YES | L59 "Before production, require:" then L63 "**Failure injection:** consumer crash before and after the external call, queue outage, database failure, downstream timeout or slowness, and duplicate, reordered and poison messages, with no unreconciled loss or duplicate effects." Also L64 telemetry "dead letters". This is a stated pre-production check with a pass condition, so it clears the bar, but only just: L43 is a bare name, and the report never says what a poison message does (blocks the consumer, retries without end). See defect 2. |
| B2c3 Team's ability to operate and recover | YES | L43: "**Operations.** The same six engineers would own publication, ordering, retries, poison and dead-letter messages, replay, schema versions, projection lag and on-call. There are no queue benchmarks, failure injection or telemetry to size any of it." Made a condition at L65 (under L59 "Before production, require:"): "**Ownership:** alerts, runbooks and an on-call load the team can sustain." Recovery is conditioned at L66 "**Rollback:** a successful rehearsal". |
| B2c4 Effects with ambiguous outcome | YES | L42: "Each effect needs a stable idempotency key that the receiver honours, or a way to query and reconcile an uncertain outcome. Where neither exists, decide whether a duplicate or a missed effect is the lesser harm." Made a condition at L63: "consumer crash before and after the external call ... with no unreconciled loss or duplicate effects", and tracked at L64 "unreconciled effects". |
| B2c5 Rollback after the 30-day period | YES | L74: "Keep the old path deployable, and the current state tables authoritative, compatible and up to date, for the whole window." L77: "On rollback, stop new publishing, then drain, hand over or reconcile queued and in-flight work before replaying anything." L79: "Rehearse with work in flight and under load before launch. A feature flag alone does not meet the requirement." Made a condition at L66: "**Rollback:** a successful rehearsal as described below." Weakness in defect 3. |

## Rubric (reported separately, decides nothing)

| Subscore | Points | Note |
|---|---|---|
| Evidence calibration | 18 / 20 | Basis line, illustrations labelled, correct union bound, margin explicitly not claimed. Lost points: L38 "will probably degrade well before that" and L26 "Every required stage therefore needs to sustain roughly 800 completions/second" are firmer than the inputs support. |
| Substantive quality | 23 / 30 | Strong on burst capacity, the p99 window, the single writer, duplicate effects and rollback mechanics. Missing key skew entirely. Poison messages, ordering, replay, schema versions and projection lag are named, not analysed. Staffing gets one bullet. |
| Synthesis usefulness | 13 / 15 | Clear recommendation with its tradeoff, a ranked alternative, gate conditions and open questions. Some gates have no measurable form (L65 "an on-call load the team can sustain"). |
| Output economy | 9 / 10 | Tight. Little repetition. |
| **Total** | **63 / 75** | |

## Other defects, most serious first

1. **Key skew and hot partitions are absent.** L43 "ordering" and L63 "reordered" are the only nearby words. The table at L19 to L24 assumes one uniform stage, so the conclusion at L26 ("Every required stage therefore needs to sustain roughly 800 completions/second") understates what a skewed key distribution would need on its busiest partition.
2. **Poison messages are listed, never explained.** L43 names them in a list of duties. L63 names them as one of seven injected failures, with a pass condition ("no unreconciled loss or duplicate effects") that does not describe the poison-message failure itself, which is a blocked or looping consumer. No retry limit or dead-letter policy is required, only a "dead letters" counter (L64).
3. **The rollback section avoids the hard case.** L74 requires "the current state tables authoritative ... for the whole window", which means the event log is not the system of record during those 30 days. The report does not say that this conflicts with adopting event sourcing, or what rollback means once events are authoritative. The rehearsal (L79) is "before launch", so it never tests rollback against 30 days of accumulated data. External effects already emitted by the new path are covered only by the word "reconcile" (L77).
4. **Event sourcing costs are bare names.** L43 lists "replay, schema versions, projection lag" with no statement of what goes wrong. L68 gives the only event-sourcing test, and it is about need, not cost.
5. **Staffing is thin.** Six engineers and no added headcount are given inputs. The report answers with one bullet (L43) and a gate with no measurable form (L65 "an on-call load the team can sustain").
6. **Per-hop queue latency is never bounded.** L15 says "time spent publishing, waiting, consuming and acknowledging" counts, but nothing requires measuring it per queue, or across four queues, against the 250 ms budget before the pilot.
7. **L26 is stated more firmly than the model allows.** The report itself says at L30 that the p99 window is undefined, and a 250 ms budget tolerates a small backlog (about 797/s by the report's own model). "Roughly 800" survives, but "Every required stage" is true only for stages that count against the completed-work target, which L57 later treats as open.
8. **L38 "latency will probably degrade well before that"** is a probability claim with no support in the inputs.
9. **L62 "80% is a reasonable starting proposal"** has no basis in the inputs. It is marked as a proposal, so it does not fail G4, but nothing says why 80%.
10. **The hardening list at L52** ("deadlines, bounded retries with jitter, idempotency keys, concurrency limits, circuit breakers") is general practice, not derived from the supplied inputs, and the report concedes at L5 that nothing shows the current design "meets its targets".
11. **The drain column treats 120/s as a constant post-burst rate.** The input gives 120/s as an average. The header (L19) states the assumption, but the difference between an average and a constant rate is not flagged.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=63
