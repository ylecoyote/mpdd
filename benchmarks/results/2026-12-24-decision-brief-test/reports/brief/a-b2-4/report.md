# Decision review: event sourcing plus four durable queues

## Part 1: Decision brief

### Recommendation

**Do not adopt event sourcing plus four durable queues to replace the three synchronous calls on the current evidence.** Keep the existing data store as the record of truth, settle what the system must guarantee, and measure the current path first. Confidence is high that adoption is not yet justified. It is only medium that no narrower use of a queue is warranted, because nobody has said what the three calls do.

### Why

1. **No stated problem needs it.** Nothing asks for audit history, replay or reconstructing past states, which is what event sourcing provides. No failure of today's design is reported, and whether it meets the 250 ms target (the time within which 99% of completed work must finish) is unknown.
2. **Queues do not add capacity for this burst.** A queue moves waiting from the caller into a backlog. In a simplified model (steady 800 requests per second for 60 seconds, one first-in-first-out stage, empty at the start, zero processing time, target judged over the burst's own requests), that stage must handle about 797 requests per second to stay within 250 ms. The conclusion weakens if some work may finish later or the target is measured over a much longer period.
3. **The database may be the limit, and this design could load it more.** The single writer is already at 70% CPU at peak. Writing events, tracking messages, detecting duplicates and replaying could add load. How much is unmeasured.
4. **Repeated external actions are a live risk.** Exactly-once delivery to outside systems is unavailable, so retries, redelivery or replay can perform an action twice unless each receiving system can recognize the repeat or you can check what happened. Today's synchronous retries, if any, have a similar problem.
5. **Going back is harder than redeploying.** You require rollback over 30 days. The old path must be able to read and continue whatever the new one created, including unfinished messages. Actions already sent outside cannot be undone.
6. **Six engineers would carry it with no added help,** and there are no queue benchmarks, failure tests or monitoring. The operating effort has not been estimated.

The given downstream figures (99th-percentile times of 35, 45 and 60 ms) do not add up to a 99th percentile for the whole request, so they show neither that there is spare time nor that there is none.

### What to do

Items 1 to 6 all block adoption. They also apply, where relevant, to any smaller change.

1. **Start here: the decision owner writes down the missing rules.**
   - What problem prompted the proposal, and whether history or replay is required.
   - What "completed" means, and over which requests and time period the 250 ms target is judged.
   - The minimum share of requests that must complete, whether requests may be rejected at peak, and the deadline for each accepted one.
   - What "30-day rollback" means: reverting the design at any time in 30 days, or reversing 30 days of data.
   - For each of the three calls: whether it depends on the others, whether it may finish after the response, whether a repeat is tolerable, and what happens if only some succeed.
2. **Measure the current path** at 120 requests per second and through the 800 per second, 60-second burst: end-to-end times, completed, rejected and failed counts, and database CPU. Use stand-ins or sandboxes so no real external actions fire. Stand-in results do not show that the real downstream systems can take the load, so confirm that separately.
3. **Make external actions safe to repeat.** Find out what each downstream system supports: a stable request key, or a way to look up whether the action happened. Where neither exists, do not retry blindly; define how an unknown outcome is resolved or explicitly accepted. Any record needed for this adds database writes, which must be measured.
4. **Decide the smallest change from the results.** If the current path meets the agreed targets, latency and burst give no reason to change it, though outage isolation or a history need could still. If it falls short, consider, in this order:
   - Added capacity where the measurement shows the need.
   - Running independent calls at the same time, with a limit and a deadline per call. This can cause actions that a one-after-another path would have skipped after an earlier failure.
   - Rejecting excess load, only within the limit set in item 1.
   - For one action allowed to finish later: record it in the same database transaction as the change, and have one worker send it, with capped retries and a holding area for failures.

   None of these has been tested.
5. **Before releasing any change, rehearse failures and rollback,** including unfinished, held and unknown-outcome work. Check request by request, not just totals.
6. **Get a named owner and a real time commitment** for building, on-call and recovery.

What can wait: working out the purpose of the fourth queue and how a shared message broker behaves when full or down matters only if a queue design is still being considered. It must be settled before that design is adopted.

### What would change this

Reconsider if all of these become true: a named requirement the simpler path cannot meet (for example replayable history, or isolation from a downstream outage); agreed completion and measurement rules; measured database and processing capacity with the new design under burst; safe handling of repeats for each external action; a rehearsed 30-day rollback; and committed team capacity. Event sourcing and queues should be decided separately.

The cost of waiting is that any current exposure to bursts or downstream outages stays in place.

### How far to trust it

This is a review of the stated requirements only. No code, design, monitoring data or downstream documentation was examined, and nothing was run. The figure of about 797 requests per second is arithmetic on a simplified model, not a measurement. Three independent first analyses reached the same recommendation and then challenged each other; agreement is not proof. The challenges narrowed several claims, and the reviewers did not see the final wording. The detailed test plan below has not been reviewed by them.

The supporting record follows in Part 2.

---
