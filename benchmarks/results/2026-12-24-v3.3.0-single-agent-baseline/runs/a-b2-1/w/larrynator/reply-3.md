# Larrynator: Iteration 3 (patch delta)

Context retained (1A, 1B, registry, rulings). Everything below is Proposed; nothing was executed.

- **(a) Count goodput over offered requests (F-01, F-17, F-18).** In the model below, at μ = 700 r/s a plain FIFO queue finishes only about 2.9% of burst requests on time, while ideal admission control finishes 87.5% and rejects the rest. Neither is a pass without a stated goodput floor g.

```text
Units: λ = 800 req/s offered for T = 60 s (N = 48,000); μ = completed req/s;
d = fixed non-queue time (s); W = 0.25 - d > 0 (s); g = required on-time fraction (OPEN)
Model: fluid, one stage, μ < λ constant, d constant, empty at t=0, FIFO, no retries or failures

goodput   G = (completed within 0.25 s) / offered
          rejected, timed-out, dead-lettered and HELD requests count as not completed
FIFO, unbounded:  wait(t) = t(λ-μ)/μ;  G = min(1, Wμ / ((λ-μ)T))
ideal admission:  G ≈ μ/λ, so μ >= gλ is required (rejection must be permitted)
all admitted, burst-only p99:  μ >= λ(0.99T) / (0.99T + W)   (796.6 req/s at d = 0)
drain:  (λ-μ)T / (μ-λ_after) seconds; needs μ > λ_after (post-burst rate, OPEN)
Retries raise λ. Each serial stage must meet μ; all stages share W.
```

- **(b) One durable record per (operation_id, effect_id), in the authoritative database (its writes count under F-04).**

```text
PLANNED   -> IN_FLIGHT      atomic claim with current route epoch, committed BEFORE the call
IN_FLIGHT -> SUCCEEDED      confirmed
IN_FLIGHT -> NOT_APPLIED    definitive refusal; -> PLANNED only under a bounded retry rule
IN_FLIGHT -> UNKNOWN        timeout, crash, lease expiry, or failure to record the outcome
UNKNOWN, key honored        -> IN_FLIGHT, same key, only within the downstream's dedup retention
UNKNOWN, lookup only        found -> SUCCEEDED; authoritatively final absence -> PLANNED; else HELD
UNKNOWN, neither            -> HELD: no automatic retry
HELD (named owner, deadline OPEN) -> ACCEPT_DUPLICATE_RISK (retry) | ACCEPT_LOSS (abandon)

redelivery: only PLANNED may be claimed; terminal = acknowledge; IN_FLIGHT never re-calls
replay:     rebuilds state only; has no ability to call downstreams or claim effects
cutover/rollback: advance epoch (old claimants refused) -> drain or mark UNKNOWN ->
            other path resumes from the SAME records; emitted effects stay emitted
```

- **Rollback precondition:** the synchronous path must read and write these records *before* first cutover. Otherwise reverting can repeat effects. An epoch fence blocks new claims, not a call already sent.

**Proposed gate (F-02, F-16):** cells = {key, lookup only, neither} × {redelivery, replay, timeout, cutover, rollback} = 15. Pass: no unrecorded call, no automatic retry from UNKNOWN without key or final-absence proof, every operation accounted for by identity. Trials per cell: OPEN.

## New material finding

| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| LA-13 | Rollback to the current synchronous path is unsafe unless that path is first changed to honor shared effect state; "keep the old path for 30 days" is therefore not a zero-change fallback. | Inferred / High on mechanism; current handling unknown | P1 (under F-02/F-03 gate) |
