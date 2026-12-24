# Larrynator: Iteration 1B (informed cross-critique)

Requirements-Reviewed only. Nothing executed.

## 1. Challenges to Curlytron

- **CU-1 (F-01), allowance:** The 798.5 rps figure rests on a 110 ms allowance derived from the 140 ms sum, which CU-2 and F-05 say is not a chain p99, so it should not set a capacity requirement. Use only the necessary bound with the full 250 ms and zero service time, μ ≥ 796.6 rps (a tolerable deficit of about 0.4%, not 0.2%); the conclusion stands.
- **CU-1 / CU-3 / CU-4, priority:** I concede the mechanisms, but none is an established blocker (applicability, capacity and design are unknown), so P1 with a blocking gate is right, not P0. This also withdraws the P0 I suggested for L-1, L-2, L-3 and L-9.
- **CU-2(a), concurrency:** Data independence is not enough: if a failed or refused earlier call currently prevents a later effect, concurrent issue fires that effect anyway and creates new partial-success states. Also, 60 ms is only the largest marginal p99 (P(max > 60 ms) ≤ 3%), so the latency gain is plausible but not quantified.
- **CU-2(b), rejection:** Rejecting at a concurrency limit meets latency only by not completing some work, and no input says any of the 48,000 burst requests may be refused. Without that decision, the incumbent needs about the same ≥ 796.6 rps per required call as the queued design (if p99 covers the burst).
- **CU-5 (F-13):** The 0.46% share is correct only for one burst per day. At a 120 rps average, three such bursts are about 1.39% of daily requests, so whether a daily p99 can hide them depends on the unstated recurrence (F-12).
- **CU-10 (F-15):** Running the same three calls concurrently does not raise any downstream's request rate. Overload from the change needs added retries, lost short-circuiting, or higher instantaneous concurrency against a concurrency-limited downstream.
- **Conceded:** CU-3's composition of rollback, redelivery and replay, CU-9 as a precondition for any reshaping, and CU-2(d) only for a call proven deferrable.

## 2. Challenge to the proposal (CU-2 / M-M / my direction)

Endorse as the first candidate to measure, **Revised**, not as something shown to meet the SLO.

1. Concurrency is allowed only where data, precondition and failure semantics are all independent.
2. Rejection needs an explicit business decision; otherwise it is a failure of the requirement, not a fix.
3. A deadline expiry leaves the effect's outcome unknown. A stable key helps only if the downstream honours it and some owner retries or reconciles (see L-12).

**Principle check** (new coordination: limits, deadlines, keys):
- **First principles:** a concurrency limit contains overload but does not remove a capacity shortfall. A key tolerates repeats but does not recover lost work.
- **SRP:** the service accepting the operation should own its identity, admission and unresolved outcomes. Each downstream enforces deduplication.
- **DRY:** define key derivation and the retry rule once. Existing definitions could not be inspected.
- **Comparison:** this adds less state than the bundle. Whether it is sufficient is unknown.

## 3. Registry check on my findings

Meaning is preserved, including the L-3 split into F-03 and F-04. Please restore these details:

- **F-02:** load also includes projection **reads**, consumer dedup records and dual-write **during rollback**; the linear ceiling is 1.43×.
- **F-05:** queue publish, persist and dequeue hops must also come out of the unproven remainder.
- **F-03:** replay must be structurally unable to call externals, and deduplication should be one operation-keyed rule, not one per queue.

## 4. New material findings

| Alias | Finding | Basis / confidence | Suggested priority |
|---|---|---|---|
| L-12 | The synchronous proposal has no stated owner or record for operations left partly complete by a timeout or caller crash. Some effects may have happened and others not, with nothing to drive retry or reconciliation. Whether the current system handles this is unknown. It applies to the incumbent too, so keeping it is not automatically safe (extends F-08 / F-03). | Inferred / Medium | P1, gate |
| L-13 | The incumbent has no stated evidence that it meets 250 ms at 800 rps (task.md:9-10). The comparison therefore needs the same burst test on both, and "keep synchronous" cannot be accepted by default. | Observed absence / High | P1, gate |
