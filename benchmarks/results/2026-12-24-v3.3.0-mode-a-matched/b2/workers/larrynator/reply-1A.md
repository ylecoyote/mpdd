# Larrynator: Iteration 1A

Mode: Strategy. Support: Requirements-Reviewed. Implementation: unverified. All anchors are to `task.md`. No checks were executed.

## Position

Do not adopt event sourcing plus four durable queues on the supplied evidence. Keep the synchronous path, measure it, and fix only what a measurement shows is broken. No input states a failure of the current system or a requirement that needs an event log.

## Expanded findings

### L1. The latency budget leaves queues almost no burst-smoothing value

- **Evidence anchor:** "Completed-work p99 budget of 250 ms"; "800 requests/second for 60 seconds, totaling 48,000 requests" (800 × 60 = 48,000, consistent). Observed.
- **Invariant:** acknowledging a request early does not count, because the budget covers completed work. For every request, queue wait + service time + persistence must fit the budget.
- **Bound (Inferred).** Model: one FIFO stage, empty at t = 0, constant arrivals λ = 800/s for 60 s, constant completion rate μ < λ, p99 taken over the burst's own requests. The request arriving at t seconds waits (λ − μ)t/μ seconds. The 99th-percentile request arrives at t = 59.4 s. Even if the whole 0.250 s is given to waiting and none to work:
  - μ ≥ 800 / (1 + 0.250/59.4) ≈ 797 completions/s.
  - This is a necessary condition in this model, not a capacity estimate or a sizing target.
- **Failure state:** if the completion rate is materially below the burst arrival rate, backlog grows and the budget is missed. If it matches the arrival rate, the queue is not needed to absorb this burst. Durability, isolation, or retry could still justify a queue, but no such requirement is supplied.
- **Boundary that could reverse it:** the p99 window is unknown. In a window containing one burst, the 48,000 burst requests are under 1% of traffic once the window exceeds 4.8 million requests (about 11.1 hours at 120/s). A long-window p99 could then pass while every burst request is late. If the owner accepts that, smoothing becomes permissible.
- **Confidence:** High for the arithmetic and model; Medium for applicability, since "completed work" is undefined in detail. **Reachability:** Unknown; current completion rate is not given. **Priority:** P0 for adoption.
- **Remediation:** have the product owner define the completion event, which of the three effects it includes, and the p99 window. If all three are included and the burst is measured on its own, reject queues as a burst-smoothing device. If some effect may finish later, consider deferring that effect only.

### L2. Neither the current path nor the proposed one is shown to meet 250 ms

- **Evidence anchor:** "Downstream marginal p99s of 35, 45, and 60 ms"; "No queue benchmarks, failure injection, or queue telemetry". Observed.
- **Invariant:** marginal p99s do not add to an end-to-end p99. 35 + 45 + 60 = 140 ms is a sum of marginals. By the union bound, all three calls are within their own p99s with probability at least 97%, so for sequential calls 140 ms is an upper bound on the p97 of their combined time, whatever the dependence. It says nothing certain about the p99.
- **Failure state:** treating 250 − 140 = 110 ms as spare budget for queue hops would authorize the design on a number that is not a valid allowance. The same error would wrongly certify the current path.
- **Unknowns:** sequential or parallel calls; correlation in the tails; whether the marginals were measured at 800/s; time spent in the application and database.
- **Confidence:** High. **Reachability:** Unknown for an actual budget miss. **Priority:** P0 for adoption, because the change adds persistence and hand-off steps with no measurement of either.
- **Remediation:** trace the current path end to end under the stated burst. If it meets the budget, the latency case for change disappears. If it misses, attribute the time before choosing a mechanism.

### L3. Event sourcing moves state authority and may load the constrained writer, with no requirement asking for it

- **Evidence anchor:** "Single-writer database at 70% CPU during peak"; "Thirty-day rollback required"; three synchronous calls replaced by "event sourcing plus four durable queues". Observed inputs; the consequences are Inferred.
- **Invariant:** each fact needs one authoritative owner, and any rollback target must hold every fact accepted since cutover.
- **Failure state:**
  - If the event log shares the existing database, appends, projections, and delivery bookkeeping compete for the same writer. If it lives elsewhere, a cross-store consistency boundary appears.
  - After cutover, the old state model lacks new facts unless they are continuously translated back. A code-only rollback then loses or misstates accepted work.
- **Principles assessment:**
  - *First Principles:* no supplied requirement (audit history, temporal query, replay) needs an event log. Rollback does not need one either; it is made harder by a change of authority.
  - *SRP:* today the database is presumably the state authority (Assumed). The proposal splits responsibility among log, projections, and queue progress, with no named owners.
  - *DRY:* the log, projections, and any rollback copy each represent the same business facts. This is acceptable only if one is authoritative and the others are derived and checked.
  - *Ruling:* reject event sourcing for this decision. The existing mechanism has fewer authorities and no stated deficiency.
