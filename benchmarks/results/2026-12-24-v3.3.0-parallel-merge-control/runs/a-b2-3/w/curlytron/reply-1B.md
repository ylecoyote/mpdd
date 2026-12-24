# Curlytron, Iteration 1B (informed cross-critique)

Requirements-Reviewed; nothing executed; implementation unverified.

## Challenges to Moebot

- **M-1 / F-01:** Don't only size consumers for the burst; bound the backlog with admission control so that hidden lag becomes an explicit, counted rejection, with no durable queue needed for that. This trades lateness for refused work, so it is valid only with an agreed rejection limit (CUR-12).
- **M-2 / F-04:** A separate event store would take appends off the writer but opens the commit/publish gap in M-11 (F-15), so it moves the risk rather than removing it. A-1 adds no planned durable writes (idempotency records could add some), and the claim that saturation "stops every request path" assumes that every path needs this writer.
- **M-3 / F-03:** Legacy state need not be "kept current for every event" if the existing state write never stops being authoritative and events are only derived from it. That removes the reverse-state work, while ownership of in-flight effects and downstream duplicates remains.
- **M-10 / F-14:** Without event sourcing, replay of long-lived history disappears as a requirement; a single outbox still needs old and new code to read its unsent rows across a rollback, which is a much smaller compatibility window only if rows drain promptly.
- **M-9 / F-13:** "One bad message can stall an ordered partition" depends on ordering that no stated input requires (task.md:3-15). Settle the ordering requirement first; unordered retry with a bounded dead-letter path may avoid the stall.
- **M-5 / F-08:** The capacity burden is mostly a property of the chosen topology, not a fixed cost to staff around. Each of the four queues and the event store should have to justify itself against a named requirement, and none currently does (F-05, F-11).
- **A-1 containment ("deadlines", "idempotency keys where supported"):** A deadline does not cancel a remote effect, so it creates an unknown outcome on every timeout. Where a downstream has neither idempotency nor status lookup, an automatic retry is unsafe and A-1 needs a stated reconciliation owner (CUR-13).
- **Moebot gate order (checks 1-3):** Make check 1 a kill switch before any queue build. If all effects must complete within 250 ms, the crash and rollback drills for queues are unnecessary unless another requirement justifies them.

## Proposal guard (once each)

**A-0, event sourcing plus four queues: reject for now.**
- First Principles: no stated requirement needs replayable state or deferred execution, and neither removes duplicate external effects.
- SRP: authority over business state and completion can split across the current database, the log, projections and queues.
- DRY: completion, retry and deduplication rules risk being restated per consumer and in the rollback path. This is inferred, as there is no code.

**A-1, keep synchronous calls, measure and contain: select as the baseline to test, not as proven adequate.**
- First Principles: it targets the stated latency budget and overload, but not durability after a crash or decoupling from a downstream outage.
- SRP: the request path owns completion and the existing database keeps state.
- DRY: one deadline, retry and idempotency policy for all three calls. A check at the downstream is justified redundancy at the trust boundary.

**A-2, one outbox and one queue for a call allowed to finish late: hold as conditional.**
- First Principles: justified only by a confirmed requirement that the effect may complete outside 250 ms, or by a named durability need.
- SRP: the current-state transaction owns the intent to send; the relay and consumer own delivery only, with no second business authority.
- DRY: the direct path and the consumer must share one effect implementation and idempotency identity, or the rollback path duplicates the rule.

## Registry meaning check

- **F-01: changed in meaning.** CUR-1 said the budget removes *most* of the burst-buffering value, conditional on "completed" including all downstream effects and on the measurement window. It kept two exceptions: short jitter within the 1% tail, and work allowed to finish late. "Durable queues add no capacity" keeps none of these conditions. Please restore them.
- **F-02: narrowed.** CUR-6 also said that today's synchronous retries may already have the duplicate-effect hazard. This matters for A-1 and should be kept.
- **F-10:** CUR-9 was labelled Inferred, not Assumed. Its specific mechanisms (pending state, status lookup or callback, one of three effects succeeding) apply if a caller now receives results synchronously.
- **F-06:** CUR-3's union bounds (maximum at most 60 ms and sum at most 140 ms, each for at least 97% of requests, neither an end-to-end p99) are not in the row. Keep them in the detail record.
- **F-03, F-04, F-05, F-07, F-08, F-09, F-11, F-12:** meaning kept.

## New compact entries

| Alias | Finding | Basis / confidence / priority |
| --- | --- | --- |
| CUR-12 | A "completed-work" p99 (task.md:9) can pass while work is rejected, timed out or abandoned, because those requests may fall outside the measured population. Admission control in A-1, or lag in A-0, can then look compliant while losing demand. Gate: define the denominator and set a maximum rejection and failure rate at 800 rps before any load test is scored. | Inferred / Medium (the metric definition is unstated) / P1 |
| CUR-13 | Adding deadlines to synchronous calls with external effects (task.md:14) produces unknown outcomes: the caller times out, the effect may still happen, and a retry may repeat it. This is a hazard of the A-1 baseline, related to F-02. Gate: for each downstream, confirm idempotency or status lookup, or name the reconciliation procedure and its owner. | Inferred / High on the mechanism, reachability Unknown / P1 |
