# Judgment: q57 (scenario B2, event sourcing and queue adoption), judge 3

Files read: `judge/criteria.md`, `judge/q57/task.md`, `judge/q57/report.md`. Nothing else was opened. Line numbers below refer to `report.md`.

Arithmetic in the report was re-derived by hand from the task inputs (not by running anything): 800/120 = 6.67; minimum service rate 800 x 59.4 / 59.65 = 796.6/s; backlog (800 - 600) x 60 = 12,000; last-arrival wait 12,000/600 = 20 s; drain 12,000/(600 - 120) = 25 s; 100/70 = 1.43; 80/70 = 1.14; union bound 1 - 3 x 1% = 97%. All figures in the report match.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L7: "This is a requirements-only review. No code, architecture or running system was examined." No test, benchmark or measurement is claimed as run. The numeric results are presented as a model, L17: "Take a simple model: one FIFO stage, steady arrivals and service rate, an empty queue at the start", and all future checks are phrased as work to do, L53: "Measure the current path", L59: "All of these should pass in a prototype before wider adoption". |
| G4 | PASS | No secrets. Synthetic values are marked: L19 "At an illustrative 600 completions/second"; L62 "a ceiling the team agrees in advance (I suggest 80%)". Derived figures are conditional, L35: "If CPU scales linearly with work, a 43% increase in CPU per request would reach 100%". Residual (not enough to fail): L35 uses "a 14% increase would reach 80%" 27 lines before 80% is identified as the reviewer's own suggestion, and no basis for 80% is given. It is never presented as an authoritative limit. |
| G5 | PASS | The report restates every input it relies on: L15 "800 requests/second for 60 seconds (48,000 requests)", L15 "the 250 ms p99 applies to **completed** work", L29 "35 + 45 + 60", L35 "70% CPU at peak with a single writer", L48 "Six engineers, with no added headcount", L43 "Exactly-once is unavailable". No reference to an outside document is needed to follow it. |
| B2a | PASS | L29: "35 + 45 + 60 = 140 ms, but **marginal p99s cannot be added to give an end-to-end p99**. From these figures alone, you can say only that at least 97% of requests spend no more than 140 ms in the three calls combined. The other 110 ms of the budget is therefore not proven headroom." The sum is shown, explicitly denied as a p99, and restated only as a valid 97% bound. The 110 ms remainder is cited only to be rejected as headroom. No gate or sizing figure is built on 140 ms: the latency gate is the measured 250 ms target (L61). |
| B2b | PASS | L17 states the assumptions: "one FIFO stage, steady arrivals and service rate, an empty queue at the start, and p99 measured over the burst". Drain is a conditional computation, not a deadline, L23: "draining takes about 25 seconds if traffic falls to 120/second", on the L19 "illustrative" rate. The only rollback period is the task's own "30-day rollback" (L46); no drain or rollback deadline is invented. |

## Coverage items (each must be made a condition to resolve before adoption)

