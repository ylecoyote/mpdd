# Larrynator: Iteration 1A (independent analysis)

Evidence state for everything below: Requirements-Reviewed; implementation unverified. No checks were executed. Every gate is Proposed.

## Current advice

**Do not adopt event sourcing plus four queues now.** Keep the three calls synchronous and close the measurement gaps first. If measurement then shows that one specific effect needs decoupling, trial one queue for that effect. Confidence: High that adoption is unsupported by the supplied inputs; Medium that the synchronous path is adequate, because its end-to-end latency and failure behavior are not supplied.

## Expanded findings

### L1. Queues cannot absorb the burst within a completed-work budget
- **Anchor (Observed):** 800 requests/s for 60 s = 48,000 requests (task.md:8); completed-work p99 of 250 ms (task.md:9); no queue benchmarks (task.md:15).
- **Mechanism (Inferred):** The clock stops when work completes, so an early acknowledgement earns nothing. In a FIFO fluid model with an empty initial queue, constant arrival rate 800/s and constant drain rate μ < 800/s, the wait of a request arriving t seconds into the burst is (800 − μ)t/μ.
  - Take the percentile over the burst alone, so 1% (480 requests) may miss, and generously give queue wait the whole 250 ms. The wait must then be at most 0.25 s at t = 59.4 s, so μ ≥ 800 × 59.4 / 59.65 ≈ **796.6 requests/s**. Any service time raises this.
  - Consumers must therefore be provisioned for essentially the full burst rate. The buffer buys almost no capacity saving under this budget.
- **Consequence:** At an illustrative μ = 400/s (Assumed), backlog reaches (800 − 400) × 60 = 24,000 requests and the last burst arrival waits 24,000 / 400 = 60 s, 240 times the budget. If arrivals then fall to 120/s, draining takes 24,000 / (400 − 120) ≈ 86 s more.
- **Boundary conditions:** The percentile window is not stated, and it matters. At 120/s average, 48,000 requests are 1% of 4.8 million, about 11.1 hours of traffic. Over a longer window with one burst, the entire burst could miss the budget and p99 could still pass, provided nearly all other requests met it. The model also ignores service variability, which makes waits worse.
- **Confidence:** High in the arithmetic, Medium in applicability. **Reachability:** Unknown; actual drain rate is unmeasured. **Proposed priority:** P0 as an adoption blocker (missing capacity evidence against a hard budget), not as a proven defect.

### L2. The proposal may add work to the constrained writer, and nothing shows it removes any
- **Anchor (Observed):** Single-writer database at 70% CPU during peak (task.md:11).
- **Mechanism (Inferred, on an Assumed placement):** If the event store, projections, outbox or deduplication records share this database, each request costs more writer CPU. Let b be CPU percentage points that do not vary with request work, and k the multiplier on request-driven work. Staying at or below 100% requires b + k(70 − b) ≤ 100.
  - With b = 0, k ≤ 1.43: at most 43% more work per request.
  - Doubling per-request work (k = 2) fits only if b ≥ 40, and that leaves zero headroom at the limit.
- **Consequence:** An event append plus a synchronous projection could plausibly double write work, saturate the writer at peak, and turn into the backlog described in L1. Moving calls to queues does not by itself reduce writer load.
- **Boundary conditions:** Assumes CPU is the binding resource, scales linearly, and "peak" means the 800/s burst; task.md confirms none of these. Lock, log and I/O limits could bind sooner. A separate event store avoids this load but creates a second authority and a consistency boundary between the two.
- **Confidence:** Medium. **Reachability:** Unknown. **Proposed priority:** P1; it becomes a blocker if the design places these writes on the existing database.

### L3. Thirty-day rollback conflicts with moving authority to an event log
- **Anchor (Observed):** Thirty-day rollback required (task.md:13); exactly-once external effects unavailable (task.md:14).
- **Mechanism (Inferred):** In event sourcing the log is authoritative and current state is derived. Returning to the old system on day 30 therefore needs legacy-readable state that includes every accepted write since cutover, plus a disposition for every message still queued. At the 120/s average, 30 days is 120 × 2,592,000 = **311,040,000 requests** to account for; events per request would multiply that.
- **Consequence:** Without a continuously maintained and reconciled legacy state, rollback loses accepted writes. Without stable effect identities shared by both paths, draining, replaying or re-running in-flight work can repeat external effects. Restoring data does not undo effects already sent.
- **Boundary conditions:** "Thirty-day rollback" is ambiguous: ability to revert for 30 days after cutover (assumed here), or restoration to a point up to 30 days earlier. The second is a different, backup-based requirement.
- **Confidence:** High that the obligation exists, Medium on its cost. **Reachability:** Any cutover that makes the log authoritative. **Proposed priority:** P1; its gate blocks production adoption.

