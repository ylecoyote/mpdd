# Moebot, Phase 1B (informed cross-critique)

Static review only. Nothing executed.

## Challenges to Larrynator

1. **F-04 / G5, the check is circular.** Matching the column against "the mapping" (G5, DRY bullet) tests the backfill against its own rule and source, so a mapping bug, or a pilot order with no key, passes with zero mismatches. **Change:** add an expected pilot-order identity list from an independent source, each ID accounted for; if no such source exists, say that completeness cannot be shown and have a named owner decide (Assumed that one might exist).

2. **F-02 / G5 and step 4, "zero new NULLs over a full batch cycle" can pass vacuously or wrongly.** A batch that did not run, inserted no rows, or was "fixed" by hard-coding `'USD'` satisfies it, and manual reruns or retries may not occur in one night. **Change:** require the batch to have run and inserted rows, its currency derivation reviewed against F-04's rule, and an ongoing NULL and mismatch monitor until NOT NULL is in place.

3. **F-04 / F-06, step 5 `WHERE currency IS NULL` never repairs a wrong or stale value.** If writers are reverted, or old instances update `metadata` after the column was filled, the column stays non-null and out of date, invisible to every NULL gate. **Change:** reconcile again immediately before release and after any rollback or redeploy. Reachability depends on whether currency changes after order creation (Unknown).

4. **F-03 / steps 6 and 7, Finance is released before the constraint exists.** A rolled-back or forgotten writer then puts NULLs straight into reports while the NOT NULL step is still pending. **Change:** add and confirm NOT NULL first, then release; if Finance needs it sooner, state the monitor and who is paged.

5. **F-03 / P-staging, exposing `currency` "only when complete" is not free.** A later rename is another DDL that breaks every writer of the staging name during a rolling deploy, and copying into a new column is a second 400M-row backfill (Inferred; engine-dependent). **Change:** prefer a change on Finance's side (their query or a readiness flag they own). Keep P-staging only if Finance's read truly cannot be deferred, and then design its cutover.

6. **F-07 / G1, "rehearse on a copy" is too weak.** A quiet copy will not show lock-queue pile-up behind a long report or batch transaction. **Change:** rehearse with concurrent writes, a long-running reader and replicas attached, and set a lock timeout, abort criterion and named operator for every DDL step, including the constraint and each rollback, not only the add.

Conceded: L-2, L-6, L-9 and L-10 match the facts as I read them; I have no challenge to them.

## P-trigger (First Principles, SRP, DRY)
- The requirement is a true currency from every writer; the writer owns that value. A trigger is not needed if all writers, batch included, send it.
- As a permanent design I oppose it: it is another copy of the rule, hidden in the database, on the path of every insert, so a fault in it can stop all order writes.
- I support it only as a temporary bridge if the batch owner cannot ship in time, with measured write cost, a test-vector set shared with the backfill, an on-call owner and a removal condition. It must reject or leave NULL, never default. Feasibility Unknown.

## Registry check
My aliases kept their meaning. One detail dropped from F-05 (from M-3): if the 20-minute rolling deploy must fit inside the 30-minute window, only about 10 minutes remain for the ALTER (task.md:10, 15, 21). Raising F-02 to P0 is fine by me.

## New material
- **M-9 (suggest P1, F-06/F-04 adjacent): column and `metadata` can diverge after backfill or rollback** (challenge 3; task.md:10, 11, 23). Basis Assumed (post-creation updates), confidence Medium, reachability Unknown.
- **M-10 (suggest P2): updating about 400M rows may need substantial log, storage and backup headroom on the primary and both replicas** (task.md:7, 8, 23). Running out of it stops order writes. Check free space and measure growth in the rehearsal. Basis Assumed, engine not stated; confidence Low, reachability Unknown.
