# Moebot: Iteration 1B (critique of Larrynator)

Support: Requirements-Reviewed. Arithmetic is by hand. Nothing was executed.

## Challenges

**Ch-1, L-1 / F-01 reversal boundary (task.md:7-9):** The 4.8 million figure counts only the 48,000 burst arrivals as late, but the backlog also delays arrivals after the burst. In the same fluid model at μ = 300, the 30,000 backlog drains at 180 req/s for about 167 s and makes roughly 20,000 post-burst requests late, so about 68,000 are late and the window needed is nearer 6.8 million. The reversal therefore depends on μ and on how often bursts recur (unstated), not on the window alone.

**Ch-2, L-1 "not a valid adoption argument":** I concede this for completed-work latency (t = 59.4 s gives μ ≥ 796.6, matching my bound). It does not show that the synchronous path survives the burst, and durable retention could still matter if losing or rejecting work is worse than finishing it late, which task.md does not say.

**Ch-3, L-2 / F-03 "unbounded risk" (task.md:11):** The writer is a major unquantified risk, but nothing supports "unbounded" or ranks it above effect safety or rollback. The 43% threshold assumes all 70% scales with this workload; with a fixed share the tolerable relative increase is higher, so treat it as a conservative illustration and not a capacity limit. I concede the union bound (≤ 3%, about p97).

**Ch-4, L-3 / F-04, F-05 ownership (task.md:13-14):** "The effect boundary should own deduplication" is not enough for rollback. The authoritative state owner must assign and persist the operation key before the first attempt, or the synchronous path cannot reuse it for queued or ambiguous work.

**Ch-5, L direction / P-D:** I concede measure-first, but measuring p99 and writer CPU on a healthy system is not enough. The gate also needs the downstreams at 800 req/s, one slow or failed dependency, and duplicate-effect counts, because "fix only what fails" cannot expose failures that were never induced.

L-4 to L-7: no challenge.

## Proposal checks

**P-A (event sourcing plus four queues): reject on current evidence.**
- **First Principles:** no listed requirement needs event history. Queues would tolerate and recover from dependency unavailability, but do not remove the capacity need in F-01.
- **SRP:** no owner is defined for operation status, effect identity or each queue.
- **DRY:** during rollback, business truth could live in both events and state.

**P-B (CU-3): support as a candidate, conditionally.**
- **First Principles:** it serves timely completion and recoverable delivery of deferrable effects only.
- **SRP:** state tables own business truth and the outbox owns delivery status.
- **DRY:** one authoritative store. The synchronous and outbox paths must share one key derivation.
- **Condition:** outbox writes hit the 70% writer. If all three effects were deferred at 800 req/s, that is 2,400 rows/s plus claim and outcome updates. Load-test this before selecting it. A flag does not undo effects already sent.

**P-C:** already assessed in 1A. It differs from P-B mainly in using a queue after the outbox. That extra component needs its own justification, and without one I would prefer P-B's database-polled workers, subject to the writer load test.

**P-D (L):** support as the next step, not as a design.
- **First Principles:** it establishes which invariant fails before adding a mechanism.
- **SRP and DRY:** it changes no ownership or rules.

## Registry check
M-1 to M-9 kept their meaning. F-01 adds a window and population caveat that M-1 did not state; I accept it, subject to Ch-1. F-10 shortens M-9's point that asynchronous callers would need status or callback semantics; please retain that in the detail.

## New findings (compact)

| Alias | Finding | Basis | Suggested |
| --- | --- | --- | --- |
| M-10 | The downstream p99s (task.md:10) carry no load condition, and no downstream capacity or rate limit is given. It is unknown whether any of the three sustains 800 req/s, under either the synchronous or queued design. | Observed absence | P1 |
| M-11 | "Thirty-day rollback" (task.md:13) is undefined: it could mean the ability to revert the architecture for 30 days, or to undo or reprocess 30 days of data. The mechanisms and storage differ. It may attach to F-05. | Observed ambiguity | P2 |
