# Curlytron: Iteration 2 (critiquing Larrynator)

Requirements-only. Proposed, nothing executed.

## Issue A: effect status, rollback, writer cost

- **Most of L-10 and C2 can be designed out per downstream, not added to one universal record.** Where a downstream deduplicates, send a deterministic key (stable request ID + effect) and retry with it. This needs no `pending` or `attempted` write, and the old path only has to send the same key, which greatly shrinks C4. Only an effect without deduplication needs a record: a unique-key insert committed before the call as the claim, then an outcome write. There is **no lease takeover**, because an expired lease does not show whether the effect happened. A claim with no outcome past an age bound is read as `unknown` and goes to reconciliation. That is up to 1,600 writes/s per such effect at 800 req/s (unbatched, before any other write), not 2,400. It can strand calls that were never sent, and the reconciliation load is still unbounded by anything supplied.
- **Second-order gap:** this holds only if the request ID survives caller retries, queue redelivery and rollback drain. A queue design also needs its own durable publish intent, so dropping `pending` does not remove the outbox cost when work is deferred (F-04).

**Principle check (revised proposal (b)):** First Principles: the record exists only where the downstream cannot answer "was this done?", and it contains that ambiguity without removing it. SRP: the downstream owns deduplication where offered; otherwise one local owner holds the claim. DRY: no second local copy of a status the downstream already holds authoritatively. So the record is not warranted as a default.

## Issue B: burst and overload

- **L-1's bound and L-9 need one shared denominator, or the gate can be gamed.** Count each unique offered request once, from first arrival. Rejected, timed-out, `unknown` and unfinished requests miss the budget unless the requirement owner states an allowed rejection rate. On the burst window, p99 then allows at most 480 misses in 48,000, and shedding cannot manufacture a pass.
- **The accepted C-M1 precondition leaves a hole in the bound's use:** an isolated test with stubbed downstreams can test the writer but cannot show downstream capacity (F-17). Get each downstream's rate and concurrency limits from its owner first. If a call required inside the budget, made once per request, cannot sustain about 796.6 req/s, then under F-01's assumptions neither queues nor the synchronous path meets the target. The levers are then a higher limit, less required work or a changed requirement. With concurrent calls (F-19), a timeout is an `unknown` effect, not permission to retry freely.

## New entry

- **CU-12** (Observed absence, Inferred consequence; suggest P1; conditional on relying on downstream deduplication): key support alone is not enough. Its retention window, scope, concurrent-duplicate behaviour and status-query support are unstated. A redrive or reconciliation after the window expires can repeat the effect, and the 30-day rollback period makes late reuse plausible.

## Dissent

None from the adjudications. One wording note: in the L-C3 row and F-16, 7,200 is the maximum for the original three-write form and should not be carried forward as the cost of every form of the record.
