# Event sourcing and four durable queues: decision review

## Part 1: Decision brief

### Recommendation

**Do not adopt event sourcing plus four durable queues now.** Keep the three synchronous calls, settle what must finish within 250 ms, and measure the current path. Look again at one queue, for one call only and without event sourcing, if that call is confirmed to be allowed to finish late or a specific need for it to survive a crash is named.

This means the change has not been justified or shown to work. It does not show that it cannot work, or that the current system is good enough.

### Why

1. **No stated problem calls for it.** The requirements report no missed latency target, outage, need for history or audit, or coupling complaint. Event sourcing and queuing are two separate decisions bundled together, and nothing explains why three calls need four queues.
2. **Queues do not by themselves get work done on time.** The 250 ms budget (99th percentile, for completed work) includes time spent waiting in a queue. If the whole burst of 800 requests per second for 60 seconds is judged against it, every required stage must process nearly 800 per second. At an illustrative 600 per second, 12,000 requests would be waiting when the burst ends, and the last would wait about 20 seconds. This is a calculation on a simplified model, not a measurement. Queues can still absorb the slowest 1% and work that is allowed to finish late.
3. **External actions can be repeated.** Exactly-once effects are unavailable. A redelivered message, a replay or a switch back to the old path can perform an action twice. It is unknown whether the three downstream services can detect duplicates.
4. **The 30-day rollback has no design.** The old path may be unable to read new-only state, unfinished items have no owner, and both paths could send the same action. Waiting for queues to drain fails if the consumer is the broken part.
5. **The database and the team have no demonstrated spare capacity.** The single-writer database is at 70% CPU at peak, and the added writes are unmeasured. Six engineers with no new headcount have no time allocated for queue operations, on-call, reconciliation or recovery practice.
6. **Nothing has been measured for the new design.** There are no queue benchmarks, failure tests or queue monitoring.

### What to do

Items 1 to 3 come before settling on the synchronous path. Items 4 to 6 also block adopting any queue.

1. **First: get written answers from whoever owns the product requirement.**
   - What problem is being solved?
   - Which of the three actions must finish within 250 ms, and do callers need their results in the response?
   - Over what time window is the 99th percentile measured, and how often do bursts occur?
   - What share of requests may be rejected or fail? Without this, a system can "meet" 250 ms by turning work away.
   - Do the calls depend on each other, on order, or on all succeeding? Must a caller read its own write immediately?
   - What must a rollback restore? Are there data deletion or retention rules?

   If all three actions must finish within 250 ms, the case for queuing them largely falls.
2. **For each downstream service, establish whether a retry is safe.** Confirm duplicate protection or a way to look up the outcome. Where neither exists, name a manual reconciliation procedure and owner, and do not retry automatically. Do this before tightening timeouts, because a timeout does not cancel the remote action.
3. **Measure the current path, then the improved synchronous path.** Test 120 requests per second and the 60-second burst of 800. Record end-to-end 99th percentile, accepted, rejected and completed requests, database CPU and what each downstream can sustain. Candidate improvements, all untested: per-call deadlines, a cap on concurrent work with explicit rejection (only if rejection is acceptable), and parallel calls only where one call's action does not depend on another succeeding.
4. **Only if item 1 confirms a need for late completion or crash survival: trial one queue for that call.** Record the intent to send in the same database transaction as the existing write, and have a single relay send it. Test the burst, crashes between steps, bad messages, a stopped consumer and a full queue.
5. **Before adopting it, rehearse rollback with work in flight,** including with a broken consumer. Name who triggers it, and make sure only one path can send each action.
6. **Before adopting it, allocate named engineer time** for build, primary and backup on-call, reconciliation and recovery practice.

Three lower-priority items are left to the record: the unexplained fourth queue, the unknown replay volume over the rollback window, and data retention rules.

### What would change this

The recommendation on the full design would weaken if all of the following were shown:

- a stated requirement that needs event history, and one that allows or needs deferred work;
- a measured failure of the current path with a cause the new design addresses;
- enough consumer and database capacity under the burst, including the added writes;
- safe handling of duplicates, and a successful 30-day rollback rehearsal;
- committed team capacity.

These are necessary, not sufficient. In the other direction, if the current or improved synchronous path fails under the burst, "keep it" is not an answer and the cause must be found. If it fails only because one downstream is slow and that action may finish late, the single-queue trial becomes the leading candidate.

### How far to trust it

Only the one-page requirements statement was reviewed. No code, design document or monitoring data was supplied, nothing was run, and no outside sources were consulted. Three separate review passes, which probably share one underlying model, agreed on rejecting the full design for now, measuring the synchronous path first and treating a single queue as conditional. Their agreement is not independent confirmation. One argued that the staffing burden depends on how many queues are chosen; that does not show the capacity exists. The test plan below was assembled afterwards and nobody else reviewed it.

The record below holds the findings, test plan and reasoning.

---
