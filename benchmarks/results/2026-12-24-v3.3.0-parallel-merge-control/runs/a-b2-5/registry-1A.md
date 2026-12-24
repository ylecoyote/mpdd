## Finding registry after 1A (priorities are orchestrator-assigned; adjudication Pending)

| id | parent_id | originating_round | mechanism (worker aliases) | evidence_state (basis / support) | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | A required stage draining below about 797/s completes burst work after 250 ms if p99 is judged over the burst; queues do not remove the need for near-burst-rate capacity (L-1, CU-1, M-1) | Inferred (fluid model; window Assumed) / Unreviewed | High within model | Unknown | P1 | Pending / Unresolved |
| F-02 | - | 1A | New writes (events, projections, outbox, dedup) on the single writer at 70% CPU can saturate it; linear ceiling about 1.43x; replay competes with live traffic (L-2, CU-3, M-2) | Inferred from Observed 70% / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-03 | - | 1A | Redelivery, or replay reaching effect handlers, repeats external effects (L-3, CU-2, M-3) | Inferred / Unreviewed | High mechanism | Unknown | P1 | Pending / Unresolved |
| F-04 | - | 1A | State commit and message publish can diverge, losing or orphaning work (L-3) | Inferred / Unreviewed | High mechanism | Unknown | P1 | Pending / Unresolved |
| F-05 | - | 1A | 30-day rollback: old path cannot read new authoritative state or tell which in-flight effects happened; drain duplicates, discard loses (L-4, CU-2, M-3) | Inferred / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-06 | - | 1A | Downstream marginal p99s do not give a chain p99 (union bound gives only p97 <= 140 ms if sequential); neither design is shown to meet 250 ms (L-5, CU-5, M-7) | Observed inputs, Inferred consequence / Unreviewed | High | Not applicable | P1 | Pending / Unresolved |
| F-07 | - | 1A | Asynchrony changes the caller contract (accepted vs completed); measuring at enqueue falsely passes; results or read-your-writes may be needed (L-6, CU-9, M-8) | Assumed / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-08 | - | 1A | No stated problem or requirement necessitates event sourcing or queues; the two are separable and unbundled cheaper options are not compared (L-7, CU-4, M-4) | Observed absence, Inferred consequence / Unreviewed | High | Not applicable | P1 | Pending / Unresolved |
| F-09 | - | 1A | Event log, queue state, projections and state tables become competing authorities for completion, with no named owner (L-7, CU-3, CU principle check) | Inferred / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-10 | - | 1A | Four queues for three calls; no stated role, owner or ordering need (L-7, CU-8) | Observed / Unreviewed | High | Not applicable | P2 | Pending / Unresolved |
| F-11 | - | 1A | Six engineers, no added headcount: build and operating load unestimated, feasibility unknown (L-8, CU-7, M-5) | Assumed / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-12 | - | 1A | No queue benchmarks, failure injection or telemetry: latency, redelivery, poison, backlog drain and recovery unmeasured and undetectable (CU-6, M-6) | Observed / Unreviewed | High | Not applicable | P1 | Pending / Unresolved |
| F-13 | - | 1A | Immutable event log raises retention, deletion, storage-growth and restore-time questions; no requirement supplied (M-9) | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved |

Registration notes: L-1/CU-1 suggested P0; registered P1 because no capacity figure establishes a blocker (the adoption gate holds the path instead).

Proposals on the table (not findings): (a) Larrynator: keep the synchronous path, measure, parallelise if independent, consider one queue for one deferrable effect. (b) Curlytron: keep current-state tables authoritative; one operation record per (request, effect) with a stable idempotency key, states pending, attempted, confirmed/unknown, one owner, used by both old and new paths, doubling as outbox; replay never invokes effects; unknown retried only if the downstream deduplicates, else reconciled; admission control or concurrency for in-budget work.
