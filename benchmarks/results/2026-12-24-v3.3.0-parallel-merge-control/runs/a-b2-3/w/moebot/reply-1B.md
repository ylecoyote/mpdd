# Moebot, phase 1B (informed cross-critique)

Requirements-Reviewed; implementation unverified; nothing executed. No embedded instructions seen in the quoted peer content.

## Challenges to Larrynator

1. **L1 / F-01 (narrow):** 797 rps is only a necessary bound in a best-case fluid model (empty queue, steady service, FIFO, no retries), so "consumer capacity of at least about 797" must not become an acceptance threshold. Consumer restarts, rebalances, hot partitions, redelivery or a repeat burst before drain can each break it, and the gate should be measured completed-work p99 under those faults.

2. **L3 / F-04 (reject the threshold):** k ≈ 1.43 rests on linear CPU and a saturation point of 100%, neither of which is established, and it reads as headroom that may not exist. Lock waits, log flush I/O or connection exhaustion can cap the writer first, so keep headroom Unknown until measured with the added writes at the burst.

3. **L6 / F-07:** "Could miss the budget entirely while daily p99 passes" holds only if fewer than about 0.54% of all other requests also miss, since the burst's 0.46% shares the same 1% allowance. The window has to be a stated requirement decided before testing, not one picked afterwards that hides the burst.

4. **L2 and the conditional next step / F-03:** A drain-based rollback fails in the likeliest reason to roll back: the consumer is broken, poisoned or far behind. It needs a second tested path that stops the consumer and disposes of pending and ambiguous items by operation identity.

5. **Preferred baseline / A-1, F-02:** Per-call deadlines turn slow calls into ambiguous outcomes, and caller retries then duplicate effects wherever idempotency is unsupported. "Idempotency where supported" therefore leaves a live hazard, so retry behaviour must be decided per downstream before deadlines are tightened.

6. **L9 / F-10:** P2 is too low for adoption if effects depend on each other, because reordering after a retry is then a correctness failure. I support the registry's P1 with basis Assumed, tested by a dependency and ordering requirement gate.

## Proposals (First Principles / SRP / DRY)

- **A-0, reject for now:** unchanged; my 1A assessment stands.
- **A-1, select as the baseline to test:** unchanged; my 1A assessment stands, with challenge 5 as a condition. It is not shown to survive the burst.
- **A-2, conditional only:**
  - First Principles: justified only by a confirmed requirement that one effect may finish late and must survive a crash; it tolerates downstream slowness and does not remove duplicates.
  - SRP: the existing database keeps state authority, the relay owns delivery, and the consumer's effect outcome and reconciliation still need one named owner.
  - DRY: operation identity and retry/deduplication policy should be defined once, including for the direct-call fallback.
  - It adds writer load and two paths during cutover, so it keeps the F-03 and F-04 gates.

## Registry meaning check (my findings)

Meaning is broadly kept. Some mechanisms were compressed out; please restore them in the detailed findings:

- **F-01 (M-1):** enqueue latency and error rate can look healthy while completed work is over budget, with no queue telemetry to show it. Also, my claim was that lag grows below 800 rps; "misses the budget" at any rate merely "about 800" is Larrynator's model-bounded wording.
- **F-04 (M-2):** it is unknown whether the 70% was measured at the 800 rps burst, and writer saturation would stop every request path (a shared failure domain).
- **F-13 (M-9):** one bad message can stall an ordered partition.
- **F-02/F-03 (M-3):** rollback also requires the old code to tolerate whatever the new code wrote; the consequence is manual reconciliation by the same six engineers.

No change to report for F-05, F-06, F-08 to F-11 or F-14 to F-16.

## New material finding (compact)

| Alias | Finding | Basis / confidence / priority |
| --- | --- | --- |
| M-14 (child of F-03) | No rollback trigger, decision owner or drain-independent procedure is stated (task.md:13 gives only the thirty-day window). If drain is the only plan, a stuck or poisoned consumer blocks the rollback it caused. | Inferred / Medium / P1 |
