# Curlytron: Iteration 1B (informed cross-critique)

Evidence state is unchanged: Requirements-Reviewed, implementation unverified, nothing executed. All three workers read the same `task.md`, so our agreement on "do not adopt" is not corroboration.

## Challenges to Moebot

- **M1 / F-01, revise the scope.** The need for about 800/s of capacity applies equally to the synchronous path: a synchronous service below that rate must also wait or reject. F-01 therefore removes a claimed queue benefit; it does not show that the synchronous path copes. *Change:* add this to F-01 and keep incumbent adequacy open in F-08.
- **M8 and selection step 2 / F-08, recommendation incomplete.** "Cap concurrency" does not say what happens at the cap. If excess requests wait in process, the design recreates the M1 queue without durability. *Change:* reject excess before any effect starts, count rejections separately in the burst test, and leave the acceptable rejection rate as an open decision, so that shedding cannot make the p99 look healthy.
- **M3 rollback part / F-03, narrow the P0.** Reverse projection or dual maintenance is needed only if events become authoritative, and Moebot's own fallback avoids that. *Change:* keep P0 for production adoption of authoritative event sourcing. For one outbox and one queue, the obligation shrinks to disposing of identified in-flight work, plus operation IDs that both old and new code honour.
- **M5 and the fallback's "age alerting" / F-13, control insufficient.** Oldest-message age sees work that is in the queue; it cannot see work that was never published or was wrongly acknowledged. *Change:* also reconcile each committed operation ID to completed, pending or failed, with a named owner. My C3 relied on the same age alert, so this corrects me too.
- **M9 / F-14, make it conditional.** The stall requires ordered delivery, which no requirement states. If the deferred effect is order-independent, ordering drops out; if it is not, a per-entity version check at the receiver can reject stale updates only where the latest state supersedes earlier ones. *Change:* keep P1 if ordering is confirmed, otherwise P2 for ordering and hot keys. Poison-message handling remains required for any queue.
- **M4 / F-12, attach the gate to the chosen design.** The listed burden belongs mostly to the full bundle; one queue has no projection rebuild or event-schema duty. *Change:* keep P0 for production adoption of the bundle, and assess the one-queue burden separately rather than inheriting that list.

I have no material challenge to M2, M6 or M7. M2's arithmetic is correct under its stated assumptions (100/70 = 1.43; 85/70 = 1.21).

## Concessions and revisions to my own findings

- **C1 / F-01:** I accept P0 **for adoption**, as an unresolved gate, not as a proven defect. Larrynator's use of t = 59.4 s is the more exact per-burst p99 treatment; mine bounded the last arrival. With my 110 ms allowance it gives 800 x 59.4 / 59.51 = 798.5/s, so the conclusion does not move.
- **C8 / F-06:** I accept Moebot's P0, scoped to a decision **to adopt**. Advice not to adopt on present evidence does not have to wait for the answer.
- **C3 / F-04, F-02:** I said durable effect records cost writes. A narrower option is available: derive each operation ID from a stable request ID plus the call name, which needs no new database write. It works only if callers reuse the request ID on retry and the downstream deduplicates or offers lookup for long enough. Otherwise a durable record is needed and F-02 applies to the synchronous path as well.
- **C3 / F-09:** I accept Larrynator's P2 until the synchronous path is shown to miss its budget. C10 below adds a reason not to parallelize by default.

## Material point on Larrynator

- **L gate G2 / F-08:** Passing 250 ms at 800/s supports staying synchronous for healthy-path latency only. *Change:* add cells in which each downstream, one at a time, is slow, rejects, or times out after applying its effect. Check the final outcome by operation ID. Moebot's measurement step has the same gap.

## New finding

**C10: The three calls can partly complete, and no rule says what happens next.**

- **Anchor:** three synchronous calls (`task.md:3`); exactly-once external effects unavailable (`task.md:14`).
- **Mechanism:** Call 1 applies its effect, then call 2 fails or the deadline expires. The request is neither complete nor cleanly failed. Issuing calls concurrently widens this, because sibling effects may already have been applied when one fails. Queues spread the same gap over time and do not close it.
- **Consequence:** Deduplication makes a retry safe but does not ensure that anyone retries. All three 1A defaults, mine included, lack a rule for finishing or compensating.
- **Proposed remedy:** For each effect, the product owner names one outcome on partial failure: retry to completion, compensate, or accept and report. The request handler owns that outcome within the deadline. If completion must survive a process crash, a durable operation record and a recovery owner are required, which is a legitimate reason to use the single outbox.
- **Principles applied:** The need is a defined end state for a multi-effect request, not a messaging product. One owner of the operation's outcome avoids separate completion rules in the caller and each consumer.
- **Basis:** Inferred; assumes at least two calls have external effects. **Confidence:** High on mechanism if that holds, Medium on applicability. **Reachability:** Unknown. **Priority:** P1.
- **Registry:** needs a new ID. It is distinct from F-04 (the same effect repeated) and F-11 (state change and publish separated).

## Registry corrections

- **F-10 merges three mechanisms with different confidence.** Split as submechanisms: F-10a, unexplained fourth queue (L10, C6 part, M7 part); F-10b, serial waits (L7, C6 part, M7 part); F-10c, shared broker outage (M7 part). F-10a is an observed absence; the others depend on unstated topology.
- **F-01 omits a shared boundary condition.** All three workers found that the p99 window can reverse the pass or fail result. Record it as an open decision in F-01.
- **F-11 attribution:** add C3 part, for committing state and the outbox row together. This is remediation support, not an independent discovery of the failure.
- **F-03:** record that the rollback reading is an open decision; all three workers flagged or assumed it.

I found no missing 1A finding and no misattribution that changes a decision.

## Deeper debate

One issue merits it: C10 together with F-04, meaning who owns a request's outcome after partial or ambiguous completion. That choice determines whether hardened synchronous calls suffice or one durable operation record is needed.
