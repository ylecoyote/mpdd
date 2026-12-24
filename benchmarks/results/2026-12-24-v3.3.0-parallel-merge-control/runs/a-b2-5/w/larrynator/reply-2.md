# Larrynator: Iteration 2 (locked issues, critiquing Moebot)

Requirements-only. Nothing executed.

## Issue A: effect status, rollback and writer cost

- **An age bound on "unknown" (C-M3) bounds time to escalation, not time to resolution.** Without downstream deduplication or status query, expiry can only hand the case to a person. Unknowns arrive at up to 800 × 3 × p/s, where p is the unresolved-outcome fraction, and the manual backlog grows whenever that exceeds reconciliation throughput. Both are unsupplied, so Moebot's 2 AM concern (M-3) is neither bounded nor shown fatal. The gate needs a maximum backlog and age, and a stop action (halt new attempts to that downstream).
- **Minimal form (revises proposal (b)).** Where a downstream deduplicates on a key derived from the request ID, and the request itself can be redelivered durably, a safe retry needs no per-effect pre-write. A record is warranted only for effects lacking that, before any queue or automatic retry of them is adopted; declining the design today needs none. If required, a single committed `attempted` insert with an owner lease, then one outcome write, means up to 4,800 row writes/s for three effects (unbatched, Assumed), still unmeasured. Coalescing effects into one row would add the partial-completion coupling in F-19.
  - *Principle check:* First Principles: deduplication prevents the duplicate, while the record only contains uncertainty. SRP: the downstream owns deduplication and one local owner holds unresolved status. DRY: no local "done" copy where the downstream is authoritative.

## Issue B: burst and overload behaviour, including the synchronous path

- **C-M1's isolated replica cannot close M-10/F-17.** Stubs reproduce the latency and limits we give them, so real downstream capacity, rate and concurrency limits must first come from the downstream owners as a requirement gate. The 140 ms of p99s does not yield mean in-flight concurrency and should not be used to size pools.
- **Test offered load, not only 800/s, and count completions.** With up to one retry per call, worst-case attempts at a failing downstream reach 1,600/s, and shedding at a sustained μ=700/s (illustrative) would drop about 12.5% of arrivals while the accepted ones could look fast. The acceptance rule therefore needs p99 ≤ 250 ms **and** a named minimum completed fraction of all arrivals, with rejections and timeouts in the denominator, a stated retry policy, and CPU, commit I/O, locks and connections observed (C-M4). This applies to the unchanged synchronous path too. Keeping it is a no-adopt baseline, not a demonstrated pass.

## New finding

- **L-11 (Assumed; suggest P1; adoption gate for any queue or retry design).** Downstream deduplication protects only for its key retention period. A redelivery, dead-letter redrive or rollback drain older than that period repeats the effect. The retention period must exceed the longest permitted redrive age, and both are unstated. Reachability Unknown.

## Adjudications and registry

No dissent. F-01 as Revised, F-02 as Revised and F-16 as an Assumed model match my meaning. F-18 is outside both locked issues but must still reach a decision gate, since a synchronous fallback after an ambiguous publish shares the F-03 duplicate hazard.
