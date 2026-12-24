# Moebot, Phase 1B (requirements-only; all checks Proposed, unexecuted)

## Challenges
- **F-01 / L-1 (scope of the conclusion):** The capacity floor of about 797/s is necessary for the synchronous path too, and it is not sufficient across several queued stages, where waits add. Revise F-01 to say queues do not relax the capacity need; it does not show the queued design is worse than the current one, whose behaviour at 800/s is also Unknown.
- **F-01 / F-10 (agree, make it a gate):** At 120/s the 48,000 burst requests exceed 1% of a window only if the window is shorter than roughly 11 hours (assuming one burst and about 4.8 million requests). F-01 should be held as conditional until the requirement owner states the window and burst frequency.
- **L "keep the synchronous path":** This is not a safe default until overload behaviour is known. Under a 60 s burst a synchronous chain can turn slowness into timeouts, client retries and dropped work, so the recommendation should be "keep and measure, with admission control", not "keep" as if proven (see M-8).
- **F-11 / L-8 / C-3 step 2:** Concurrent calls change partial-failure behaviour: a sequential chain can stop after a failed first call, while parallel calls may already have performed the other two effects. Revise F-11 to require independence in failure and compensation as well as in data.
- **F-06 / L-4 (minor):** The union bound of 3% holds only if all three marginal p99s describe the same request population and load, which is not stated. It should not be quoted without that condition.

## Concession
- **F-01 priority:** I withdraw my suggested P0. The blocker is not established (window, completion semantics and stage capacity are unknown), so P1 with gates holding adoption is correct under evidence.md.

## Registry check
My meanings are preserved. Two small compressions: F-02 drops that the writer is a failure domain shared by the current path and any rollback; F-11 drops "idempotency keys where downstreams support them" and load shedding (only "limits" remains). Please restore both.

## New material finding
- **M-8 (suggest P1; Inferred on an Observed absence; confidence Medium; reachability Unknown):** task.md does not say what must happen to requests the system cannot finish in time: reject, finish late, or never lose. This differs from completion semantics per effect. If accepted work must not be lost during downstream slowness or an outage, that is a real argument for durable handoff (one outbox and queue) that our "do not adopt" position has not weighed. If rejection is acceptable, load shedding suffices. **Change:** add it to the gate with the F-01 decision, and require that the baseline load test also record rejected, timed-out and retried requests and duplicate effects, not only p99.
