# Curlytron: 1B informed cross-critique

Support: Requirements-Reviewed. No checks executed. I agree with Moebot's verdict: reject the bundle now, keep and measure the synchronous path. The challenges below concern remediations and checks, not that verdict. "Moebot C2" and similar are Moebot's check labels; my findings are "Curlytron C1" and so on.

## Material challenges to Moebot

1. **M2 / F-04, remediation.** "Do not make the event log authoritative within the rollback window" does not discharge the constraint. If the window means "revertible for 30 days after cutover", the change of authority is what starts it, so waiting before the switch uses up none of it. Basis: Inferred, conditional on that reading of F-09.
   - **Change wanted:** if event sourcing is ever reopened, keep the event log derived before the switch, then keep the old state model continuously updated and reconciled for 30 days after it. Gate this with a reverse-migration test. Moebot says that test is needed but does not define it.

2. **M1 / F-01, remediation.** "Admission control for the excess" cannot rescue the budget under Moebot's own C2-2 rule, where rejections count as misses: only 480 of the 48,000 burst requests may miss. Basis: Inferred from that rule, with p99 judged on the burst.
   - **Change wanted:** describe admission control as overload protection, not a way to meet the budget. The owner should state whether rejected requests count toward p99.

3. **M7 / F-11, recommendation 3.** One queue plus a transactional outbox still leaves two delivery mechanisms to operate. A worker can dispatch directly from the outbox table, which removes the separate publish step and the broker. Basis: Inferred.
   - **Change wanted:** make a direct-dispatch outbox the first candidate, and add a broker only for a measured need. Duplicate effects (F-05) remain, and the polling and updates still load the constrained writer (F-07).

4. **M5 / F-07, check coverage.** Moebot C2 measures the incumbent only, so it would pass even if outbox writes later saturated the writer. "Assess outbox load first" has no criterion. My K2 has the same gap. Basis: Observed in the check text.
   - **Change wanted:** add K5 below.

5. **M6, M7, M2 / F-05, F-11, F-06, Moebot C3.** Three failure mechanisms have no cell. Basis: Observed in the matrix.
   - Work published for state that then fails to commit.
   - An effect completed whose response was lost, with no worker crash.
   - Rollback while an effect has completed but is not recorded. C3-4 covers only an operation "still queued".
   - **Change wanted:** use the merged K3 below.

6. **M4 / F-02, Moebot C2-3 and C2-4.** These cells check deadlines and duplicates, but not missing or partly completed effects. A request that performs one effect and fails cleanly on the next would pass. C2-3 also has no recovery criterion. Basis: Observed in the matrix.
   - **Change wanted:** record each operation's three effects by identity. Each must end as complete, or as an explicitly recorded partial or unknown outcome with an owner. Apply the C2-4 recovery rule to C2-3 as well.

## Concessions

- **Moebot C3-3 is better than my K3-3 and K3-4.** I required the effect to be "present once after recovery" in every trial. That is unattainable where the downstream offers neither idempotency nor lookup, and `task.md` says exactly-once effects are unavailable. Holding an ambiguous outcome for reconciliation, with no blind retry, is a valid result.
- **My K2 had no fault cells.** Moebot's stalled-downstream cells belong in the merged baseline. They matter more if calls become concurrent, because several effects may be in flight when one fails. My rule "if K2-4 passes, choose concurrency" was too strong without them.
- **M3 / F-13 (visibility) and M7 / F-11 (commit/publish gap):** I did not raise either as a finding. I accept both.
- **M8, M9:** no material challenge.

## Registry check

- **F-07 merges two mechanisms and loses mine.** Curlytron C8 has an attribution part (the source and timing of the 70% reading), which fits F-07. Its other part is a different mechanism: the current calls may hold database transactions or connections open while waiting on downstreams. That is an incumbent problem, not added queue load.
  - **Requested split:** F-07a, parent F-07, "Synchronous calls made inside an open transaction may hold database resources for the downstream wait". Basis Assumed; confidence Low; reachability Unknown; P2. Check: inspect transaction boundaries and record transaction duration in the baseline.
- **F-12 records only the benefit.** Please keep my conditions as gate criteria: no ordering or data dependency, defined partial-failure handling, and downstream tolerance. Moebot also asks for a downstream capacity check, and I agree.
- **Priority changes to my positions:**

