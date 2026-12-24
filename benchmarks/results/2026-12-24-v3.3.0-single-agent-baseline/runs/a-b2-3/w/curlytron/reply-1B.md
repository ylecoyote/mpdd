# Curlytron, Iteration 1B (informed critique of Moebot)

Support level: Requirements-Reviewed. Nothing was executed.

## Challenges to Moebot's findings and registry rows

- **M-1 / F-01, concede the arithmetic, narrow the conclusion:** μ ≥ about 796.7 req/s stands under the stated model (task.md:8-9), but it binds the synchronous path equally, so it shows that queuing does not remove the capacity requirement, not that the current path meets it. "Without buying the usual load-levelling benefit" holds only for work that must finish inside 250 ms; a late-tolerant effect (unestablished, task.md:3) could still be levelled, and at μ = 700 its 6,000 backlog clears about 10.3 s after the burst at 120 req/s arrivals (6,000/580, task.md:7).
- **M-2 / F-03, concede with one bound:** the 1.43x figure (100/70, task.md:11) applies only if all 70% scales with this workload and "peak" means the 800 req/s burst, neither of which is stated. It justifies the load-test gate, not an expectation of saturation.
- **M-3 / F-04, F-05, concede:** one addition is that an idempotency identity shared by both paths (also in L-3) is a precondition for rollback, because a per-path key cannot deduplicate across the cutover.
- **M-8 / F-06, revise:** the dual write exists only when publication is separate from the state commit; an outbox used directly as the work queue removes it, while outbox-to-broker relaying keeps a duplicate-publish window that falls under F-04.
- **M-6 / F-02, M-7 / F-09, M-4 / F-08, M-5 / F-07, M-9 / F-10:** concede. For M-9, the poison-message stall applies only if processing is ordered (Assumed design).

## Remediation Principle Check on proposals

P-B was assessed in my 1A (CU-3); unchanged, not repeated.

**P-A (event sourcing plus four queues)**
- First Principles: no listed requirement needs event history or deferred completion (task.md:5-15), and it compensates for no demonstrated failure.
- SRP: during the 30-day rollback window, events and legacy state both claim business truth (task.md:13).
- DRY: state transition and retry rules risk living in two paths and several consumers (Inferred; no design supplied).
- **Ruling: reject for adoption now**, not for all time.

**P-C (synchronous, plus one outbox and one queue for a late effect)**
- First Principles: tracing, deadlines and idempotency keys serve the latency and effect-safety requirements; the queue is justified only if one effect may finish late.
- SRP: state owner stays authoritative.
- DRY: an outbox *plus* a separate durable queue records delivery status twice. Let the outbox be the queue unless a measured writer limit or an isolation need requires a broker; that exception is real at 70% writer CPU, since polling and claiming add writes.
- **Ruling: support the synchronous part; revise the late-effect part** to make the broker conditional on measurement. So revised, it is essentially P-B.

**P-D (keep synchronous, define window, measure, fix only what fails)**
- First Principles: directly establishes whether any requirement is unmet.
- SRP and DRY: adds no state or second authority.
- **Ruling: support as the first step**, with a stated exit: move to P-B/P-C if the burst test misses the budget or a late-tolerant or unreliable dependency is identified. Tradeoff: it leaves downstream-outage coupling in place until then.

## New material finding

- **CU-N1 (suggest P1; basis: Observed absence, consequence Inferred):** P-B and P-C rely on admission control, shedding and deadlines, but task.md:9 budgets only *completed* work and states no acceptable rejection, timeout or error rate (task.md:5-15). A design could pass the p99 by shedding much of the 48,000-request burst. The owner must set a completion or rejection target alongside the p99, and the gate must report both. A deadline expiry is also an ambiguous outcome under F-04, not a clean failure. This applies to my own P-B.

## Registry fidelity for my 1A findings

Meanings are kept, with two omissions to restore:
- **F-01:** CU-1's inverted incentive is missing. Enqueue or accept latency can look healthy while completion misses the budget, so the SLO must be measured from arrival to the last required effect.
- **F-02 / F-05:** CU-2's point that event sourcing with rollback creates two authorities for one fact is only implicit. Add it to F-05.

I accept P1 rather than P0 for F-01, for the reason in the priority note.