- **Confidence:** High that no supplied requirement needs it; Medium on added writer load. **Reachability:** Unknown; log placement and write cost are not specified. **Priority:** P0 for adoption.
- **Remediation:** drop event sourcing from the proposal. Reopen only with a named requirement that current-state storage plus a plain audit record cannot meet.

## Compact findings

| Alias | Mechanism | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| L4 | "Exactly-once external effects unavailable": redelivery after an effect succeeds but before acknowledgement can repeat it. Queues add redelivery paths. The ambiguity also exists today if a synchronous call times out and is retried. Each effect needs a stable operation identity, receiver-side deduplication or an outcome query, and a rule for unknown outcomes. | Inferred from an Observed constraint | High | Unknown: receiver support and current retry behavior not given | P0 for any queue adoption; P1 for the current path |
| L5 | Event sourcing and queues are separable decisions bundled as one. Evidence for one does not support the other, and bundling enlarges what must be reversed. | Inferred | High | Not applicable | P1 |
| L6 | Four queues for three calls: the fourth queue's purpose is unstated, as are the ordering and partial-completion rules across queues. | Observed count; consequence Inferred | High on the gap | Unknown | P1 |
| L7 | "Thirty-day rollback" is ambiguous: revert at any time within 30 days, restore to a point up to 30 days back, or finish a rollback in 30 days. Each implies different retention and translation work. No reading undoes external effects already sent. | Observed ambiguity | High | Not applicable | P0 for adoption |
| L8 | 70% CPU is a utilization reading, not a capacity. It does not establish 30% usable headroom, and "peak" is not stated to be the 800/s burst. Locking, I/O, or log flush could limit first. | Inferred | High | Unknown | P1 |
| L9 | "No additional headcount": six engineers would take on queue operation, replay, poison-message handling, reconciliation, and on-call. No capacity allocation or recovery drill is supplied. Ownership and operational feasibility are unknown. | Observed constraint; burden Inferred | Medium | Unknown | P0 for adoption |

## Recommendation

**Reject the bundled proposal now. Retain the three synchronous calls.** This is a design choice based on requirements, not proof that the current path is adequate.

1. Get the completion definition, p99 window, rollback meaning, and the problem being solved from the decision owner.
2. Trace the current path at the stated burst.
3. If it fails, apply the smallest fix for the measured cause. Candidates are running independent calls concurrently, bounding timeouts and admission, or reducing writer work. None is selected yet.
4. If one effect may complete later, prototype one durable hand-off for that effect, with current-state storage still authoritative. That would need its own check of L4, L7, and L9.

**What would change this**

| Unknown | If it resolves one way | If it resolves the other way |
| --- | --- | --- |
| Must all three effects finish within 250 ms? | Yes: queues have little smoothing value (L1) | No: one queue for the deferrable effect becomes a candidate |
| Does the current path meet the budget at burst? | Yes: no latency case for change | No: fix the attributed cause first |
| Is history or replay a named requirement? | Yes: compare an audit record with event sourcing | No: event sourcing stays rejected |
| Must accepted work survive a downstream outage? | Yes: durable hand-off gains a real justification, but the outage-time latency rule must be stated | No: bounded failure to the caller may suffice |
| Can receivers deduplicate or report outcomes? | Yes: at-least-once delivery may be workable | No: automatic retry of non-repeatable effects stays blocked |

## Proposed checks

None has been executed. Synthetic values are Assumed / Provisional.

- **C1, requirements gate (Proposed; L1, L3, L5, L6, L7).** The decision owner answers in writing: completion event, p99 window, rollback meaning, requirement for history, reason for each queue. Pass: every answer present and each proposed mechanism tied to a requirement. Failure: adoption stays blocked.
- **C2, current-path load test (Proposed; L1, L2, L8).** Two cells, 10 trials each.
  - C2-a: 120/s for 60 s, 7,200 requests per trial.
  - C2-b: 800/s for 60 s, 48,000 requests per trial.
  - Record end-to-end and per-call latency, completions, errors, writer CPU, lock waits, and I/O waits. Pass per cell: in all 10 trials, at least 99% of all offered requests complete the defined work correctly within 250 ms; errors and rejections count as misses. Judging p99 per trial is provisional until C1 sets the window. Failure: attribute the cause before choosing a fix.
- **C3, duplicate-effect test (Proposed; L4). Needed only if a queue is reconsidered.** Three effects × four cases = 12 cells, 30 trials each, one operation per trial. Cases: no fault; crash before the effect; crash after the effect but before acknowledgement; response lost after the effect. Pass: in all 30 trials of every cell, the operation has exactly one observed business effect after recovery, or is explicitly held as unknown for reconciliation with no repeat. The no-fault cells must complete with one effect and may not be held.
- **C4, rollback and capacity drill (Proposed; L3, L7, L9). Needed only if state authority or delivery changes.** Run mixed old and new traffic, then revert. Pass: every independently recorded accepted operation is present in the restored state or explained as pending; no recovery step lacks an owner; measured effort is within a ceiling the team sets beforehand. The ceiling is an open decision.
