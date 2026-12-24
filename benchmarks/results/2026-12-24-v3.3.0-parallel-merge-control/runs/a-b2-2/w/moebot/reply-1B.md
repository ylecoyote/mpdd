# Moebot, Iteration 1B (critique of Larrynator)

Requirements-Reviewed. No checks executed. I do not challenge the recommendation to hold adoption.

## Challenges

- **L-1 (F-01), narrow the applicability:** the 789/s bound is right for a p99 over the burst, but the escape window is not exotic: the whole burst is at most 1% once the population reaches 4.8 million requests, and 120 req/s averaged over a day is about 10.4 million (assuming the average describes that window). Under a daily p99 the entire burst could miss 250 ms and still pass, so "queues do not buy burst capacity" holds only after the SLO owner fixes a burst-scale window.
- **L-4 (F-04), add a condition:** the 3% union bound is valid for any dependence, but only if all three marginals describe the same request population under the load being judged. task.md does not say the 35/45/60 ms figures were taken at 800 req/s, so they may not bound burst behaviour at all.
- **L-5 (F-05), "or reconciliation" is not an equal alternative:** reconciliation finds a duplicate after it happened and does not undo an irreversible effect. Without a downstream key or a reliable status lookup, that effect should not be retried or replayed automatically unless its owner accepts duplicates.
- **L-6 (F-06), the hold is too weak:** "until a rollback design is shown" lets a document clear the gate. It should require a rehearsal with work in flight, with every expected request identity accounted for and no unexplained duplicate effect.

No material challenge to L-2, L-3 or L-7.

## Registry check on my findings

Meaning is preserved. Changes to note:

- M-1 and M-3 went from suggested P0 to P1. I accept this, on condition that the F-01, F-05 and F-06 gates block adoption.
- M-3 is split into F-05 and F-06. Keep their link explicit: rollback itself can re-issue effects, so the F-06 gate depends on the F-05 answer.
- M-8 is spread across F-10 and F-11. F-10 should keep the point that if measured synchronous capacity is below 800 req/s, the choices are more capacity, load shedding or a changed completion requirement, whether or not queues exist.

## New material findings

None.
