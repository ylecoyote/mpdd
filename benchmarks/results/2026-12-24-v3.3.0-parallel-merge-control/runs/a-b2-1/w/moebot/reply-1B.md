# Moebot, Iteration 1B (informed cross-critique)

## 1. Challenges to Larrynator
- **Concessions:** L-1's arithmetic (796.6 rps under its stated assumptions) and L-4's union bound (P(sum > 140 ms) at most 3%) hold, and L-3 is right that the operation ID should be one rule, not four dedup schemes.
- **L-1, L-2, L-3, L-9 (priority):** I challenge every P0, including the "P0 gate" labels. No capacity shortfall, duplicate effect or saturation is established, so these should stay P1 with their gates holding adoption.
- **L-3 (invariant):** "Applied logically once" cannot be promised for a downstream that honours no idempotency key (task.md:14), and reconciliation only detects and repairs afterwards. The gate needs a stated rule per downstream for the unknown-outcome case (retry, hold or compensate) and who accepts any residual duplicate or loss.
- **Remediation direction:** "Keep the synchronous path for now" is sound as a hold, but it is not evidence that the current path meets 250 ms at 800 rps. Its measurement must be able to fail the incumbent too.

## 2. Other decisive claims and the proposal
- **F-01 / CU-1:** Rest the bound on the full 250 ms (about 796.6 rps). CU-1's 798.5 rps uses the 110 ms remainder that F-05 finds is not a real allowance.
- **F-13:** Endorsed, on the assumption that the 120 req/s average is a daily figure that includes the burst; task.md:7 does not say so.
- **Proposal, "explicit rejection":** It is safe for the SLO claim only if rejections are counted and capped. Otherwise shedding most of the burst can produce a passing completed-work p99 (see M-N).
- **Proposal, "run independent calls concurrently":** Independence of inputs is not enough, because a serial chain can stop after a failed call while a concurrent fan-out has already fired the other effects. Require independence of failure outcomes too (see M-O).

**Principle check on the revised proposal:**
- **First principles:** Deadlines and bounded concurrency contain overload but do not create capacity. The idempotency key tolerates retries only where the downstream honours it.
- **SRP:** One request owner should hold the operation ID, the deadline and the partial-failure outcome. The outbox and queue should exist only for a proven deferrable call.
- **DRY:** One retry and dedup rule, defined once. Whether one already exists is unknown.
- **Ruling suggested:** endorse as the first thing to measure, not as a verified design.

## 3. Registry check on my findings
Meaning is largely preserved. Losses:
- **F-02 (M-B):** dropped that projection rebuild or post-outage catch-up competes with live traffic on the writer, and that saturation also stalls the legacy path kept for rollback. Please restore both, since each needs its own gate case.
- **F-01 (M-A):** dropped that extra queue hops spend latency budget even without backlog. F-05 and F-07 do not state it.
- **F-03 (M-D):** dropped visibility-timeout expiry as a redelivery route, distinct from consumer crash.
- **M-M principle note:** the proposal text keeps "one state authority" but drops the reason: event log plus legacy tables kept for rollback would be two authorities needing reconciliation. This belongs under F-04.

## 4. New material findings

| Alias | Finding | Basis / confidence | Suggested priority |
| --- | --- | --- | --- |
| M-N | No rule says how rejected, timed-out or failed requests count against the completed-work p99, and no maximum rejection or error rate is given (task.md:9). A p99 over completed requests alone can be met by dropping work. Applies to both the proposal and the incumbent. | Observed (absence) / High | P1, open decision in the F-13 gate |
| M-O | Changing serial calls to concurrent ones can widen partial success: effects that a failed earlier call would have prevented now occur. Current call order and compensation behavior are not supplied. | Assumed / Medium | P1, condition on the proposal (relates to F-08, F-03) |
