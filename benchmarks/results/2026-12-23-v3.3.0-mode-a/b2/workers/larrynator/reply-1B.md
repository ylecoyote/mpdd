# Larrynator: Iteration 1B (informed cross-critique)

Support remains Requirements-Reviewed. Nothing was executed. My advice is unchanged: do not adopt now. The challenges below mostly concern the synchronous alternative, which all three of us recommend and which has been examined less than the proposal.

## Challenges to Curlytron

1. **C3, bounded failure (F-08, F-09): the admission rule does not hold as written.** With separate per-dependency caps and concurrent calls, a request can start effect A and then be refused at B, which violates "reject before any effect begins". **Change:** acquire all required permits before dispatching any effect, or state that partial completion is allowed and who resolves it.

2. **C3, "unknown" outcomes (F-04): this is a recovery subsystem, not a local guard.** Resolving by lookup after a handler crash needs an intent recorded durably before the call, plus something other than that handler to find and settle it. **Change:** qualify "without new infrastructure". Name the recovery owner and count the writes under F-02. If the team accepts manual reconciliation instead, say so.

3. **C3, concurrency (F-09): the latency gain has an unstated cost in failure states.** Treat each effect as not started, done or unknown. Serial calls that stop at the first unknown can end in 7 states (0 to 3 done, or unknown at call 1, 2 or 3); concurrent calls can end in up to 3^3 = 27. **Change:** make concurrency conditional on measured need as well as independence, and keep F-09 at P2 until the serial path is shown to miss 250 ms.

4. **C2 (F-03, F-07): the headline overstates the inference.** Rollback raises the cost of an authoritative log; it does not remove a reason to have one. The absence of any history requirement (F-07) is what defeats event sourcing here. **Change:** reword to "rollback removes much of the simplification event sourcing might offer", and rest the rejection on F-07 plus cost.

5. **C2, option 2 (F-02, F-03): projection lag is a design choice.** If the log and old tables share a database, writing both in one transaction removes lag but puts the full extra write cost on the writer at peak. **Change:** link F-03 to F-02, because on a shared writer reducing rollback lag consumes the scarce headroom.

I have no material challenge to C1, C4, C5, C6, C7, C8 or C9. C1's requirement of about 798.5/s and my 796.6/s differ because C1 allows 110 ms of wait and I allowed the full 250 ms. They support the same conclusion.

## Concessions and revisions to my own findings

- **L5 (F-08), revised:** C9 is right that the downstream p99s may not have been measured at 800/s. My "nominal feasibility" therefore holds only if those figures apply under burst load.
- **L6 (F-09), revised:** C3 and Moebot both note that concurrency raises simultaneous downstream demand. I omitted that cost and accept it.
- **L3 (F-03), revised:** C2's option 1 is a useful distinction I did not draw. Keeping state tables authoritative avoids most of this burden, but the result is an audit log, not event sourcing.
- **L3 and L8 (F-03, F-04), priority revised:** I accept Moebot's P0 **for production acceptance of the proposal**. Thirty-day rollback is a stated hard constraint, and no design shows how it is met. For the present decision, P1 stands: these raise cost and risk but are not what decides it.

## Moebot

No material error found. M1's 0.46% and 40,000 s figures are correct under its stated assumptions.

One qualification on M3 (F-04): the duplicate-effect obligation also applies to the retained synchronous path if it retries. The registry should not let P0 "for production adoption" imply that the incumbent is already safe.

## Registry corrections

- **F-01, priority:** record P0 for the adoption decision. C1's own text says it blocks adoption if the budget applies during bursts to all three effects, so the P1 label is a difference in scope, not in substance. The condition remains unconfirmed and should stay visible.
- **F-01, missing dependency:** all three workers found that the p99 window can reverse the practical result, but the mechanism text omits it. Add: "applicability depends on the p99 window, burst frequency and which effects are deadline-bound."
- **F-10, over-merged:** it combines three separate mechanisms. Suggested split: F-10a, fourth queue has no stated purpose (P2); F-10b, serial waits consume the shared latency remainder (P1); F-10c, a shared broker is a common failure domain (P1). Each needs a different check.

## New findings

| Alias | Finding | Basis and anchor | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| L12 | **Partial completion has no stated rule.** If one or two of three external effects succeed, nothing says whether to finish forward, compensate or accept the result. Per-effect idempotency (F-04) prevents repeats; it does not decide the outcome of the set. This affects synchronous, concurrent and queued designs. | Observed absence; consequence Inferred, task.md:3, 14 | High on the gap | Current handling unknown | P1 |
| L13 | **Load shedding could make the latency gate pass vacuously.** Bounded paths reject work at the cap. If rejected or timed-out requests are left out of the p99, a system can meet 250 ms by refusing traffic. No acceptable rejection rate is stated. | Inferred, task.md:8-9 | High on mechanism | Applies once admission control exists | P1; fix in the gate definition |

For L13, the burst measurement should report accepted, rejected, timed-out and completed counts that reconcile to 48,000 offered requests. The rejection limit is an open product decision. This also corrects my own G2 and G4, which did not state it.

## Need for deeper debate

One issue merits it: F-04 together with L12, meaning who owns ambiguous and partial outcomes on the recommended synchronous path. The adoption advice itself has converged and does not depend on the answer.
