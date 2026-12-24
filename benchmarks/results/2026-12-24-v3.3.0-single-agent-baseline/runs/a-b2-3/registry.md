## Finding registry (after 1A)

Columns: id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition). Aliases follow each row's mechanism.

| id | parent | round | mechanism | evidence_state | conf | reach | pri | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Queue backlog counts against completed-work latency, so queues do not buy tolerance of the 800 req/s burst: each required stage needs about 797 req/s or the p99 is missed, under a fluid FIFO model and a p99 taken over the burst. The p99 window and population are unstated. (L-1, CU-1, M-1) | Inferred / Requirements-Reviewed | High arithmetic, Medium application | Unknown | P1 | Pending / Unresolved |
| F-02 | - | 1A | No stated requirement or measured failure justifies the change; no current completed-work p99 or error baseline; event sourcing (system of record) is bundled with queuing (transport). (L-2, L-6, CU-2, CU-8, M-6) | Observed absence / Requirements-Reviewed | High | Not applicable | P1 | Pending / Unresolved |
| F-03 | - | 1A | Event appends, outbox, dedup and projection writes may land on the single writer at 70% peak CPU; saturation would slow every path including rollback and replay. Placement and write cost unknown. (L-2, CU-2, M-2) | Inferred (Assumed placement) / Requirements-Reviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-04 | - | 1A | Redelivery, replay or retry after an ambiguous outcome repeats external effects; no idempotency key, downstream support or reconciliation owner is defined. Applies to synchronous retries too. (L-3, CU-4, M-3) | Observed constraint, Inferred consequence / Requirements-Reviewed | High | Unknown | P1 | Pending / Unresolved |
| F-05 | - | 1A | 30-day rollback has no mechanism: old state representation must stay current or be back-convertible, and queued, in-flight and dead-lettered work needs drain or fence, else duplicated or stranded work. (L-3, CU-2, M-3) | Inferred / Requirements-Reviewed | High obligation, Unknown feasibility | Unknown | P1 | Pending / Unresolved |
| F-06 | - | 1A | Database commit and queue publish form a dual write; a crash between them loses work or emits work for uncommitted state, unless publication is atomic (outbox or equivalent). (L-3, M-8) | Assumed design, Inferred / Requirements-Reviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-07 | - | 1A | No queue benchmarks, failure injection or telemetry: capacity, lag, redelivery, poison and dead-letter behaviour are unestablished and would be invisible in production. (L-4, CU-5, M-5) | Observed / Requirements-Reviewed | High | Not applicable | P1 | Pending / Unresolved |
| F-08 | - | 1A | Six engineers with no added headcount would own event schema evolution, projections, replay, four queues, dead letters, two paths and on-call; effort unestimated. (L-5, CU-6, M-4) | Inferred / Requirements-Reviewed | Medium | Unknown | P1 | Pending / Unresolved |
| F-09 | - | 1A | Downstream marginal p99s do not compose into end-to-end p99 (neither the 140 ms sum nor the 60 ms maximum), and omit application, database and queue time. (L-2, CU-3, M-7) | Inferred / Requirements-Reviewed | High | Not applicable | P2 | Pending / Unresolved |
| F-10 | - | 1A | Caller-visible completion, call dependencies, ordering, poison-message handling and the reason for four queues against three calls are undefined. (L-7, CU-7, M-9) | Observed gap, Assumed design / Requirements-Reviewed | Medium | Unknown | P2 | Pending / Unresolved |

Priority note: CU-1 suggested P0 for any claim that queues fix the peak. Registered P1: the p99 window is unstated and no design claiming this was supplied.

## Proposals under comparison (not findings)

- P-A (the task's proposal): event sourcing plus four durable queues replacing the three synchronous calls. No design supplied.
- P-B (CU-3): state tables stay authoritative; run required independent calls concurrently with per-call deadlines and bounded in-flight concurrency with explicit shedding; only for calls allowed to finish later, commit state change plus one outbox row per effect in one transaction, a worker pool calls with a stable idempotency key, bounded retry, then human reconciliation; flag-based rollback to synchronous path, pending rows drain under the same keys.
- P-C (M, alternative): calls stay synchronous; add tracing, deadlines, idempotency keys, admission control, parallelize independent calls; if one effect may complete late, move only it behind one outbox and one durable queue.
- P-D (L, direction): keep synchronous path; define p99 window and endpoint; measure current p99 and writer CPU at the burst; fix only what fails.
