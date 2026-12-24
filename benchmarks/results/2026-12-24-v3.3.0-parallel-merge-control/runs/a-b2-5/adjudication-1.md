## Adjudication after 1B (orchestrator)

Anchors re-read: task.md lines 3-15 (all decisive claims rest on them). Support for claims resting on these inputs: Requirements-Reviewed. Arithmetic rechecked: 800x59.4/59.65 = 796.6; 0.70x1.43 = 1.00; 800x3x3 = 7,200; sum of three p99 thresholds 140 ms is exceeded with probability at most 3% (union bound).

Proposal principle checks (before rulings):
- ES + four queues: no supplied invariant requires event history (First Principles); completion status would spread over log, queues, projections with no owner (SRP, DRY). Adds state and coordination.
- Operation record (Curlytron): invariant = each external effect has a knowable status; it contains and records ambiguity, does not eliminate it; one owner; replaces several authorities with one; downstream dedup stays as justified redundancy. Adds writer load and changes the old path. Ruling deferred to Phase 2.
- Keep synchronous + measure: no new state; concurrency would change failure semantics (partial completion).
- Moving records to a second store to spare the writer: loses atomic commit, adds a second authority.

| Challenge | Ruling | Effect |
|---|---|---|
| L-C1: drop 798.5 req/s threshold derived from 140 ms | Accepted | F-01 keeps only the zero-service-time bound |
| L-C2: record does not remove uncertainty; no claim/lease | Accepted | new F-15; proposal (b) incomplete |
| L-C3: record write cost up to 7,200 row writes/s under stated assumptions | Accepted (Assumed model) | new F-16 (parent F-02) |
| L-C4: record on both paths changes the rollback target | Accepted | F-05 history |
| L-C5 / M: P0 not established | Accepted | F-01, F-03 stay P1 (Curlytron accepts) |
| Cu on M-1: only stages every request crosses inside budget need burst rate | Accepted | F-01 Revised |
| Cu on M-2: do not move records to a second store | Accepted | rejected as a remedy |
| Cu on M-4: outbox is cheaper only for deferrable work, if measured | Accepted | F-08 history |
| Cu on M-5/6: queue telemetry not needed for today's decision | Revised | not needed to decline now; still blocks any queue adoption |
| Mo C-M1: load test needs isolated replica, stubbed effects, abort threshold | Accepted | precondition on the capacity gate |
| Mo C-M2: concurrency needs partial-completion handling; sync path overload untested | Accepted | new F-19; F-01 gate covers sync path |
| Mo C-M3: invariant needs an "unknown" outcome with owner and age bound | Accepted | F-03 history |
| Mo C-M4: m<1.43 valid only if 70% measured at 800/s; CPU may not be first limit | Accepted | F-02 Revised |

Registry corrections applied: F-07 gains the branch "if callers need results, queues keep the dependency and add hops and correlation", basis Inferred (contract change, false pass) / Assumed (callers' needs). F-05 gains rollback writer cost (link F-02); its "cannot read new state" half applies only if new state is sole authority. F-02 regains: saturation also stalls the current synchronous path during coexistence and rollback. F-06 regains downstream capacity (split to F-17). F-11 basis Inferred from Observed team inputs; duties: broker upgrades, dead-letter/poison, lag alerting, redrive, ordering, schema evolution, projection repair, on-call.

New findings (all P1, basis as stated, Unreviewed, reachability Unknown, Pending/Unresolved):
- F-14 (1B): no overload policy; admission control or shedding can pass the latency figure while work goes undone; retries can raise load above 800/s; no allowed rejection rate (L-9, CU-10). Inferred from observed absence.
- F-15 (1B): conditional on the operation record: no single-claim transition or recovery for stranded "attempted" records (L-10, L-C2). Inferred.
- F-16 (1B, parent F-02): the operation record's own writes/latency on the writer (CU-11, L-C3). Assumed model.
- F-17 (1B): no downstream capacity, rate or concurrency limit stated at 800/s (M-10). Inferred from observed absence.
- F-18 (1B): behaviour when a queue is unavailable, full or slow to accept a publish is undefined; fallback can double-execute; shared broker may be one failure domain (M-11). Assumed.
- F-19 (1B): running calls concurrently can leave partial completion with no compensation path and changes downstream/database concurrency (C-M2). Inferred.

## Materiality Lock
Issue A: effect status, rollback and writer cost: is the operation record warranted, when, and in what minimal form (F-02, F-03, F-04, F-05, F-15, F-16).
Issue B: burst and overload behaviour for in-budget work, including the unchanged synchronous path, and what must be decided or measured (F-01, F-14, F-17, F-19).