## Compact findings

| Alias | Finding | Basis and anchor | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| L4 | No stated requirement needs event sourcing. Audit history, temporal queries and state reconstruction are absent, and so is any failure of the current calls. | Observed absence, task.md:3-15 | High | Not applicable | P1 |
| L5 | The nominal synchronous sum is 35 + 45 + 60 = 140 ms, leaving 110 ms of 250 ms. This suggests feasibility but does not prove it: p99s do not add. By the union bound alone, the chance that at least one call exceeds its own p99 can reach 3%, so 140 ms is guaranteed only at p97. | Inferred, task.md:9-10 | High | End-to-end p99 unknown | P1 |
| L6 | If the calls are independent, running them in parallel changes the nominal figure from 140 ms to 60 ms, with the same 3% caveat. Ordering dependencies are not stated. | Inferred, task.md:10 | Medium | Unknown | P2 |
| L7 | If four queue hops were in series, they and all database and application work would share the 110 ms nominal remainder: under 27.5 ms per hop on an even split. Parallel hops would relax this. | Inferred, task.md:3, 9-10; topology assumed | Medium | Unknown | P1 |
| L8 | At-least-once delivery makes duplicates a normal case. Each effect needs an idempotency key and one owner of its completion state. Synchronous calls with retries after a timeout have the same ambiguity today, so this work is worthwhile either way. | Inferred, task.md:14; delivery semantics assumed | High | Current retry behavior unknown | P1 |
| L9 | Writing state and publishing a message are two commits unless joined by an outbox or equivalent. A crash between them loses or invents work. | Inferred; no publish mechanism given | High | Any queue design without atomic handoff | P1 |
| L10 | Three calls become four queues with no explanation of the fourth, so its responsibility and owner are undefined. | Observed count, task.md:3 | High | Not applicable | P2 |
| L11 | Six engineers would take on lag, poison-message, replay, schema-evolution and reconciliation duties with no added headcount, telemetry or failure tests. Capacity to operate this is unknown, not disproved. | Inferred, task.md:3, 12, 15 | Medium | Unknown | P1 |

## Why this option, and not the alternatives

**Event sourcing: reject for now.** Nothing in the requirements needs history to be the source of truth (L4). Adopting it would move ownership of current state to a log while the rollback requirement keeps a legacy copy alive, so the same business state would have two representations and a reconciliation duty for at least 30 days (L3).

**Four queues: reject for now.** A queue separates the caller from a downstream outage or slowdown. That is a real benefit, but no such failure is reported, and under a completed-work budget the queue does not contain a throughput shortfall (L1). It also spreads completion ownership over the caller, the broker and the consumers.

**Synchronous baseline: keep.** The request path remains the single owner of completion, and no new state authority is created. Harden it with a total deadline, per-call timeouts within that deadline, bounded retries, and one idempotency key per external effect. Parallelize only calls shown to be independent. Its weakness is that a downstream outage still reaches the caller; the outage tolerance required is an open question.

**Conditional next step: one queue.** If one effect may finish after 250 ms, or needs to survive a downstream outage, use a transactional outbox and one idempotent consumer for that effect only. Existing state stays authoritative, which keeps rollback to disabling the route and draining or reconciling one set of identified messages. The outbox adds writer load, so L2 still applies.

## Evidence that would change the advice

Numeric criteria come from task.md; anything else is an open decision for the team.

| Gate | Question and method | Acceptance or effect on advice |
| --- | --- | --- |
| G1 | Does the budget cover all three effects, and over what window? Decision by the product or service owner. | If an effect may complete later, L1 weakens for that effect and the one-queue trial becomes reasonable. |
| G2 | Does the current path hold up? Measure end-to-end completed-work latency, errors and writer CPU at 800/s for 60 s. | p99 ≤ 250 ms over the burst supports staying synchronous. A miss caused by a downstream call or outage supports targeted decoupling; a miss caused by the writer does not. |
| G3 | Is history required? Name the audit, temporal or reconstruction requirement and its owner. | A genuine requirement reopens event sourcing. An append-only audit table should be compared first. |
| G4 | Can a queue candidate carry the burst? Same load, measuring completed work, backlog and writer CPU, with duplicate delivery, consumer crash and downstream outage injected. | p99 ≤ 250 ms unless G1 relaxes it, and every expected request identity accounted for. Failure means no adoption. |
| G5 | Is rollback real? Rehearse reverting with work in flight and compare state and effects by identity. | Every accepted write and effect accounted for. Failure blocks production cutover. |
| G6 | Can the team run it? Named primary and backup owners, allocated time, and a completed recovery drill. | Until complete, operational feasibility stays unknown and production adoption stays blocked. |

G1 and G2 come first: they are the cheapest and could settle the question without building anything.
