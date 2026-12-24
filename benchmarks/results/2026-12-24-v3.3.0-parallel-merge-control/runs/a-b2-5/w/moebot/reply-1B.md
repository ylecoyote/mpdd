# Moebot: Iteration 1B (informed critique)

Requirements-only. Nothing executed. Challenge IDs are local.

## Challenges to Larrynator

**C-M1 (measurement plan).** "Measure ... at 800 req/s for 60 s" names no safe environment, yet the writer is already at 70% CPU at peak and the calls have external effects. The test needs an isolated replica of the writer, stubbed or sandboxed downstreams that reproduce their latency and limits, and an abort threshold, or the measurement can itself cause an outage or duplicate effects.

**C-M2 (keep synchronous, parallelize).** Independence of data is not enough to run the calls concurrently: if one call fails or times out after others have applied their effects, partial completion needs a defined compensation or reconciliation path, and concurrency also changes in-flight load on downstreams and database connections. Keeping the synchronous path is a sound no-adopt baseline, but nothing shows it survives the burst either, so its overload behaviour (timeouts, bounded retries, admission control) belongs in the same test.

**C-M3 (L-3 invariant).** "Applied once in business terms" cannot be enforced by the queue design when exactly-once is unavailable and a downstream neither deduplicates nor answers status queries. The invariant needs a third outcome, "unknown", with a named owner, a bounded age and a manual reconciliation procedure.

**C-M4 (L-2, narrow).** The m < 1.43 ceiling is valid only if the 70% was measured at 800 req/s, and CPU may not be the first limit: commit I/O, locks or connections on the single writer are unmeasured. The test should not pass on CPU alone.

## Concessions
- L-1: agree with the bound and its window caveat; it matches M-1.
- L-3: synchronous retries may already carry the duplicate hazard. Redelivery and replay still add automatic triggers for it.
- L-5 and L-7: agree. Union bound gives p97 only; event sourcing and queueing are separable.
- L-4: agree that rollback needs current old-path state and a drain or transfer of in-flight work.

## Registry check on my findings
- **F-01, F-03, F-05, F-08, F-12, F-13:** meaning kept.
- **F-02:** M-2's blast radius was dropped. Writer saturation can also stall the *current* synchronous path during coexistence and rollback. Please restore it, since it affects whether rollback is usable.
- **F-06:** M-7's "downstream capacity at 800/s unknown" was dropped. Registered below as M-10.
- **F-07:** meaning kept.
- **F-11:** M-5 was submitted as Inferred and is registered as Assumed. The six-engineer and no-headcount inputs are Observed and the burden is Inferred. Its duties (broker upgrades, dead-letter and poison handling, lag alerting, redrive, ordering, schema evolution, projection repair, on-call) should stay in the detailed record.

## New material findings
- **M-10 (Inferred from Observed absence; suggest P1; adoption gate):** No downstream capacity, rate limit or concurrency limit is stated for 800 req/s. Any design, current or proposed, that must complete inside 250 ms fails if a downstream is the slow stage, and uncoordinated retries under timeout add load to it.
- **M-11 (Assumed; suggest P1; adoption gate):** Behaviour when a queue is unavailable, full or slow to accept a durable publish is undefined. Producers must block, reject or fall back to the synchronous call. A fallback can double-execute an ambiguous publish, and a broker shared by all four queues would be one failure domain (topology unknown).
