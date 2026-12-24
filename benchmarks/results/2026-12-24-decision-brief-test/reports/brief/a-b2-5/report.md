# Event sourcing and four queues: decision review

# Part 1: Decision brief

## Recommendation

**Do not adopt event sourcing plus four durable queues on the current evidence.** Keep the three synchronous calls as the starting point while you measure them. Reconsider one queue, for one piece of work, only if a named requirement lets that work finish after the 250 ms deadline and the checks below pass.

This is not a finding that the current design works. Nothing shows that it handles the burst either.

## Why

1. **Queues do not remove the need for burst capacity.** Suppose the 99th-percentile limit is judged over the 60-second burst, every request passes through a stage in arrival order, and that stage starts with no backlog. The stage must then handle about 797 of the 800 requests per second. A slower stage accepts work and finishes it late. If the limit is judged over a much longer period, this argument may not apply.
2. **The database has limited known headroom.** It takes all writes and already runs at 70% CPU at peak. If that was measured at 800 requests per second and CPU grows in proportion to work, CPU is exhausted at about 1.43 times today's work per request. Event records and tracking records can add to that load, by an unmeasured amount.
3. **Failures can repeat or lose external actions.** A redelivered message can perform an action twice. Saving a change and publishing its message can diverge. Exactly-once effects are unavailable.
4. **The 30-day rollback is not straightforward.** Undoing the deployment does not undo actions already taken. The old path must know what happened to work still in flight, or it may repeat or lose it.
5. **Nothing supplied calls for this design.** No problem, need for event history or reason for four queues was stated. Event sourcing and queuing are separate choices.
6. **The team's ability to run it is unknown.** Six engineers, with no added headcount, would take on new operating work with no estimate of its size.

## What to do

Declining adoption can be done now. Actions 1 to 3 are needed before anyone can say that either design meets the targets. Actions 4 to 6 also block any queue or new automatic retry.

1. **Start here: get the missing answers.**
   - From whoever owns the requirement: which calls must finish for work to count as completed, what period the 99th percentile covers, what share of requests may be rejected (possibly none), whether callers need the results, and what problem the change should solve.
   - From each downstream owner: rate and concurrency limits at the burst, whether repeat requests with the same key are ignored, how long keys are kept, and whether status can be queried.
   - From your own design: whether the three calls depend on each other.
2. **Load-test the current path safely.** Use an isolated copy of the database, stand-ins for the downstream services and a preset abort point. Offer the full burst, including retries. Require both the 250 ms limit and a minimum completed share of all requests offered, counting rejections, timeouts and unfinished work against it. Record end-to-end latency, database CPU, commit delay, locks and connections. Stand-ins cannot prove the real services' capacity.
3. **Fix what that test exposes, within the current design.** Set timeouts, retry limits and an overload rule. Run calls in parallel only if they are independent and you have defined what happens when one fails after another has already acted. Reject work only before its first external action, and only if the requirement allows rejection.
4. **Before adding retries, decide how each external action is made safe.** These are proposals, not tested fixes.
   - If the service ignores duplicates, send a key that stays the same across retries and rollback. Never resend after the service may have forgotten the key.
   - If it only answers status queries, record the intent first and query before retrying.
   - If it does neither, do not retry automatically. A local record can only flag the case for a person.
   - Set limits on how many unresolved cases may pile up and how old they may get, and stop new attempts when either is exceeded.
5. **Show that rollback works.** Add any key or tracking support to the current path first, switched off, then measure it at peak. In a drill, account for every in-flight request by its identifier: completed, safely resubmitted because it was never performed, or unresolved with a named owner.
6. **Only if work can be deferred, trial one queue for it.** First measure spare capacity and set a maximum age for deferred work. Test crashes, failed or slow publishing, a full or unavailable queue, and redelivery. Get the six engineers' time committed and run a recovery drill.

Lower-priority matters are left to the record: two items, on the purpose of four queues and on data retention for an event log.

## What would change this

- A stated need for event history, replay or riding out downstream outages would justify comparing designs that provide it.
- Work that may finish after the deadline would make a single queue worth testing.
- A measured failure of the current path would make change necessary. It would not by itself show that queues are the fix.
- If a required downstream service cannot sustain about 797 requests per second, under the assumptions above, neither design meets the target. The service's limit, the required work or the requirement would have to change.
- Full adoption would need evidence for burst capacity, database headroom, safe retries, rollback and team capacity together.

## How far to trust it

Only the written requirements were reviewed. No code, design, telemetry or outside source was available, and nothing was run. The arithmetic depends on the stated assumptions. Three separate reviewers examined the question and then challenged each other; their agreement is not proof. All three leaned against adopting on this evidence. One issue added during the final write-up is named in the working log, but its content was not recorded. It cannot be reported here, so do not assume the list of risks is complete.

The supporting record follows in Part 2.

---
