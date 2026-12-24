# Curlytron: Iteration 1B (cross-critique)

Basis: Requirements-Reviewed. All remedies are Proposed and unexecuted. I agree with Moebot's recommendation.

## Challenges to Moebot

- **M-1, suggested P0 (F-01):** The arithmetic holds under its model, but it binds only work that must finish inside 250 ms, and task.md does not say whether any of the three effects can be excluded. Keep P1 with the gate "which calls are inside completed work, and over what p99 population", because splitting off one deferrable call would bypass the bound for that stage.
- **M-2, "the likely failure point" (F-03):** "Likely" is not supported, since M-2 itself marks reachability Unknown and the writes per request and event or queue placement are unknown. State it as an unmeasured saturation risk. Moving queues off the writer lowers this risk but opens the publish gap in C-I below, so it is not a free bypass.
- **M-3, suggested P0 (F-06):** Keeping old state current is needed when the event log becomes authoritative, not for every design. With the existing tables authoritative plus one outbox, rollback needs no state reconstruction, though drain and effect accounting remain. So this is a gate on the proposed design (P1), not an established blocker.
- **M-8 (F-05, F-11):** Per-call deadlines turn slow calls into unknown outcomes, and idempotency keys help only if the downstream honours them, which is unknown. The containment should therefore forbid automatic retry of effects until that is confirmed, and it must not count a timed-out call as completed work.

No challenge to M-4 to M-7.

## Registry check on my findings

Meaning is preserved, with two notes.

- **F-01:** the range is correct only as two different bounds: about 797/s is for FIFO (C-A, M-1), and about 789/s is a necessary bound under any discipline (L-1). Both assume the burst's requests are the p99 population.
- **F-03 and F-06:** C-B is split correctly, but its structural alternative (existing tables stay the only authority, with a transactional outbox only if durable handoff is justified) is not visible in either row. Please carry it as a Proposed remediation on F-06 and F-02. It still adds writer load (F-03) and still needs effect idempotency (F-05).

## New finding

- **C-I (P1 suggested, Inferred, confidence Medium, reachability Unknown):** if any of the four queues is a system separate from the single-writer database, a state commit and its publish are not atomic. A crash between them loses work, or publish-before-commit creates work for state that never existed. A transactional outbox closes the gap at the cost of writer load (F-03) and possible redelivery (F-05). The design's publication path and its authoritative record are not specified in task.md.
