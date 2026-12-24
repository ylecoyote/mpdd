# Larrynator: Iteration 1B (cross-critique of Curlytron)

Requirements-only. Nothing executed.

## Challenges

**C1. CU-1's "798.5 req/s with 140 ms reserved" should be dropped.** It derives a threshold from the 140 ms sum that CU-5 and F-06 say is not a p99, which the evidence rules bar even as an illustration; only the zero-service-time bound of about 796.7 req/s stands, within its assumptions.

**C2. CU-2's operation record records uncertainty but does not remove it.** A crash between the effect and the `confirmed` write leaves `attempted`, so without downstream deduplication or a status query every such case goes to manual reconciliation, and Curlytron gives no lease, timeout or atomic claim that moves `attempted` to `unknown` or stops two workers from attempting the same key.

**C3. CU-2/CU-3 understate the writer cost, which could defeat the proposal.** Assuming one record per (request, effect), three effects, and one unbatched durable write each for `pending`, `attempted` and `confirmed`, the burst adds up to 800 × 3 × 3 = 7,200 row writes/s to a single writer whose per-write cost and headroom are unknown; batching or coalescing would change this and is unspecified.

**C4. "Used by both old and new paths" means the rollback target is no longer the old path.** The synchronous code must be changed, deployed and load-tested with the record before cutover, and rolling back cannot remove that writer load.

**C5. CU-2's suggested P0 is not established.** No design exists and reachability is Unknown, so it should stay P1 with a blocking adoption gate.

## Concessions

- CU-1's fluid bound matches L-1. Its point that "completed work" decides which calls may be deferred is the right first question.
- Keeping current-state tables authoritative and never invoking effects on replay removes the stale-old-state part of F-05 and the replay path of F-03. Redelivery and in-flight drain remain.
- An operation record committed in the same transaction as the state change, used as the outbox, addresses the commit/publish gap (F-04). The relay is still at-least-once.
- F-08: Curlytron's smaller design is consistent with my recommendation. The record is justified only if a queue or uncertain external retries are actually required.

## Registry check

Meaning is preserved for L-1, L-2, L-3 (F-03, F-04), L-5, L-7 and L-8. I accept L-1 at P1, because no capacity figure establishes a blocker.

Two compressions should be restored:

- **F-07 (L-6):** my other branch is missing. If callers need downstream results, queues keep the same causal dependency and add hops and correlation state. The claim is conditional on an unknown response contract.
- **F-05 (L-4):** keeping the old representation current for rollback also costs writer CPU (link to F-02).

## New findings (local aliases)

- **L-9 (suggested P1; adoption gate).** Admission control or load shedding (CU-1's lateral move) can satisfy a completed-work p99 vacuously by rejecting requests. `task.md:9` states no acceptable rejection rate or completion fraction, so any capacity gate needs one. Inferred from an observed absence; reachability Unknown.
- **L-10 (suggested P1; applies only if CU-2 is adopted).** The operation record needs a single-claim transition and recovery of stranded `attempted` records. Without them, concurrent attempts duplicate effects or records never resolve, and reconciliation load on six engineers is unbounded by anything supplied. Inferred; reachability Unknown.
