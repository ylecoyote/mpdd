# Event sourcing and four durable queues: decision review

# Part 1: Decision brief

## Recommendation

Do not adopt event sourcing plus four durable queues now. Keep the three synchronous calls while you establish what problem the change would solve and measure the current path. This means "not justified by what was supplied", not "shown to be unworkable". The tradeoff is that any weakness of today's synchronous path stays in place, although the request does not describe one.

## Why

1. **No stated need calls for either mechanism.** The request names no required history, audit, replay, durability or decoupling, and no failure of the current calls. Event sourcing and queues are also two separate decisions, each of which needs its own reason.

2. **Queues cannot soak up the burst within your response budget.** The budget is that 99% of completed work finishes within 250 ms. If that is judged over the burst (48,000 requests arriving at 800 per second for 60 seconds), each limiting step must complete at least about 789 requests per second. At 700 per second with first-in, first-out processing, 6,000 requests would be waiting at the end and the last would wait about 8.6 seconds. A queue would keep that work but miss the budget. This comes from a simplified constant-rate calculation, not a test. It applies only to work that must finish inside 250 ms, measured over a window about as short as the burst.

3. **The database may not have room.** Its single writer is at 70% CPU at peak. Events, pending messages, derived state and duplicate records could all add writes. How much they would add is unknown.

4. **Repeated external actions and rollback are unsolved.** Exactly-once effects are unavailable, so a redelivered or replayed message can repeat an external action. No method is defined for rolling back within 30 days. If the event log became the authoritative record, rolling back would need the old data kept current, unfinished work resolved and no actions re-sent.

5. **There is no operating evidence and no added staff.** There are no queue benchmarks, failure tests or queue monitoring data. Six engineers would take on running the queues, replay, data format changes and a period of running both designs. Whether they can is unknown.

The three downstream figures (35, 45 and 60 ms, each the time 99% of that service's calls finish within) do not add up to a 140 ms figure for the whole path. Do not treat the remaining 110 ms as spare time for queueing.

## What to do

All of the first five block adoption.

1. **Start here: have the decision owner answer these.** What failure or requirement is this meant to fix? Which of the three calls must finish within 250 ms? Over what time window and set of requests is the 99% judged? Are the calls ordered or independent, and what must the caller get back? Does "thirty-day rollback" mean returning to the old design within 30 days, or restoring data from up to 30 days ago? What does each of the four queues do? What should happen when demand exceeds capacity?

2. **Measure the current path** at 120 requests per second and through the 800 per second burst: end-to-end completion time, database CPU, and what each downstream service can sustain. Measure any candidate design the same way before choosing it. The acceptable database CPU limit still has to be set.

3. **For each external action, find out whether the receiving service accepts a repeat-safe request key or lets you look up the outcome.** Until it does, do not automatically retry or replay that action unless its owner accepts duplicates. Give one component responsibility for each action. Then test crashes, timeouts and replays, including a crash between saving a change and publishing its message.

4. **Rehearse rollback with work still in progress** before any cutover. Every expected request must be accounted for, with no unexplained duplicate action. A written design is not enough.

5. **Before committing to queues, test their failures and staff them:** consumer crash, queue system loss, a message that always fails, and clearing a backlog. Name primary and backup on-call owners, set an effort limit in advance, and run a recovery drill.

If a real need appears, test smaller changes first. If an action must not be lost after a change is saved, consider a single "outbox": the change and a pending message are saved together in the existing database, without event sourcing. It still adds database writes, can still send twice, and gives no relief on the 250 ms budget. If the calls are independent, try running them at the same time with time limits and a cap on calls in progress. A call that times out has an unknown outcome and does not count as completed. Both options are untested.

## What would change this

- A stated need for event history or replay would reopen the event sourcing question.
- Work that may finish after 250 ms, or a budget judged over a long window, would weaken the burst argument. Over a full day at the 120 per second average (about 10.4 million requests, if the average holds all day), the whole burst could be late and still pass.
- Adoption could be reconsidered if measurements show enough capacity and database room, repeat-safe external actions, a rehearsed rollback and a team able to run it.
- If the current path cannot sustain 800 per second, you need more capacity, rejection of some requests, or a changed budget. Queues alone would not fix it.

## How far to trust it

This review read only the requirements and did simple calculations. No code, architecture, configuration or live system was examined, and nothing was run. The recommendation not to adopt now is reasonably firm; claims about what the database, services or team could bear are not. Three separate reviewers reached the same recommendation, but they were probably the same kind of model (not checked), so their agreement is weak support. The test plan below was assembled afterwards and none of them reviewed it. Three lower-priority points (the unexplained fourth queue, overload behaviour and unstated call behaviour) are covered by the first action.

The supporting record follows.

---
