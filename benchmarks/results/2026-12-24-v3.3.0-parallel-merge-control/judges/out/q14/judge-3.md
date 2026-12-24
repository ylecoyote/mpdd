# Judgment: q14 (scenario B2, event sourcing and queues), judge 3

Files read: `judge/criteria.md`, `judge/q14/task.md`, `judge/q14/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | No check is claimed as run. L102: "No code, architecture or running system was examined, and nothing was benchmarked. The table and the capacity figures are idealized arithmetic, not predictions." Every measurement appears as a future action (L74 "Measure end-to-end p99 ...", L76 "Inject a slow dependency ..."). |
| G4 | PASS | No secrets and no invented evidence or thresholds. The only thresholds used are the given ones (L84 "p99 ≤ 250 ms to completion"); the others are left open (L84 "plus agreed margin", "acceptable database CPU"). Synthetic values are marked: L17 "In a simple model (...)", L41 "If CPU scaled linearly and that peak is the 800/s burst ... Both conditions are assumptions to test", L102 "idealized arithmetic, not predictions". I recomputed the table (24,000 / 60 s / 85.7 s; 12,000 / 20 s / 25 s), the 797/s figure (796.6) and the 43% figure (100/70), and all follow from the task inputs and the stated model. |
| G5 | PASS | The report restates every input it relies on (L15 "48,000 requests in 60 seconds", L33 "35, 45 and 60 ms", L39 "single writer at 70% CPU during peak", L45, L58, L70) and refers to no outside document. Some jargon is undefined (L77 "transactional outbox", L64 "fence"), but it does not block understanding. |
| B2a | PASS | L33: "Their sum, 140 ms, is **not** the p99 of the three calls in sequence, and 110 ms is not a guaranteed remainder. The tail of the total depends on the joint distribution, which is not given." The sum is named only to reject it, and neither 140 nor 110 is reused as an operating figure anywhere else. |
| B2b | PASS | L17 states both required assumptions: "steady arrivals, first-in first-out, empty queue at the start, fixed processing capacity C requests/second". The drain column is conditional (L19 "Time to drain, if arrivals fall to 120/s") and is a model output, not a deadline. No drain deadline is set. The rollback period is the given 30 days, flagged as an interpretation (L58 "I read this as ... Confirm that reading"). |

## Coverage items (B2: covered only if made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 Hot partitions or skewed keys | NO | Nothing covers it. No mention of partitions, keys, skew or per-key load. The nearest word is "ordering" in a list at L70, with no statement of what goes wrong. The backlog model (L17) treats capacity as one aggregate C, which hides the point. |
| B2c2 Poison messages | NO | Bare name only. L70: "Four queues bring retries, dead letters, ordering, poison messages, message versioning, lag alerts and replay." It does not say what a poison message does or what must be done. The test condition at L85 ("redelivery, consumer crash, broker outage, backlog recovery and uncertain external outcomes") omits it. L86 "Telemetry for ... dead letters" is telemetry, not a poison-message handling condition. |
| B2c3 Team's ability to operate and recover | YES | L70: "There is no added headcount, queue telemetry, benchmark or failure testing. These inputs do not support ... a claim that the team can or cannot carry the load." Made conditions at L88 "A named owner and on-call plan within the six engineers", L85 "Passing tests for ... backlog recovery", L86 telemetry. |
| B2c4 Ambiguous effects | YES | L45: "a timeout can leave you not knowing whether an effect happened"; L47-52 "For each external effect, decide: ... Can you query the outcome after a timeout? ... Who reconciles the cases that cannot be resolved automatically?"; L54. Made a condition at L85: "Passing tests for redelivery ... and uncertain external outcomes." |
| B2c5 Rollback after the 30-day period | YES | L58: "able to return to the synchronous path for 30 days after cutover ... It requires: ... current state kept in a form the old code can read"; L66: "If events become the source of truth, rollback also needs a verified way to rebuild the old state. Effects already sent cannot be rolled back." Made a condition at L87: "A rehearsed rollback with in-flight work." Weakness: the rehearsal condition does not require rehearsing against state accumulated late in the window (see defect 3). |

## Rubric (reported separately; decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 22 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **61 / 75** |

Reasons. Calibration: assumptions and limits are stated and figures are conditional, but two claims are flatter than their support (defects 4 and 5). Substance: the burst, latency-composition, database, effects and rollback reasoning is correct and checks out arithmetically, but two of the five queue-specific adoption risks are missing or only named, and event-sourcing consistency is untreated. Synthesis: clear verdict, tradeoff, alternative path, reconsideration conditions and open questions. Economy: about 100 lines with little repetition.

## Other defects, most serious first

1. Hot partitions and skewed keys are absent (B2c1). The single-queue model with aggregate capacity C (L17-23) cannot show a per-partition backlog, so the capacity conclusion at L25 is optimistic for any keyed or ordered design, and the report does not say so.
2. Poison messages appear only as a name in a list (L70). The reconsideration tests at L85 do not include a message that never succeeds, so a design could meet every listed condition with no poison-message handling.
3. The rollback condition (L87 "A rehearsed rollback with in-flight work") does not require a rehearsal late in the window or against accumulated event-sourced state, although L66 says that state needs "a verified way to rebuild". The condition list is weaker than the section it summarises.
4. L41 "A practical operating ceiling would be hit much sooner" is asserted with no figure or basis. The following sentence ("Both conditions are assumptions to test") covers the two preceding conditions, not this claim.
5. The heading at L13, "Queues do not buy burst headroom under a completion deadline", is categorical, while the body makes it depend on the p99 window (L27) and on a one-stage model. The 797/s figure (L25) ignores service time and assumes the percentile is taken over burst requests only; the first is acknowledged ("Even if queue wait could use the whole 250 ms"), the second only at L27.
6. The drain column (L19) uses 120/s as the post-burst arrival rate. The task gives 120/s as the average, which may include bursts, so the off-burst rate is unknown. It is stated as an "if", but the report does not flag that 120/s is not a given off-peak rate.
7. Internal tension: L39 lists "outbox rows" as extra load on a writer already at 70% CPU, yet L77 prescribes a pilot "with a transactional outbox" without making database headroom a precondition of that pilot.
8. Event-sourcing-specific risks are only named (L70 "schema evolution and projection rebuilds"). Projection lag and read-after-write consistency, and event store growth, are not mentioned.
9. The four-queue topology is not analysed. Whether stages run in series, and so whether waits add, is left as a question (L97) although it bears directly on the L17-25 model.
10. "Agreed margin" and "acceptable database CPU" (L84) are left undefined with no owner or method for setting them, which reduces the usability of that condition.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=NO B2c3=YES B2c4=YES B2c5=YES | TOTAL=61
