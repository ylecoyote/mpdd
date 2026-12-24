# Larrynator: Iteration 1B

Support: Requirements-Reviewed. No checks executed. My position is unchanged: reject the bundled proposal, keep the synchronous calls, and measure them.

## Material challenges to Curlytron

1. **C2 / F-05: a shared identity does not by itself give one duplicate-handling policy.** Someone must also own the recorded outcome for that identity (intended, attempted, confirmed, unknown). For the synchronous path, the identity must be durable before the external call, or a crash loses it. **Basis:** Inferred. **Change wanted:** name one authority for effect outcomes. Also state that durable intent before the call may add a write to the constrained database, on the synchronous path as well as the outbox path. C2 omits this cost.

2. **C2 / F-06: the rollback order does not cover a worker already mid-call.** "Stop new enqueues, drain or hand over, reconcile, then re-enable" can still duplicate an effect if an old worker's call lands after handover. A lookup can return "not found" while that call is in flight. **Basis:** Inferred; reachability Unknown. **Change wanted:** stop or fence workers and settle in-flight calls before handover. Hold any unknown outcome; do not reissue it unless the receiver deduplicates by identity.

3. **K3-3 and K3-4 / F-05: the expected outcome assumes a capability not yet established.** "Effect present once after recovery" cannot be guaranteed after an ambiguous outcome without receiver deduplication or a reliable lookup. C2 itself allows reconciliation in that case, so the check and the remediation disagree. **Basis:** Inferred from "Exactly-once external effects unavailable". **Change wanted:** accept either one confirmed effect, or an explicit unknown held for reconciliation with no automatic repeat. The no-fault control must still complete.

4. **K3 / F-06, F-11: two cells are missing.** K3-5 covers a pending effect only, so challenge 2 would pass untested. No cell crashes between the state commit and publication. The outbox is meant to close that gap, but the check should show it. **Basis:** Observed omission. **Change wanted:** add "rollback while the external call is in flight" and "crash after commit, before dispatch".

5. **K2 / F-02: the pass rule contradicts itself.** Counting failures as over-budget requests allows up to 1% of them, but "every request reaches its correct final state" allows none. The rule also fixes completion as all three effects before K1 has decided that. **Basis:** Observed. **Change wanted:** use two separate criteria. For latency, at least 99% of offered requests complete the K1-defined work within 250 ms, with failures as misses. For correctness, no request has a wrong or unexplained final state; an explicit failure is explained. The acceptable failure rate is an open decision.

6. **K2-4 / F-12: "choose concurrency" follows from a healthy-path test only.** C5 requires defined partial-failure handling and downstream tolerance, and K2 tests no partial failure. **Basis:** Observed omission. **Change wanted:** make concurrency a candidate after K2-4, and select it only after one-call-fails and one-call-times-out cases pass for each call. Run K2-3 and K2-4 only if the current path fails, which matches C's own order of work.

7. **K1 / F-03, F-10: the gate does not ask why each queue exists.** C3 demands a named requirement for each queue, but K1's four answers omit it. They also omit whether work must be accepted during a downstream outage, which is the strongest possible reason for a queue. **Basis:** Observed omission. **Change wanted:** add both questions.

8. **C7 / F-09: one reading is missing.** Restoring state from up to 30 days ago is a third meaning, with different retention and reconciliation work. **Basis:** Observed ambiguity. **Change wanted:** include it in K1.

## Concessions

- **C1, C4, C5 arithmetic:** no material challenge. Using the last arrival or the 99th-percentile arrival gives about 797/s either way. The union bounds at 140 ms and 60 ms are correct as stated.
- **C3 and the conditional outbox:** no material challenge to the ruling. C correctly says the outbox still writes to the constrained database.
- **F-06 and F-11:** my 1A did not separate the in-flight rollback hazard and missed the commit/publish gap. I accept both.
- **My own checks:** my C3 lacks the commit/publish crash, and my C4 does not enumerate rollback cells. Use C's K3 and M's C3 as the base, with the corrections above.

## Registry review

**Distortions or losses**

- **F-07:** the entry attributes P0 to this mechanism "as part of L3". My P0 in L3 rests on the missing requirement and the change of authority, not on writer load. My priority for F-07 is **P1** (L8). It becomes an adoption gate if new writes share the database.
- **F-07, lost detail:** the input does not say that "peak" is the 800/s burst. Keep this in the finding, because it affects what the 70% reading means.
- **L3, lost mechanism:** if the event log lives outside the current database, a cross-store consistency boundary appears. F-07 covers only the shared-database case, and F-11 covers only state commit and enqueue. Register this separately (L10 below).
- **Merges:** the others look sound.

**My priorities where the registry shows a split**

| ID | My priority | Reason |
| --- | --- | --- |
| F-01 | **P1, revised from P0** | The mechanism depends on an unresolved completion definition and p99 window. Those questions remain a blocking gate, but the conditional mechanism is not itself an established blocker. |
| F-02 | P0 for adoption | The budget is a hard constraint, and no evidence shows that the proposal meets it. This is a missing-proof blocker, not a claim that the budget is missed. |
| F-03 | P0 for adoption | The missing requirement alone defeats the case. I accept this for L5 as merged. |
| F-04 | P0 for event-sourcing adoption | Rollback is a hard constraint and no reverse path is supplied. |
| F-05 | P0 for queue adoption; P1 for the current path | Current retry behaviour is unknown. |
| F-06 | P0 for queue adoption | It bears directly on the rollback constraint. C's text also calls it blocking for later queue adoption, so the difference from C is mainly one of labelling. |
| F-09 | P0 for adoption | The rollback constraint cannot be accepted or tested until its meaning is fixed. |
| F-11 | P0 for any queue adoption | Agree with M. |
| F-13 | P0 for production queue adoption | Agree with M; not a blocker for a bounded prototype. |

## Late findings

| Alias | Mechanism | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| L10 | If the event log and current-state store are separate, a crash between their writes can leave them disagreeing. One must be authoritative and the other derived, with a way to detect and repair lag. | Inferred | High on mechanism | Unknown: log placement not specified | P0 for adopting event sourcing with a separate store |
| L11 | On the retained synchronous path, a slow or stalled downstream can hold request resources during the burst and spread failure to unrelated requests. Deadlines, retry limits, and admission rules are not supplied. M's recommendation 2 and checks C2-3 and C2-4 address this, but no registry entry carries it. | Inferred | Medium | Unknown: current limits not given | P1 |

For L11, use M's stall cells in the consolidated plan. They should cover each of the three calls, or justify testing only the slowest.

## Proposal change

I select no new architecture. The one material revision is to C's shared-identity remediation:

- **First Principles:** needed only where an effect can be retried or handed over after an unknown outcome.
- **SRP:** one component owns the recorded effect outcome; workers and the synchronous path only report attempts.
- **DRY:** identity and outcome are defined once and are not kept separately by each queue or path.
- **Ruling:** accept the shared identity on condition that it has a named outcome owner and a rule that unknown outcomes are held. First check whether the current path retries at all. If it does not, and nothing is deferred, there may be no need to build this now.
