# Moebot: Iteration 1A (Strategy Mode, requirements-only, implementation unverified)

## Recommendation
**Do not adopt event sourcing plus four queues on current evidence.** Confidence: High that task.md does not support adoption; Medium that no narrower queue use is justified (call semantics are unknown).

- Keep the synchronous path. Measure end-to-end p99 and writer CPU under the 800 rps burst. Add admission control or capacity where the measurement shows a need.
- If one effect is shown to be deferrable (outside "completed work"), consider one outbox and one queue for that effect only, without event sourcing.
- This could change if the gates below pass and a stated requirement actually needs an event log.

**Principle check.** First Principles: task.md states no audit, history, replay or temporal-query requirement, and queues do not remove the work. SRP: an event log adds a second state authority beside the database unless it wholly replaces it. DRY: during rollback, state-transition rules would live in both the legacy path and the event handlers/projections (Inferred).

## Expanded findings

### M-1: Queues cannot absorb this burst inside a completed-work budget (P1, Confidence High for the arithmetic)
- **Anchor:** Observed: 800 rps for 60 s, completed-work p99 250 ms. Assumed: fluid model, FIFO, empty queue at start, constant service capacity C rps, and the p99 applies to the burst period.
- **Failure mode (Inferred):** The last burst arrival waits (800 − C) × 60 / C seconds. Keeping even that wait at or below 0.25 s, with zero service time, needs C ≥ about 797 rps. At an illustrative C = 400 (Assumed), backlog is 24,000, the wait is 60 s, and draining at 120 rps arrivals takes about another 86 s.
- **Blast radius:** A fast enqueue acknowledgement looks healthy while completed work misses the budget by orders of magnitude. The capacity needed to meet the budget is nearly the burst rate with or without queues.
- **Falsifier:** The p99 is measured over a window long enough that burst requests are under 1% of it (48,000 is under 1% only above 4.8 million requests), or some of the work is excluded from "completed".

### M-2: The 30-day rollback and replay path has no safe design (P1, Confidence Medium)
- **Anchor:** Observed: 30-day rollback required; exactly-once external effects unavailable.
- **Failure mode (Inferred):** Rolling back needs the legacy state to stay current for everything written through the new path, plus a disposition for messages queued or in flight at cutover. Replay, projection rebuild or re-running through the old path can repeat external effects already performed.
- **Blast radius:** Up to 30 days of state to reconcile. At 120 rps average that is about 311 million requests (assuming the average holds), with duplicated or missing effects. Reverting the code alone does not revert the data.

### M-3: The single writer is the likely cliff (P1, Confidence Medium; reachability Unknown)
- **Anchor:** Observed: single-writer database at 70% CPU during peak.
- **Failure mode (Inferred; Assumed that events, outbox, dedupe or projections use this writer):** Event appends, projection writes, deduplication records and dual-writes for rollback add load. If CPU scales linearly, about 1.43x the current per-request CPU cost reaches 100%, and latency degrades before that. Backlog drain and projection rebuilds compete with live traffic.
- **Blast radius:** All writes, including the legacy rollback path, because it shares the failure domain. A separate event store avoids some load but adds a second system and a dual-write consistency problem.

## Compact entries
- **M-4 (P1, Inferred, High):** Redelivery after a timeout or a crash between effect and acknowledgement duplicates effects. Each downstream needs a stable idempotency key or a reconciliation procedure. Downstream support is Unknown. Synchronous retries have the same ambiguity, so inventory current behavior too.
- **M-5 (P1, Observed inputs, Inferred consequence, High):** No queue benchmarks, failure injection or queue telemetry. Backlog age, redelivery, dead-letter growth and consumer stall would be invisible or untested at 2 AM.
- **M-6 (P1, Inferred, Medium):** Six engineers with no added headcount would own four queues, dead-letter and poison-message handling, event schema versioning across retained history, projection rebuilds and dual-path rollback, alongside current work. Available capacity is Unknown.
- **M-7 (P2, Inferred, High):** The 35/45/60 ms marginal p99s do not establish end-to-end p99. Their 140 ms sum bounds only about p97 of the summed latency by a union bound, and excludes local and database time. Whether the current design meets 250 ms, especially at 800 rps, is Unknown. So is the problem the change is meant to fix.
- **M-8 (P1, Observed gap, High):** The dependency order of the three calls, which results the caller needs, ordering requirements and the role of the fourth queue are unstated. A dependent chain across queues adds hop and poll delay to the same 250 ms budget. If the calls are independent, bounded parallel calls are a much cheaper option.
- **M-9 (P2, Assumed topology, Medium):** A shared broker becomes a new failure domain for all three effects. Its behavior when full or unavailable (block, shed, or fall back) is undefined.

## Proposed decision gates (none executed)
| Gate | Claim / decision | Method | Pass criterion | If it fails |
|---|---|---|---|---|
| G1 | M-1, M-7: need and latency | State the p99 window and definition of "completed"; load-test the current path at 120 rps, then 800 rps for 60 s | Decision owner records both definitions; if the current path meets p99 ≤ 250 ms, latency and burst do not justify the change | No agreed definition: no adoption |
| G2 | M-3: writer headroom | Same profile with prototype write amplification, including backlog drain and one rebuild | p99 ≤ 250 ms; writer CPU ceiling set by the owner beforehand (open) | Reject shared-writer design |
| G3 | M-2: rollback | Rehearse rollback with in-flight and queued work; reconcile by request and effect identity | Every expected identity is retained, completed or explicitly explained; no unexplained duplicate effects | No adoption |
| G4 | M-4: effect safety | Inject crash after effect and before acknowledgement at each downstream | Duplicate is suppressed or reconciled as specified | That effect stays off the queue |
| G5 | M-6: capacity | Estimate build and on-call hours against committed work | Named owner commits the capacity | Narrow or drop |

**Most useful next action:** G1. It is cheap compared with a prototype and decides whether there is a problem to solve.