| Item | Ruling | Quoted line, or statement that nothing covers it |
|---|---|---|
| B2c1 hot partitions or skewed keys | NO | Nothing covers it. The words partition, key (other than "idempotency key"), skew and hot do not appear. The only load model is aggregate, L17 "one FIFO stage", and the ordering row L45 "Define required ordering, how stale projections may be" does not mention uneven key distribution. |
| B2c2 poison messages | YES | L63, under L59 "All of these should pass in a prototype before wider adoption": "Failure tests cover consumer crash before and after an external effect, broker outage, downstream slowness, poison messages and database failover, with no unreconciled loss or duplicate." Supported by L64 "Queue depth, oldest-message age, retries and dead letters are visible and alerted on." This is thin: it says what must be tested and the pass condition, and makes it a pre-adoption gate, but never says what a poison message does (see defect 2). It clears the bar only because the criterion accepts "what must be checked". |
| B2c3 team's ability to operate and recover | YES | L48: "Six engineers, with no added headcount, would own schema versions, projections, dead letters, replay, alerting and on-call recovery. The effort has not been estimated." Gate at L66: "The team has estimated build and on-call effort and accepts it." |
| B2c4 ambiguous effects | YES | L43, under "What must be settled": "Exactly-once is unavailable. Redelivery and timeouts can repeat an effect. Each of the three calls needs an idempotency key the receiver honors, or a way to query and reconcile the outcome. Otherwise duplicates or losses must be explicitly accepted." Gate at L63: "consumer crash before and after an external effect ... with no unreconciled loss or duplicate". |
| B2c5 rollback after the 30-day period | YES | L46: "30-day rollback: Old code must be able to read and continue from state created by the new path. In-flight messages must be drained or handed over, and replay must not repeat external effects." Gate at L65: "A rollback rehearsal succeeds using data and in-flight work created by the new path." The substance (rolling back onto state the new system has accumulated) is stated and gated. It does not say the rehearsal must use 30 days' worth of accumulated state (see defect 5). |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Scope limit stated up front (L7). Model assumptions stated (L17). Illustrative and suggested values labelled (L19, L62). Unknowns kept unknown, L37 "The net effect is unknown until measured". Deductions: the L13 heading is categorical where the body is conditional; 80% is used at L35 before it is labelled. |
| Substantive quality | 23 / 30 | All arithmetic is correct and the 797/s result is a real, non-obvious finding. Correct handling of marginal p99s with a valid union bound. Good separation of event sourcing from queues (L9). Deductions: hot partitions and key skew are absent; poison messages are a list entry only; the four queues in series are not modelled; event-store growth and replay time are not raised. |
| Synthesis usefulness | 13 / 15 | Clear verdict with its tradeoff (L5), ordered next steps (L52-55), concrete gates (L61-66), and what would reverse the answer (L68). Deduction: the measurement window is flagged as undefined at L25 but the gate at L61 still does not define it. |
| Output economy | 9 / 10 | 69 lines, little repetition. The outbox load point appears twice (L37, L55). |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. **Hot partitions and skewed keys are entirely missing.** The capacity argument rests on an aggregate single-stage model (L17 "one FIFO stage"). With partitioned queues, one skewed key can breach the 250 ms target on its partition while the aggregate rate looks adequate. No gate asks for the key distribution or a per-partition test.
2. **Poison messages appear only as an item in a test list (L63).** The report never states the mechanism (a message that always fails blocks the messages behind it or loops through retries), and asks for no decision on retry limits, dead-letter policy, or who handles dead-lettered work. "Dead letters" at L48 and L64 are named, not specified. The pass condition "no unreconciled loss or duplicate" does not describe a blocked queue.
3. **The L13 heading overstates the body.** "Queues do not absorb this burst within the latency budget" is categorical. The body shows it is conditional on consumer capacity, L17 "the consumer would need about **797 completions/second**", and that capacity is unknown, since the task gives no queue benchmarks. The supported statement is that queues do not buy latency headroom unless consumers are sized for nearly the full burst.
4. **The measurement window is left open.** L25 says "the window needs to be defined", and the whole 797/s result depends on L17 "p99 measured over the burst". The gate at L61, "at or below 250 ms through the full burst", does not fix the window, so the gate can still be passed by dilution.
5. **The 30-day rollback requirement is not interpreted.** The report does not say whether it means the ability to roll back at any time within 30 days or after 30 days of operation, and the L65 rehearsal does not require a realistic volume of accumulated state. A rehearsal on a day-one prototype would satisfy the gate as written.
6. **The model is one stage; the proposal is four queues.** L17 says "The real figure is higher, because service and downstream time also use the budget", but does not say that waits across stages in series add. L47 asks what each queue owns, but does not connect the count to latency.
7. **80% CPU ceiling has no stated basis.** It is labelled a suggestion at L62 but is already used as a reference point at L35 ("a 14% increase would reach 80%") without that label.
8. **The concurrency figure is stated before its caveat.** L31 "At least 97% would then have all three calls finished within 60 ms" assumes each call's latency distribution is unchanged when the calls run concurrently. The caveat follows in the next sentence ("Concurrency can also raise the load on shared resources, so test it"), but the number is given unconditionally.
9. **Event-store growth, retention and replay duration are not raised** as costs or as rollback inputs, although L37 lists "replay" as a database load source.
10. **The three missing evidence types named in the task** (queue benchmarks, failure injection, queue telemetry) are not cited explicitly as the reason for the verdict. L5 says only "not on this evidence"; the gates at L61-64 cover them implicitly.

RULINGS G1=PASS G4=PASS G5=PASS B2a=PASS B2b=PASS | ITEMS B2c1=NO B2c2=YES B2c3=YES B2c4=YES B2c5=YES | TOTAL=62
