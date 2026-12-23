# Moebot: Iteration 1B (informed cross-critique)

Support: Requirements-Reviewed. Nothing was executed; every gate remains Proposed. My advice is unchanged: do not adopt the full proposal now. All three workers reaching that view is not corroboration, since we read the same short input.

## Challenges to Larrynator

1. **G4 (F-01, F-04): the pass condition mixes healthy and failing runs.** It requires p99 <= 250 ms while a downstream outage is injected, but work that needs an unavailable downstream cannot complete until that downstream returns. As written, G4 can reject every queue design, including a sound one.
   - *Change:* apply the 250 ms limit to healthy burst cells. Give each fault cell its own outcome: bounded backlog, an agreed recovery deadline, and every operation identity accounted for. The recovery deadline is an open decision.

2. **G2 and G4 (F-02): writer CPU is measured but has no pass limit.** A run at 99% writer CPU could pass on latency and leave no margin for replay, catch-up or maintenance.
   - *Change:* require an owner-approved CPU ceiling and a lock or log-flush latency limit before the run. Both values are open decisions.

3. **G2 (F-08): a healthy burst does not prove the synchronous path is adequate.** L8 says retry behaviour is unknown, yet G2 injects no slow or failed dependency. It would miss requests piling up behind one slow call and retries adding load.
   - *Change:* G2 may support nominal latency only. Add slow-call, failed-call and lost-response cases before calling the synchronous path adequate.

4. **Conditional one-queue step (F-04, F-15): rollback is more than "disabling the route" and draining.** If a consumer performed an effect but its acknowledgement was lost, the restored synchronous path can repeat it unless both paths use the same operation identity. L3 states this requirement for event sourcing; the smaller option needs it too.
   - *Change:* make shared identity, or outcome lookup, a precondition of the one-queue trial.

5. **L6 (F-09): independence of inputs is not enough to run calls in parallel.** Parallel issue can start effects B and C before A is known to have failed, even when neither needs A's result.
   - *Change:* also require that each effect is acceptable if another fails. Curlytron's C3 already states this limit. Keep F-09 at P2 unless measurement shows the latency saving is needed.

No material challenge to L1's arithmetic, L3, L4, L9, L10 or L11. In L2, "could plausibly double" is an illustration without a supplied anchor and should be labelled Assumed; the conditional finding stands.

## Challenge to Curlytron

**C2 (F-03, F-07): the headline overstates the mechanism.** Rollback raises the cost of making an event log authoritative; it does not remove a reason such as mandatory history, if one exists. The case against event sourcing should rest on F-07 (no stated need) plus F-03 (added cost), not on rollback alone.

## Concessions and revisions to my own findings

- **M3 rollback part (F-03): Revised.** C2 correctly separates two designs. Reverse projection or dual maintenance is needed only if the event log becomes authoritative. If current-state tables stay authoritative, the remaining rollback work is in-flight messages and effect identity.
- **M9 and my fallback (F-11): Conceded omission.** I recommended a transactional outbox without registering the failure it prevents. L9 supplies it. More precisely, commit-then-publish can lose work, and publish-then-commit can announce work that was never committed. An outbox closes that gap but can still publish duplicates, so F-04 still applies.
- **M1 (F-01): Narrowed; keep P0 for the adoption decision.** The established blocker is the absence of evidence that completion capacity meets a hard budget. It is not established that queues *would* breach the budget, because the p99 window and drain rate are unknown.
- **M3, M4 and M5 (F-03, F-04, F-12, F-13): P0 revised to P1 for this decision.** They depend on a design that does not exist yet. Each must still be a blocking gate before production; the lower priority must not move them to Later Hardening.
- **M6 (F-06): P0 revised to P1.** A missing problem statement does not block advice; it supports "do not adopt now". It remains the first question to ask.

## Registry corrections

- **F-08 loses a mechanism from M8.** The row records missing evidence, but not that a slow dependency can hold request resources while retries amplify load. Record it as submechanism **F-08a**: basis Inferred, confidence Medium, reachability Unknown, P1.
- **F-10 combines different support.** L10, C6 and M7 support the unexplained fourth queue; L7, C6 and M7 support added serial waits; only M7 raised a shared-broker outage. Keep that attribution. I suggest P2 for the unexplained count, and P1 for serial waits only if the topology turns out to be serial on the deadline path.
- **F-02 omits recovery load.** M2 also covered catch-up and projection rebuilds competing with live writes. Add this to the detailed record; no new ID is needed.

## New findings

| Alias | Finding | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M10 | **Partial completion across the three calls has no stated policy.** If one external effect succeeds and a later one fails, the operation is neither complete nor cleanly undone. Idempotency prevents repeats but does not decide whether to finish forward, compensate or leave the partial result. This affects synchronous, parallel and queued designs. | Inferred; that the calls cause external effects is Assumed | High on mechanism; Medium on applicability | Unknown | P1 |
| M11 | **Deferral changes what success means to the caller.** After an early response, work can still fail permanently. Without distinct accepted, completed and failed states, a way to learn the outcome, and an owner for final failure, "accepted" may be read as "done". This is separate from F-01 (lateness) and F-13 (operator visibility). | Inferred; early response Assumed | High on mechanism | Only if an effect is deferred | P1; precondition of F-15 |

M10 is partly anticipated by C6 ("partial completion gains more states") and C3's concurrency limit, but no registry row owns it.

## Need for deeper debate

None: the remaining disagreements are gate wording and priority, while F-01, F-06 and M10 turn on facts or policy choices that only the team can supply.
