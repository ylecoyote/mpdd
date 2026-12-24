# Moebot, Iteration 1A (requirements only, implementation unverified)

## Recommendation
Do not adopt the proposed design (event sourcing plus four queues) on the current evidence. No input in task.md states a need for event history, deferred completion or replay. Keep the three calls, measure them at 800 req/s, and fix only what the measurement shows. Revisit queues if a named effect may finish outside the 250 ms budget. Even then, start with one queue and an outbox, not event sourcing. This is Requirements-Reviewed. It does not show that the current design meets the budget.

## Findings

### M-1: Queues cannot absorb the burst inside a completed-work budget
Suggested P0 | basis: Inferred | confidence: High, if "completed work" includes queue wait (Assumed)

- **Anchor:** 800 req/s for 60 s (48,000 requests), completed-work p99 of 250 ms.
- **Failure mode:** fluid model (empty queue, constant rates, per-request capacity C below 800/s): backlog after 60 s is (800 - C) x 60, and the last arrival waits that backlog divided by C. At C = 700/s this is 6,000 items and about 8.6 s. At C = 780/s it is 1,200 items and about 1.5 s. Keeping even the worst queue wait within 250 ms, before any service time, needs C of about 797/s or more.
- **Blast radius:** the queue protects acceptance, not completion. You need nearly full peak capacity anyway, and every added hop (publish, persist, consume) spends part of the 250 ms.
- **Limit:** C is unknown, as is whether current downstream capacity reaches 800/s.

### M-2: The single writer is the likely failure point
Suggested P1 (path held by gate) | basis: 70% Observed; consequence Inferred | confidence: Medium | reachability: Unknown

- **Anchor:** single-writer database at 70% CPU during peak.
- **Failure mode:** event appends, outbox or publish state, projection writes and consumer dedup records can all land on that writer. If CPU scales linearly (Assumed) and 70% is measured at 800 req/s (Assumed), a CPU cost per request above about 1.43x today's saturates it. Replay or projection rebuild adds load to the same writer if it runs there.
- **Blast radius:** all writes, including the rollback path. Queue backlog then grows, and redelivery adds more load.
- **Gate:** measure writer CPU per request for the proposed write set at 800 req/s for 60 s, plus one rebuild under peak. The acceptable CPU ceiling is an open decision.

### M-3: Thirty-day rollback and non-exactly-once effects make migration the expensive part
Suggested P0 | basis: constraints Observed; consequence Inferred | confidence: Medium-High

- **Anchor:** thirty-day rollback required; exactly-once external effects unavailable.
- **Failure mode:** after cutover, rolling back needs the old state model kept current (dual write or reverse projection), in-flight messages in four queues drained or handed over, and a record of which external effects already ran. Without that, rollback or replay can repeat or skip effects. At 2 AM, a "just replay the queue" action can re-send them.
- **Blast radius:** duplicated or missing external effects, which restoring the database does not undo.
- **Remediation check:** First Principles: the requirement is safe retry and reversibility, which event sourcing does not provide by itself. SRP: one component should own each effect's idempotency key and outcome record. DRY: do not spread dedup rules across four consumers.
- **Gate:** for each of the three effects, state whether the downstream accepts an idempotency key or can be queried for outcome. Rehearse rollback with work in flight. Pass only if every expected request identity is accounted for and no unexplained duplicate effect appears.
- **Ambiguity:** "thirty-day rollback" could mean reverting the design within 30 days of cutover, or restoring state from up to 30 days ago. Decide which.

## Other material findings (compact)

- **M-4 Team capacity** (Inferred, Medium): six engineers with no added headcount would own four queues' lag alarms, dead letters, redrive, schema versioning, projection rebuild and on-call, plus the dual-run period. Operational feasibility is unknown.
- **M-5 No evidence base** (Observed): no queue benchmarks, failure injection or queue telemetry. Adoption gates cannot be passed today.
- **M-6 Latency arithmetic** (Inferred): 35 + 45 + 60 = 140 ms is a sum of marginal p99s, not the p99 of the chain, and excludes local, database and queue time. It neither proves nor disproves the 250 ms budget. Needs a measured end-to-end distribution.
- **M-7 Call semantics unstated** (Unknown): ordering, dependencies, whether callers need results in the response, and why three calls need four queues. If some calls are independent, running them in parallel is a far cheaper option to test.
- **M-8 Cheaper containment** (Proposed): per-call deadlines, bounded concurrency with explicit overload rejection, and idempotency keys. This does not add capacity. If measured synchronous capacity is below 800/s, the answer is capacity, shedding, or a changed completion requirement.
