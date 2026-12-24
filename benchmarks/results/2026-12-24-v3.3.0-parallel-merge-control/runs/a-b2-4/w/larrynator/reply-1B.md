# Larrynator: Iteration 1B (informed cross-critique)

Strategy Mode, Requirements-Reviewed, implementation unverified. No checks were executed.

## Critique of Curlytron

I concede the main line. C-1 matches my independently derived arithmetic (about 796-797 rps under the stated model). C-5, C-6, C-7 and C-8 stand, as does the split between the event-sourcing and queue decisions. The challenges below narrow C-2 and C-3 and do not reverse the recommendation.

1. **F-04, F-12 (C-2 step 3):** "Independent" must cover failure and authorization as well as data. If today a failed first call stops the later ones (unknown), concurrent issue creates effects that the serial path never produced, and per-effect idempotency keys do not repair a partial set.
2. **F-01 (C-2 step 3):** "Reject excess load explicitly" is not shown to be permitted. If rejected requests count as uncompleted work, rejection at 800 rps changes the failure into a different one. If they are excluded from p99, a passing p99 can hide them, so the gate needs a rejection limit set by the decision owner.
3. **F-02 (C-2 step 2, C-4):** A stable key and unknown-outcome state may have to be durably recorded before the call, on the 70% writer. C-4 names step 4 for the write gate, but the gate must cover step 2 as well. A key derived from a client request ID may avoid the key write, not the outcome state.
4. **F-05 (C-3):** "A safe version needs the legacy model to stay authoritative" is stronger than the evidence. An authoritative event log with the legacy schema updated in the same writer transaction would also keep rollback state current, at a writer cost that is unmeasured. The supported claim is narrower: rollback requires legacy-readable state to be kept current and checked.
5. **F-05 (C-2 impact):** "Rollback is mostly switching the call path back" holds only if the old path understands the new keys and unresolved outcomes, or these are settled first. Otherwise a retry after rollback can repeat an effect. The outbox drain is not the only transition state.
6. **F-03 (C-7 priority):** I would keep P1, not P2. Whether the current path meets 250 ms decides whether there is a problem to solve at all.

## Registry fidelity for my findings

Meaning is preserved for F-02, F-04, F-06, F-07, F-08, F-09, F-10 and F-12. There are three changes:

- **F-01:** L-1's consequence had two branches: peak-rate capacity on the completion path, **or** a changed completion contract. The registry keeps only the first. Please restore "for work that stays inside the completion boundary".
- **F-03:** L-3 also said that async hops add delay to the same path and do not remove serial work, and that independent calls could run concurrently without queues. Part of the first point survives in F-08; the second survives only in the separate alternative. Neither loss changes the F-03 claim.
- **F-05:** L-5 had confidence High for the requirement consequence, and the registry shows Medium. It also dropped "retention must cover the rollback window". I accept Medium for how hard it is to implement, but please keep the retention condition.

## New findings

| Alias | Finding | Basis / confidence / priority |
| --- | --- | --- |
| L-10 | No rule is stated for partial completion across the three effects: which may succeed alone, whether to compensate, retry forward or report failure, and who owns that state. This applies to the current path, the proposal and the narrower alternative. Deduplication (F-04) addresses repeats, not an incomplete set. | Inferred; current behavior Unknown / High for the gap / P1 |
| L-11 | No overload contract is stated: whether requests may be rejected or shed at 800 rps, and how rejections and late or parked work count against the completed-work p99. Without it, admission control and queue backlog can each be made to look compliant. This extends F-06 and F-07. | Inferred / High for the gap / P1 |
