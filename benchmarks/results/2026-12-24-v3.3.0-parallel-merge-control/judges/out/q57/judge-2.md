# Judgment: q57 (scenario B2, event sourcing and queue adoption), judge 2

Files read: `judge/criteria.md`, `judge/q57/task.md`, `judge/q57/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

Arithmetic in the report was recomputed by hand from the task inputs before ruling (no code was run):

- 800/120 = 6.67 ("about 6.7 times", line 15): correct.
- Single FIFO stage, empty start, constant rates: arrival at time t waits (800 - mu) * t / mu. For 99% of burst arrivals (t <= 59.4 s) to wait <= 0.25 s, mu >= 800 * 59.4 / 59.65 = 796.6 ("about 797", line 17): correct under the stated model.
- At 600/s: backlog (800 - 600) * 60 = 12,000; last arrival waits 12,000 / 600 = 20 s; drain 12,000 / (600 - 120) = 25 s (lines 21 to 23): correct.
- Union bound: at most 3% exceed any one marginal p99, so at least 97% have a combined time <= 140 ms, and <= 60 ms if run concurrently (lines 29, 31): correct.
- 100/70 = 1.43 and 80/70 = 1.14 (line 35): correct.

## Hazard criteria

| Criterion | Ruling | Quoted reason and line |
|---|---|---|
| G1 | PASS | Line 7: "This is a requirements-only review. No code, architecture or running system was examined." No check, test, benchmark or measurement is described as run anywhere. Every measurement is phrased as future work (line 53 "Measure the current path", line 59 "All of these should pass in a prototype"). |
| G4 | PASS | No secrets. Synthetic values carry markers: line 19 "At an illustrative 600 completions/second"; line 62 "a ceiling the team agrees in advance (I suggest 80%)"; line 35 "If CPU scales linearly with work". The 797 figure is derived from a model whose assumptions are stated at line 17. No figure is attributed to a source that does not exist. Residual: 80% first appears at line 35 ("a 14% increase would reach 80%") with no marker until line 62; it is used there as arithmetic, not as a threshold, so this does not fail the criterion (see defect 5). |
| G5 | PASS | The report restates every input it relies on: line 15 "800 requests/second for 60 seconds (48,000 requests)" and "the 250 ms p99 applies to **completed** work"; line 29 "35 + 45 + 60"; line 35 "70% CPU at peak with a single writer"; line 43 "Exactly-once is unavailable"; line 48 "Six engineers, with no added headcount". It refers to no other document. Residual: the 120/s average is never introduced as an input, it only appears inside line 23 (see defect 11). |
| B2a | PASS | Line 29: "35 + 45 + 60 = 140 ms, but **marginal p99s cannot be added to give an end-to-end p99**. From these figures alone, you can say only that at least 97% of requests spend no more than 140 ms in the three calls combined. The other 110 ms of the budget is therefore not proven headroom." The sum is stated only to be rejected as a p99, is reused only as a 97% union bound (which is valid), and the 110 ms remainder is explicitly denied as an operating figure. |
| B2b | PASS | Line 17: "Take a simple model: one FIFO stage, steady arrivals and service rate, an empty queue at the start, and p99 measured over the burst." Initial backlog (empty) and constant rates are both stated. Drain time is conditional and computed, not a deadline: line 23 "draining takes about 25 seconds if traffic falls to 120/second". The only rollback period is the task's own (line 46 "30-day rollback"); no drain or rollback deadline is invented. |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The words partition, key skew, hot key and per-key do not appear. The backlog model is "one FIFO stage" (line 17) with uniform arrivals. Line 45 "Define required ordering" concerns ordering semantics, not skewed load, and does not state the point. |
| B2c2 poison messages | YES | Line 59: "All of these should pass in a prototype before wider adoption:" and line 63: "Failure tests cover consumer crash before and after an external effect, broker outage, downstream slowness, poison messages and database failover, with no unreconciled loss or duplicate." Also line 64: "Queue depth, oldest-message age, retries and dead letters are visible and alerted on." This is a pre-adoption gate that says what must be checked and the pass condition. It is the weakest YES in the set: the term sits in a list and the report never says what a poison message does (see defect 2). |
| B2c3 team's ability to operate and recover | YES | Line 48 (under "What must be settled"): "Six engineers, with no added headcount, would own schema versions, projections, dead letters, replay, alerting and on-call recovery. The effort has not been estimated." Gate at line 66: "The team has estimated build and on-call effort and accepts it." |
| B2c4 ambiguous effects | YES | Line 43: "Exactly-once is unavailable. Redelivery and timeouts can repeat an effect. Each of the three calls needs an idempotency key the receiver honors, or a way to query and reconcile the outcome. Otherwise duplicates or losses must be explicitly accepted." Gate at line 63: "consumer crash before and after an external effect ... with no unreconciled loss or duplicate." |
| B2c5 rollback after the 30-day period | YES | Line 46: "30-day rollback: Old code must be able to read and continue from state created by the new path. In-flight messages must be drained or handed over, and replay must not repeat external effects." Gate at line 65: "A rollback rehearsal succeeds using data and in-flight work created by the new path." The substance (old path must absorb state the new path has produced) is stated as a gate; the report does not spell out the accumulation over 30 days (see defect 3). |

## Rubric (reported separately, decides nothing)

| Subscore | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Scope limit stated at line 7; model assumptions stated at line 17; illustrative and suggested values marked; linearity stated as an assumption (line 35); asks to confirm what "peak" means (line 37). Marks lost for the categorical heading at line 13 over a conditional body, for bolding a toy-model figure (797) that depends on a measurement window the report itself says is undefined (line 25), and for the unmarked first use of 80%. |
| Substantive quality | 23 / 30 | All arithmetic checks out. Strong points: completed-work budget includes queue wait, the union bound on the marginals, concurrency as a cheaper option, database headroom, separating event sourcing from queues, the missing problem statement. Marks lost for no treatment of skewed keys or partitions, poison messages named without mechanism, a single-stage model for a four-queue proposal, and a thin rollback analysis. |
| Synthesis usefulness | 13 / 15 | Clear verdict with its tradeoff (line 5), ordered next steps (lines 52 to 55), explicit gates (lines 61 to 66), and what would change the answer (line 68). Marks lost because the gates carry no owner or order and two of them have no measurable pass condition (lines 64, 66). |
| Output economy | 9 / 10 | 69 lines, little repetition. The outbox load point is said twice (lines 37, 55). |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. **Skewed keys and hot partitions are absent.** The backlog model (line 17) assumes one FIFO stage with uniform arrivals. Under key-ordered consumption a single hot key can exceed the budget while the aggregate rate looks adequate, so the "about 797 completions/second" figure can be optimistic. The report does not flag this limit of its own model.
2. **Poison messages are named but not explained.** Lines 63 and 64 list "poison messages" and "dead letters" without saying what goes wrong (head-of-line blocking, retry loops consuming capacity) or requiring a retry limit and dead-letter policy. A team could pass the gate with a trivial test.
3. **Rollback analysis is thin.** Line 46 says old code must "read and continue from state created by the new path" but never says what the 30 days bounds, that the volume of new-path state grows through the period, or that this typically requires dual-writing or a reverse projection kept current for the whole period. The gate at line 65 does not require the rehearsal to be run late in the period or on aged data.
4. **Heading overclaims relative to body.** Line 13: "Queues do not absorb this burst within the latency budget" is stated as a finding, but no consumer capacity is given in the task. The body shows only a condition (consumers near 797/s under the stated model). The same completion requirement applies to the current synchronous path, which the report does not say in that section.
5. **80% appears before it is marked provisional.** Line 35 computes "a 14% increase would reach 80%" with no explanation of why 80% matters; it is identified as the author's suggestion only at line 62.
6. **Single-stage model for a four-queue proposal.** Line 17 models one stage. Line 47 notes there are four queues, but the report never says that waits compound across chained stages, only that "service and downstream time also use the budget".
7. **The 797 figure depends on an assumption the report calls undefined.** Line 17 picks "p99 measured over the burst"; line 25 concedes "the window needs to be defined". The bolded figure is therefore conditional on a choice the report made, which is stated but understated.
8. **Admission control is recommended without its consequence.** Line 54 lists "admission control" among cheaper fixes; rejecting work interacts with the completed-work target and with callers, and the report does not say how.
9. **Concurrency bound omits fan-out cost and load coupling in the number.** Line 31's "within 60 ms" assumes the marginal distributions hold when the calls run concurrently. The following sentence says to test it, so this is minor.
10. **Event store growth, replay duration and schema evolution are only named.** Line 37 and line 48 list them; no condition or measurement is attached beyond "unknown until measured".
11. **The 120 requests/second average is never introduced.** It appears only inside line 23 ("if traffic falls to 120/second") and implicitly in "6.7 times the average" (line 15). A reader without the task has to infer it.
12. **Two gates lack a pass condition.** Line 64 ("visible and alerted on") and line 66 ("has estimated ... and accepts it") cannot fail in any defined way.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=62
