# Should we adopt event sourcing and four durable queues?

## Recommendation

**No, not on this evidence.** Keep the synchronous design for now, measure it, and make the smallest change that fixes a demonstrated problem. The main tradeoff is that the system stays coupled to downstream latency and outages while you measure.

This is a requirements-only review. No code, architecture or running system was examined. The requirements also do not say what problem the change is meant to solve.

Event sourcing and queues are separate decisions. Event sourcing changes how state is recorded. Queues change when work runs. Justify each on its own.

## What the numbers show

### Queues do not absorb this burst within the latency budget

The burst is 800 requests/second for 60 seconds (48,000 requests), about 6.7 times the average. Because the 250 ms p99 applies to **completed** work, time spent waiting in a queue counts.

Take a simple model: one FIFO stage, steady arrivals and service rate, an empty queue at the start, and p99 measured over the burst. Even if the whole 250 ms were available for queue wait, the consumer would need about **797 completions/second**. The real figure is higher, because service and downstream time also use the budget.

At an illustrative 600 completions/second:

- the backlog reaches 12,000 by the end of the burst;
- the last arrival in the burst waits about 20 seconds;
- draining takes about 25 seconds if traffic falls to 120/second.

So consumers and everything they depend on must be sized for nearly the full burst. A longer p99 measurement window would dilute the misses, so the window needs to be defined.

### The downstream figures do not establish spare latency

35 + 45 + 60 = 140 ms, but **marginal p99s cannot be added to give an end-to-end p99**. From these figures alone, you can say only that at least 97% of requests spend no more than 140 ms in the three calls combined. The other 110 ms of the budget is therefore not proven headroom.

If the calls are truly independent in ordering and failure handling, running them concurrently may cut latency without new infrastructure. At least 97% would then have all three calls finished within 60 ms. Concurrency can also raise the load on shared resources, so test it.

### The database is the most visible constraint

It is at 70% CPU at peak with a single writer. If CPU scales linearly with work, a 43% increase in CPU per request would reach 100%, and a 14% increase would reach 80%.

Event appends, projections, outbox or deduplication records, and replay can all add load. The net effect is unknown until measured. It is also worth confirming that "peak" means the 800/second burst.

## Risks the proposal must answer

| Area | What must be settled |
|---|---|
| External effects | Exactly-once is unavailable. Redelivery and timeouts can repeat an effect. Each of the three calls needs an idempotency key the receiver honors, or a way to query and reconcile the outcome. Otherwise duplicates or losses must be explicitly accepted. |
| Meaning of success | Does a response mean "completed" or "accepted"? Returning early changes what callers can rely on and does not satisfy a completed-work target. |
| Ordering and consistency | Define required ordering, how stale projections may be, and what happens when the second or third step fails after the first succeeds. |
| 30-day rollback | Old code must be able to read and continue from state created by the new path. In-flight messages must be drained or handed over, and replay must not repeat external effects. |
| Four queues | Three calls are being replaced by four queues. State what each one owns and why it is needed. |
| Team capacity | Six engineers, with no added headcount, would own schema versions, projections, dead letters, replay, alerting and on-call recovery. The effort has not been estimated. |

## What to do next

1. **State the problem.** Is it latency, downstream outages, lost work, audit history or team coupling? Name the measure that should improve.
2. **Measure the current path** under the 800/second, 60-second burst: end-to-end p99, errors, per-call timings, connection use and database CPU per request.
3. **Try the cheaper fixes** that match the problem: concurrent calls, timeouts and bounded retries, idempotency keys, admission control, or database tuning.
4. **If one effect needs durable retry or can finish later**, prototype one transactional outbox and one queue for that call, without event sourcing. An outbox also adds database load.

## Gates for reconsidering

All of these should pass in a prototype before wider adoption:

- Completed-work p99 is at or below 250 ms through the full burst, including queue wait.
- Database CPU stays under a ceiling the team agrees in advance (I suggest 80%).
- Failure tests cover consumer crash before and after an external effect, broker outage, downstream slowness, poison messages and database failover, with no unreconciled loss or duplicate.
- Queue depth, oldest-message age, retries and dead letters are visible and alerted on.
- A rollback rehearsal succeeds using data and in-flight work created by the new path.
- The team has estimated build and on-call effort and accepts it.

**What would change the answer:** a firm requirement to reconstruct state from its history would strengthen the case for event sourcing. A business need to accept work during downstream outages and finish it later would strengthen the case for queues, and the completion target would have to be redefined for that deferred work.
