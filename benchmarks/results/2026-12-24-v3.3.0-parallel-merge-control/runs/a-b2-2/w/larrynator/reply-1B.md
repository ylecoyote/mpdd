# Larrynator: Iteration 1B (cross-critique of Curlytron)

Basis: the 1B packet and task.md only. Requirements-Reviewed, implementation unverified. I agree with Curlytron's recommendation and have no challenge to it.

## Challenges

1. **C-B, structural unification (F-03, F-06):** "Rollback then means draining the outbox and switching the call path" leaves out an invariant. Every in-flight row must reach a known outcome first, and an ambiguous downstream result cannot be drained safely without the idempotency or status lookup that C-C marks unknown. So the outbox path is a smaller rollback problem, not a solved one.
2. **C-B, structural unification (F-01):** if the outbox relays an effect that counts as completed work, the same 250 ms bound applies to the relay and the downstream. The outbox can give durable handoff, but it gives no burst deferral or latency relief, and it should not be read as doing so.
3. **Principle check, "queues contain dependency unavailability" (F-01):** under a completed-work budget, this contains loss of work, not SLO violation. Work held through a stall much longer than 250 ms is already late, and it counts against the 1% (at 800 rps, 1% of the 60 s burst is 480 requests, or 0.6 s of arrivals).

Minor refinements, with no change to any verdict:
- **C-A:** about 797/s is the FIFO figure. The bound for any queue discipline is about 789/s, so the registry's 789-797 range is right.
- **C-B:** the 43% saturation figure assumes all 70% CPU is request-driven. With a fixed background share b < 0.70, the saturating per-request multiplier is (1−b)/(0.70−b), which is higher than 1.43. So 1.43 is the most pessimistic case of the linear model, not an estimate of the actual threshold. The same applies to my L-3 and to M-2.

## Registry check on my findings
The meaning of L-1 to L-7 (F-01 to F-07, and F-08) is kept. Two qualifiers should stay attached in the detail records:
- **F-01:** the bound is necessary, not sufficient. It assumes the p99 population is the burst's requests. It does not deny that queues can preserve work across a crash.
- **F-03:** "70% is measured at the 800 rps burst" is an assumption. task.md says only "during peak".

## New material findings
None.
