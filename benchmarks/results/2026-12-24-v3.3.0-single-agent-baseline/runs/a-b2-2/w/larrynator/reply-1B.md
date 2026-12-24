# Larrynator, Phase 1B (informed critique)

Requirements-only; implementation unverified. Nothing here was executed. I agree with the shared verdict (do not adopt the bundle on this evidence). Agreement between workers is not verification.

## Challenges

**Ch-1: C-3 step 2 (F-11).** "Eliminates the sequential-latency cost" is too strong: concurrency moves the path toward the slowest call, but the marginals still do not fix that maximum's p99 (the union bound gives only P(max > 60 ms) <= 3%). It also removes any short-circuit the sequential order gives, so a later effect can now happen although an earlier call failed. **Change:** say "may reduce", and make "no call depends on another's success" a precondition, not only data independence. A code revert restores the code, not effects already issued.

**Ch-2: C-3 step 2 (F-11), rejection is missing from the success measure.** "Reject when a limit is hit" can make a completed-work p99 pass by not completing work. **Change:** any trial of this option also needs a completion or rejection criterion; M's G2 "no dropped work" has one, and under it shedding is a failed trial, not a fix. See L-9.

**Ch-3: C-3 step 3 (F-11).** The same-transaction outbox assumes each request has a business change in that database and that the deferred effect may follow its commit; neither is in task.md. "Drain, then restore the direct call" also has no exit when the callee is down or items are dead-lettered. **Change:** label both assumptions, and require a disposition for undrained items before rollback counts as complete.

**Ch-4: C-2 effects (F-03).** "Ideally the callee" is the right owner, but a request-derived key is stable only if the request has an identity that survives caller retries, which is unstated; where a callee cannot deduplicate, no owner of ours can close the crash window between effect and record. **Change:** G3 must say what happens for a non-deduplicating callee (reconcile, accept by a named decision-maker, or do not defer that call).

**Ch-5: F-10 (materiality).** The arithmetic holds (48,000 / 10,368,000 is about 0.46%), assuming one such burst a day. Under a day-long window F-01's 797 req/s bound does not apply at all, and a queue could then legitimately absorb the burst. **Change:** make the window and burst frequency an explicit first decision ahead of F-01; this is the strongest open case in favour of a queue (not of event sourcing).

**Ch-6: M-1 priority (F-01).** Keep P1, not P0. The bound depends on an unconfirmed window and completion definition, so it is not an established blocker; the gate holds adoption. F-01 also shows that a queue gives no relief, not that it creates the capacity need: a synchronous stage below the arrival rate fails too.

## Concessions
C-1 matches my L-1, including the 797 figure; the 700 req/s example (6,000 queued, about 8.6 s) checks by hand. Same model, so this is not independent confirmation beyond the arithmetic. I accept C-4, C-5, C-6 and C-8 as stated.

## Registry check of my findings
- F-01 to F-07 and F-09 keep my meaning.
- F-03: one qualifier was lost. The current synchronous path already has ambiguous-retry duplicates (Inferred), so the baseline is not effect-safe by default; queues and replay add paths. Please restore it.
- F-04: my point that dual writing adds writer load and creates competing state owners is not in the mechanism text; it should stay attached (link to F-02).
- F-11: my L-8 proposed only concurrent calls. The outbox-plus-queue step comes from others, though my 1A gates allowed evaluating one queue for one permitted call. Also, C-3 describes an outbox row and one worker, not necessarily a separate queue; the registry wording should not imply a broker.

## New finding
- **L-9 (suggest P1; gate):** task.md gives a latency budget but no completion, rejection or loss target. A p99 over completed work can pass while work is shed, stuck or dead-lettered, so no option can be accepted on latency alone. Any gate needs accounting by request identity: accepted, completed, rejected, outstanding, with a deadline for outstanding. Basis: Observed (absence); consequence Inferred. Confidence High.

## Principle check on the changes above
Ch-2 and L-9 add an acceptance criterion, not a runtime mechanism. First Principles: it states the invariant that accepted work must finish. SRP: one owner of request outcome should report it; who that is remains unnamed. DRY: define it once for every option tested.
