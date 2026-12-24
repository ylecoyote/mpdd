# `orders.currency` rollout: recommendation

## Recommendation
**Take B's staged direction, but not B as written. Do not run A.** Nothing should touch production until the checks below pass. The main tradeoff: B takes about two weeks or more, depends on another team, and Finance has to wait for trustworthy data.

## Why not A
- **It records wrong data.** Every existing row becomes `USD`, including the roughly 3% in another currency (about 12 million rows if that share applies to the whole table). Finance would read these at once.
- **It keeps recording wrong data.** Old application versions and the batch job, if they omit the column, get `USD` silently, pilot orders included.
- **The downtime budget does not cover it.** About 31 minutes remain this month. A full 30-minute window leaves about 1 minute for an overrun, the deploy or any later incident. This assumes announced maintenance counts against the target, which must be confirmed.
- **The duration is unknown.** The statement may be quick or may outlast the window, and its locking and replica effects are unmeasured.
- **Rollback is unsafe as described.** Dropping the column breaks the new application version unless that is reverted first. It also discards currency values written since the change, and the cost of the drop is unmeasured.

## What B gets wrong
- **Finance sees NULLs and partial data** from the moment the column exists.
- **NOT NULL can break writers.** Old application instances and the batch job do not supply `currency`. With no default, their inserts would fail once the constraint is on.
- **The backfill has no rule** for two key spellings, a missing key, conflicting keys or malformed values.
- **"Revert any stage" is not independent.** Reverting the writing code while NOT NULL is in place breaks inserts, so the constraint has to come off first.
- **Adding NOT NULL may itself be heavy** on 400 million rows. That is unmeasured too.

## Revised plan
Each step has an exit condition. The two-week estimate is not a deadline.

1. **Agree with Finance** that `orders.currency` is not authoritative until step 7. Until then they keep their current source. If possible, block their access to the column, because an agreement alone does not stop an existing query.
2. **Add the column nullable, with no default.** NULL then means "not yet known". Exit: present on the primary and both replicas.
3. **Deploy the application writing `currency` explicitly.** It reads both key spellings from one shared function and tolerates NULL on reads. Exit: the rolling deploy is complete and no old instances remain.
4. **Get the batch job changed** to supply the correct currency. The owning team needs a date now, as this is likely to set the schedule. Exit: at least one real nightly run verified with no NULLs.
5. **Backfill in batches**, starting after step 3. Make it resumable and safe to rerun, only filling rows that are still NULL. Throttle well below the 30-second alarm (for example, pause at 10 seconds) and stop on rising write latency or errors. Rows that cannot be classified stay NULL and go on an exception list. They are never guessed.
6. **Reconcile.** There should be zero NULLs, including newly arriving rows, and counts by currency should match an independent count from `metadata`. Also check for rows whose `metadata` disagrees with `currency`, which could arise if old instances edit orders during the deploy overlap.
7. **Release the column to Finance**, with their sign-off on the totals.
8. **Add NOT NULL** using a method tested in the rehearsal. Do not leave a `USD` default, so that a writer that omits currency fails visibly instead of being mislabelled.

**Rollback:** before step 8, stop the backfill or revert the application and leave the nullable column in place. After step 8, remove NOT NULL first, then revert writers. Dropping the column should not be part of an emergency rollback. If writers are reverted after step 7, tell Finance that the column is no longer authoritative.

## What must be known or checked first

**Before adding the column**
- Engine and exact version.
- On a production-sized copy with simulated concurrent writes: duration, lock type, blocked-write time and replica lag for adding the column. Include waiting behind long-running transactions, and set a lock timeout and abort rule if the engine supports them.
- Whether any code breaks when a column is added, such as inserts without a column list, `SELECT *` consumers, replication or export pipelines.
- A full list of writers and updaters of `orders`, not just the application and the known batch job.

**Before the backfill**
- The two exact key spellings, and the values actually stored under them.
- Whether a missing key really means `USD`. This decides how about 97% of rows are filled, so it needs a business owner's confirmation and a data check.
- What to do when the keys conflict, a value is invalid, or a known pilot order has no key.
- Whether updates fire triggers, change `updated_at` or feed downstream systems.
- A rehearsal of batch size, total run time, lag and storage or log growth.

**Before enforcing NOT NULL**
- Duration and locking of the chosen enforcement method, measured on the copy.
- Every writer confirmed to be supplying the column, including through a rollback to the previous application version.
- If it would cause downtime, the measured figure fits what is left of that month's budget with margin.

## Decision gate
If the rehearsal shows that adding a nullable column blocks writes noticeably, stop and choose a different migration method for that engine before continuing. A fast result would not rescue A, because its wrong `USD` values do not depend on speed.

*This is a review of the supplied facts only. Nothing was executed, and no engine behaviour has been verified.*
