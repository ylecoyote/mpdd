# Should we adopt event sourcing and four durable queues?

## Recommendation

**No, not on this evidence.** Do not commit the six engineers to replacing the three synchronous calls with event sourcing plus four queues. Keep the synchronous path, measure it, and fix the specific weakness that measurement shows.

The main tradeoff: the calls stay coupled, so a slow or failed dependency still affects the request, and you have no durable buffer against bursts. If surviving dependency outages without losing accepted work is a hard requirement, a narrow outbox-and-queue design may be justified (option 2 below). That requirement is not among the inputs.

This is a requirements-only review. No code, architecture or running system was examined, and nothing was measured.

## Why

### 1. Queues do not buy burst capacity under a completion deadline

The 250 ms p99 applies to **completed** work, so acknowledging a request early does not stop the clock. A queue holds excess work, and that waiting counts.

Illustration, assuming a constant end-to-end capacity C, arrivals of 800/s for 60 s then 120/s, first-in-first-out order and no starting backlog:

| Capacity C | Backlog after burst | Wait for the last burst arrival | Time to drain afterwards |
|---|---|---|---|
| 400/s | 24,000 | 60 s | about 86 s |
| 600/s | 12,000 | 20 s | 25 s |
| 750/s | 3,000 | 4 s | about 5 s |
| 800/s or more | 0 | no burst backlog | none |

Even with 100 ms of the budget available for waiting, the last arrival meets it only if C is at least 48,000 / 60.1, about **799/s**. In practice every stage on the completion path must handle nearly the full 800/s, with margin for variance. If it can, the queues are not needed to absorb this burst. If it cannot, they do not rescue the deadline.

**Caveat:** the p99 measurement window is not stated. Measured over the burst alone, only 480 of 48,000 requests may miss. Measured over a day or a month, rare bursts could be diluted within the 1% allowance. Settle this first, because it changes what "meeting the SLO" means.

### 2. Latency room is unproven

35 + 45 + 60 = 140 ms, which appears to leave 110 ms. That is not a p99 guarantee. Marginal p99s cannot be added to give the p99 of the total. With no knowledge of correlation, all three calls stay within their own limits at least 97% of the time, which says nothing firm about the 99th percentile. It also omits your own processing and database time.

Four durable queues add publish, persist, deliver and acknowledge steps, plus waiting. None of that has been benchmarked. You need the measured end-to-end distribution, both today and for any candidate design.

### 3. The single-writer database is a serious risk

It is at 70% CPU at peak. Event sourcing can add event appends, outbox records, projection updates and deduplication records, much of it on that writer.

If CPU scaled linearly with per-request work (a rough assumption), 43% more work per request would reach 100%, and about 21% more would reach 85%. The design could also reduce writer load, but nothing shows which way it goes. Also confirm that the 70% was observed at 800/s. If it was observed at a lower rate, the position is worse.

### 4. External effects remain the hard part

Without exactly-once effects, a timeout or a crash between performing an effect and recording it leaves the outcome unknown. Retrying can duplicate it, and not retrying can lose it. Neither queues nor event sourcing removes this.

Each of the three dependencies needs one of: an idempotency key it honours (with a known retention period), a way to query the outcome, or an explicit business decision about duplicates versus loss with a reconciliation process. This work is needed with the current synchronous calls too.

Event replay must also be prevented from re-triggering external effects.

### 5. Rollback and team cost are substantial

A 30-day rollback needs more than redeploying old code:

- The old path must stay runnable and tested for the whole period.
- State written by the new path must remain readable by the old one, or be reliably converted back.
- In-flight and queued work must be drained or transferred without repeating or dropping effects.
- Events and deduplication records must be retained long enough.

At a sustained 120/s, 30 days is about **311 million requests**. At an assumed one event of 1 KB per request, that is about 311 GB before indexes and replicas.

With no added headcount, the same six people would build this, keep the old path alive, and take on schema evolution, replay, dead-letter handling, ordering, backlog alerts and on-call. Their relevant experience is unknown.

## What to do instead

1. **Recommended: harden the synchronous path.** Add per-dependency deadlines within the 250 ms budget, idempotency keys, bounded retries, concurrency limits and explicit overload rejection. Call dependencies in parallel only where there is no ordering or data dependency. Count rejections and timeouts alongside completed-work p99, so that shedding load cannot make the SLO look healthy. This does not create capacity: if the system cannot sustain 800/s, the constrained component must be fixed.
2. **If durable handoff is genuinely required:** use one transactional outbox and one queue for one effect that the business agrees can finish after the request, under its own completion deadline. No event sourcing. Check the added writer load first. If that effect counts as part of "completed work", it remains under the 250 ms limit.
3. **Event sourcing:** reconsider only for a stated domain need, such as reconstructing past state or auditing every transition. Latency and burst handling alone do not justify it.

## Evidence needed before reopening the decision

**Questions to answer**

- What problem is this meant to solve: missed latency, dependency outages, burst failures, audit, or team coupling? Is the SLO missed today?
- Why four queues for three calls?
- What counts as completed, and over what window is p99 measured?
- How often do bursts occur, and can they exceed 800/s or 60 s?
- What may happen to excess requests: wait, be rejected, or complete late?
- Does the 30 days mean the period in which you may revert after cutover?

**Tests to run**

- Measure current end-to-end p99, per-call timing, errors and writer CPU at 800/s for at least 60 s.
- Load-test any candidate at the same rate, including repeated bursts and recovery.
- Inject slow and failed dependencies, timeouts after an effect succeeds, duplicate delivery, consumer crashes, a full or unavailable queue, and database stalls.
- Rehearse rollback with work in flight and verify that external effects reconcile.
- Have queue depth, oldest-message age, end-to-end latency, retry and dead-letter telemetry working before any production traffic.

## Conditions for proceeding

Proceed with a queue design only if **all** of these hold:

1. A named requirement that the hardened synchronous design demonstrably cannot meet.
2. Completed-work p99 of 250 ms or less in the burst test, over the agreed window, with rejections reported.
3. Writer CPU stays under a limit the team sets in advance, including during recovery and replay.
4. Failure tests show no lost accepted work, and every duplicate or unknown external outcome is prevented or reconciled.
5. The 30-day rollback has been rehearsed.
6. The six engineers can staff operation of both paths alongside their other commitments.