| ID | My 1A | Now | Reason |
| --- | --- | --- | --- |
| F-01 | P1 | P0 for adoption | The completion definition and p99 window decide whether queues can satisfy a hard constraint, and both are unanswered |
| F-02 | P1 | P0 for adoption; P1 for the incumbent | Neither path has evidence against a hard budget |
| F-04 | P1 now | P0 for event-sourcing adoption | Required rollback has no reverse path supplied |
| F-05 | P1 now | P0 for queue adoption; P1 for the incumbent | Matches Moebot and Larrynator; frequency stays Unknown |
| F-06 | P1 now | P0 for queue adoption | Required rollback must account for pending effects |
| F-09 | P1 | P0 for adoption | Compliance cannot be judged while the constraint is ambiguous |

- **F-07:** my C8 was P2. For the added-load mechanism I support P1, becoming an adoption gate if the new writes share the database.
- **F-03, F-08:** P0 for adoption, unchanged. **F-10, F-12:** P1. **F-11:** P0 for any queue. **F-13:** P0 for adoption.
- These P0 ratings block adoption of the proposal. None says the current system is failing.
- I found no other lost mechanism among my 1A items.

## Late finding

| Alias | Mechanism | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| C9 | **Partial completion exists on the current path too.** If one of the three calls fails after another has succeeded, the operation is left partly done, and the inputs state no compensation or resume rule. F-10 covers this only across queues, and F-12 only as a condition for concurrency. Keeping the synchronous path therefore does not settle it. | Inferred | High on mechanism, if the calls have external effects | Unknown; call semantics and failure handling not supplied | P1 |

Remediation (Proposed): define the outcome for each partial combination, and record completion per effect under the shared operation identity.

## Proposal check, for the revision only

**Direct-dispatch outbox in place of outbox plus broker, for one proven-deferrable effect:**
- **First Principles:** the need would be durable deferral of one effect. A table row committed with the state change supplies that; no input requires a broker.
- **SRP:** the database owns business state and delivery intent. The worker owns attempts only.
- **DRY:** pending work is recorded once, instead of in both an outbox and a broker.
- **Ruling:** conditionally preferred over outbox plus broker, subject to K1, K3, K4 and K5. It is rejected if K5 shows the writer cannot carry it. It is not selected for adoption now.

## Revised checks (all Proposed; counts and durations Assumed / Provisional)

**K3 (merged with Moebot C3).** Run only if K1 allows deferral. Eight cells, 30 trials each, one pre-registered operation identity per trial, one deferred effect.

| Cell | Case | Expected outcome |
| --- | --- | --- |
| K3-1 | No fault (control) | One effect, marked complete; may not be held |
| K3-2 | Crash before the state and outbox transaction commits | No state change and no effect |
| K3-3 | Crash after commit, before dispatch | One effect after recovery |
| K3-4 | Crash after the effect, before recording it | One effect and marked complete, or held for reconciliation with no repeat |
| K3-5 | Response lost after the effect, worker still running | Same as K3-4 |
| K3-6 | Rollback with the effect not yet attempted | One effect, through one recorded owner; may not be held |
| K3-7 | Rollback after the effect, before recording it | Same as K3-4 |
| K3-8 | Rollback with no pending effect, then one new operation on the old path (control) | New operation completes with one effect |

Pass: all 30 trials in every cell match, and every registered identity is accounted for. Any failure blocks deferral. If a broker is used, add a cell for a publish whose state transaction then aborts; the expected outcome is no effect.

**K5. Added writer load (F-07).** Run before any pilot that shares the database. Two cells, five trials each, 800 requests/s for 60 s, on the same environment and data:

| Cell | Configuration | Expected outcome |
| --- | --- | --- |
| K5-1 | Current path, no outbox (control) | Meets the budget rule |
| K5-2 | One effect moved to the outbox, worker running | Meets the budget rule, and every deferred effect completes within the owner's completion-age limit |

- Budget rule: in every trial, at least 99% of the 48,000 offered requests finish all work the owner requires inside the budget within 250 ms. Errors and rejections count as misses.
- Record CPU, lock wait, I/O wait and outbox backlog in both cells. The completion-age limit is an open owner decision, and K5-2 cannot be judged until it is set.
- If K5-1 fails, fix the incumbent bottleneck before judging the outbox. If only K5-2 fails, the shared-database outbox stays blocked.
