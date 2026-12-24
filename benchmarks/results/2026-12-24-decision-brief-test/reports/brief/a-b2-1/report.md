# Event sourcing and four durable queues: decision review

## Part 1: Decision brief

### Recommendation

Do not adopt event sourcing plus four durable queues now. Keep the three synchronous calls while you settle what the system must do and measure what it can do. This is a hold, not proof that the proposed design cannot work, and it is not a finding that the current system is good enough.

### Why

1. **A queue does not buy time under this latency target.** The 250 ms budget (99th percentile, "p99") applies to completed work, so time spent waiting in a queue counts. Suppose the target is judged on the requests arriving during the 60-second burst of 800 requests per second, work is served in arrival order at a steady rate, and the queue starts empty. Then every required step must handle at least about 797 requests per second, even with zero processing time. At an illustrative 700 per second, 6,000 requests pile up and the last one waits about 8.6 seconds. The same floor applies to the current synchronous calls.
2. **The database has little room.** The single writer is already at 70% CPU at peak. If CPU rises in proportion to work, total CPU per request can grow at most about 1.43 times before the writer is full, or about 1.14 times with an assumed 80% operating ceiling. Event storage, derived tables, duplicate-tracking records and rollback writes could all add to it. How much they add has not been measured, and it is not stated that the 70% was measured during the 800-per-second burst.
3. **Repeated external effects and rollback have no rule.** Exactly-once external effects are unavailable. Redelivered or replayed work can therefore repeat an effect. Going back within 30 days also needs a plan for queued, half-done and already-performed work, and for keeping the old data current.
4. **Nothing supplied calls for either technology.** No stated requirement needs event history, and no stated outage or coupling problem needs queues. These are two separate decisions.
5. **Six engineers would take on an unsized workload.** Queues, failed messages, replay, event format changes and on-call have no owner or effort estimate. There are no queue benchmarks, failure tests or queue monitoring.

### What to do

Items 1 to 3 come before any adoption decision. Items 4 to 6 block adoption of whichever change you then pursue.

1. **Start here: get written answers from whoever owns the requirements.**
   - Does "completed" mean all three effects are done, or only that the request was accepted?
   - Over what time window and which requests is the p99 measured?
   - May a request be refused, lost or finished late? What share of refused, failed or timed-out requests is acceptable?
   - How often can the burst recur?
   - What problem is this meant to solve, and does anything require event history?
   - Does "30-day rollback" mean being able to return to the old design within 30 days, or undoing 30 days of data?
2. **Write down how the three calls behave today.** Record their order, whether one depends on another, whether a failure stops later calls, what the caller needs back, and what happens to half-finished requests. For each downstream service, establish whether it honors a repeat-safe operation ID, and its capacity at 800 requests per second.
3. **Measure the current system.** Trace end-to-end time and database CPU by source, then run 800 requests per second for 60 seconds. The test must be able to show that the current system fails.
4. **If a change is needed, test this smaller one first.** It is a candidate, not a validated fix.
   - Run calls concurrently only where their data, preconditions and failure behavior are all independent. Otherwise a failed first call may no longer prevent a later effect.
   - Add deadlines and concurrency limits. Refuse excess requests only if the business has agreed, and count every refusal. These limits contain overload but add no capacity.
   - Give each operation one repeat-safe ID, with a named service responsible for resolving unknown outcomes. The ID helps only where the downstream honors it.
   - Use one outbox table and one queue only for work proven safe to finish later, with its own completion target.
5. **Before release, prove behavior under load and failure.** Add monitoring first. Then test crashes, timeouts with unknown outcomes, failed calls and, where queues exist, redelivery, stuck messages and replay. Check each operation and effect individually, not only totals. For each downstream that cannot deduplicate, state whether to retry, hold or compensate, and who accepts the remaining risk.
6. **Before release, prove the team can roll back and operate it.** Rehearse rollback with queued, half-done, failed and already-performed work. Name primary and backup on-call, set an effort limit and measure against it.

Two lower-priority items remain in the record: why there are four queues for three calls, and how much event history would have to be stored and replayed.

### What would change this

The case against the bundle would weaken if all of these held: a stated requirement needs event history or decoupling; some work may finish after 250 ms, or the measurement window makes the burst matter much less; measurements show database and downstream capacity; and failure tests, a rollback rehearsal and a staffing commitment pass.

The window matters. One 60-second burst is about 0.46% of a day's requests if 120 per second is a daily average that includes it. A daily p99 could then pass while every burst request is slow. Three such bursts would be about 1.39%, so this depends on how often they occur.

If work may be late but must never be refused or lost, a durable queue becomes a serious candidate, even without event sourcing.

### How far to trust this

Only the written requirements were read. No code, design or running system was supplied, and nothing was executed. The capacity figures are hand arithmetic under the assumptions stated above. The three independent reviewers all advised holding. Their model families were not recorded, so their agreement should not be treated as independent confirmation. The final wording of the smaller alternative and the combined test plan were not reviewed by them.

The supporting record follows in Part 2.

---
