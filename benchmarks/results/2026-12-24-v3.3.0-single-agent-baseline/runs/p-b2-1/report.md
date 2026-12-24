# Should we adopt event sourcing and four durable queues?

## Recommendation

**No, not on the current evidence.** Do not replace the three synchronous calls with event sourcing and four durable queues. Keep the synchronous design, measure it at peak, and fix the constraint the measurements show.

- The inputs do not say what is failing today: latency, availability, burst loss, coupling or audit. Without that, the change has no success test.
- Queues can absorb a burst, but they do not make work finish sooner. The 250 ms budget applies to completed work.
- Event sourcing solves a different problem (state history and reconstruction), and no such requirement is stated.
- The single-writer database is already at 70% CPU at peak, and the design is likely to add writes.
- Six engineers would take on new failure modes with no added headcount and no queue evidence.

The main tradeoff: staying synchronous keeps request success and latency coupled to the three downstreams. If one of them is slow or unavailable, requests are too. If that is the real problem, see "A narrower option" below.

This review uses the stated requirements only. No code, system or benchmark was examined or run.

## What the numbers show

### A queue does not relax the capacity requirement

The burst is 800 requests/second for 60 seconds, or 48,000 requests. Suppose consumers complete μ requests/second, starting with an empty queue, in first-in, first-out order at steady rates. Arrivals return to 120/second after the burst.

| Completion capacity μ | Backlog at end of burst | Wait for the last burst arrival | Time to drain afterwards |
|---|---|---|---|
| 200/s | 36,000 | 180 s | 450 s |
| 400/s | 24,000 | 60 s | 86 s |
| 600/s | 12,000 | 20 s | 25 s |
| 800/s | 0 | 0 s | 0 s |

At 600/s, three quarters of peak, the queue wait passes 250 ms less than one second into the burst.

If p99 is measured over the burst itself, 99% of those requests must finish in time. Even if the whole 250 ms were available for queue wait, this model needs μ of about 797/s. Real processing time and arrival jitter raise the requirement. So to meet the budget, the consumers and downstreams must keep up with roughly the full peak, with or without queues.

A p99 computed over a long window, such as a day, could hide the burst. Fix the measurement window before judging any design.

### The downstream p99s cannot simply be added

- The sum, 35 + 45 + 60 = 140 ms, is **not** the p99 of three sequential calls. From marginal figures alone, all we can say is that at most 3% of requests exceed 140 ms. That bounds p97, not p99.
- If the calls are independent of each other in the business sense and run in parallel, the p99 of the slowest is at least 60 ms. It can be higher.
- Neither figure includes the service's own work, database time or waiting for connections.

We need the measured end-to-end distribution. The inputs do not show whether the current system meets 250 ms.

### Concurrency and database headroom

- At 800/s, if requests stay in the system for 250 ms, about 200 are in flight. Connection pools and downstream limits must be checked against measured times.
- The database is at 70% CPU at peak. If CPU scaled linearly with write work, 1.21 times the current work would reach 85% and 1.43 times would saturate it. These are illustrations, not a capacity model.
- Event appends, projections, an outbox and duplicate-tracking records can all add writes. If the queues are stored in the same database, they add more. The actual cost is unmeasured.

## Risks of the proposed design

| Area | What the team would have to solve |
|---|---|
| External effects | Exactly-once is unavailable. Durable delivery with retries can repeat an effect. Each effect needs an idempotency key the receiver honors, or a way to reconcile uncertain outcomes. |
| Publishing | Writing state and publishing a message separately can lose one of the two. This needs a transactional outbox or an equivalent. |
| Consumers | Duplicates, ordering, poison messages, dead-letter handling and redrive. |
| Event history | Schema versions, projection rebuilds, stale reads, retention and data deletion. A replay must not fire external effects again. |
| User contract | Acknowledging on enqueue changes what "success" means. It must not be counted as completed work. |
| Operations | Lag and oldest-message-age alerts, on-call runbooks, recovery drills. |

The inputs also do not explain why three calls become four queues. Each queue needs a named purpose and owner.

## What to do instead

1. **Define the requirement.** State the problem, what "completed" means, the p99 window, the burst frequency, and whether rejected or timed-out requests count.
2. **Measure the current path** at 800/s for at least 60 seconds: end-to-end p99, time in each call, database CPU and write latency, pool waits, errors and retries. Use production telemetry or a representative load test with safe downstream stubs.
3. **Harden the synchronous path** where the measurements justify it:
   - Run calls in parallel only if ordering and failure rules allow it.
   - Set a deadline on each call within the overall budget.
   - Limit retries and concurrency, and reject excess load early.
   - Add idempotency keys to external effects.
4. **Reduce database load** by profiling the writes and queries behind the 70%.

These changes are not proven to meet the budget either. Step 2 decides which of them matter.

### A narrower option

Consider **one** durable queue with a transactional outbox, and no event sourcing, only if all of these hold:

- A specific call can finish after the response, and the product owner agrees it has its own completion deadline outside the 250 ms.
- Coupling to that downstream is a measured cause of failures or latency.
- Its effect is idempotent or can be reconciled.
- The database has room for the outbox writes, shown by a load test.
- A named person or rotation will operate it.

Reconsider event sourcing only if a concrete need appears, such as rebuilding past state or an audit trail that ordinary history or audit tables cannot meet.

## Gates before any queue reaches production

- A load test at 800/s for 60 seconds, plus a margin the team chooses, meets completed-work p99 ≤ 250 ms for work that stays under that budget.
- Deferred work meets its own stated deadline, and the backlog drains before the next expected burst.
- Database CPU stays under an agreed ceiling.
- Failure tests cover a crash before and after each external effect, broker outage, slow downstream, duplicate delivery, poison message and redrive.
- Telemetry shows queue depth, oldest-message age, retries, dead letters and end-to-end completion time.

## Thirty-day rollback

Treat this as the ability to return to the synchronous path at any point in the 30 days after the last cutover step, and confirm that reading.

- Keep the old path deployable and tested against current data for the whole period.
- Keep database changes backward compatible, and keep the old state current.
- Switch over gradually, with exactly one path allowed to perform each external effect for a given request.
- On rollback, stop new publishing, then drain or reconcile queued and in-flight work before the old path retries any of it.
- Retain messages, events and duplicate-tracking records longer than 30 days.
- Rehearse the rollback under load before cutover.

External effects that have already happened cannot be rolled back by switching code. They need separate compensation or reconciliation.

## Open questions

1. What problem is this meant to solve, and what evidence shows it?
2. Is the 70% CPU measured at the 800/s burst, and what consumes it?
3. Are the three calls ordered or dependent, and which must finish before the response?
4. Can each downstream sustain 800/s, and does each accept idempotency keys?
5. What are the four queues for?
6. How often do bursts occur, and how close together?

The answer could change if measurements show that downstream coupling breaks a requirement, that some work may legitimately finish later, and that a small queued design passes the gates above. That would support the narrower option. It would not, by itself, justify event sourcing.
