# Adding `currency` to `orders`: which rollout to take

## Part 1: Decision brief

### Recommendation

Take Proposal B, but not as written. Do not run Proposal A. Add the column only after all writers are known, the other team has been asked to change its batch job, and Finance has agreed not to read the column until the data has been checked.

### Why

1. **A records wrong currencies.** Its default labels every existing row USD, including the pilot orders (about 3% of orders; about 12 million rows if that share holds across the table). It has no step that reads `metadata`. Later inserts that send no currency also get USD. The values look valid, so no constraint will catch them, and dropping the column does not recall reports Finance has already produced.
2. **B misses a writer.** "Deploy code that writes it" does not cover the other team's nightly job. By inference, adding NOT NULL would then fail, or would succeed and reject the next night's inserts.
3. **Both show Finance bad data.** Finance reads the column as soon as it exists: false values under A, empty or partial ones under B.
4. **Nobody knows what the schema changes will lock or how long they take.** A needs a 30-minute window when about 31 minutes of this month's downtime budget remain. It is not stated whether announced maintenance counts against that budget. Staging alone does not make B non-blocking.

### What to do

Nothing below has been run or tested. Actions 1 to 9 each block the step named in them.

1. **Do first: list every path that inserts, updates or reads all columns of `orders`**, including the batch job's SQL. Name the database engine and version. For each path, record an owner and how it behaves before, during and after the column is added, including reads from replicas. Find out whether an order's currency can change after creation. No column is added until this is done.
2. **Get a named Finance owner to agree not to read the column until action 9 passes.** If Finance's read cannot be held back, stop and redesign how the column is published before adding it.
3. **Ask the batch job's owner to send currency explicitly.** If they cannot commit, stop before NOT NULL and before Finance reads. A database trigger is only a temporary fallback, with strict conditions given in the record.
4. **Have a named business owner approve the currency rules.** First profile `metadata` without changing it: both key spellings, disagreements, missing, blank and malformed values, and pilot orders with no key. Confirm that non-pilot orders really are USD, whether the pilot uses only one currency, and which codes are allowed. Unmatched values stay empty and listed; they never default to USD. Look for a list of pilot orders that does not depend on the `metadata` key. No backfill before this.
5. **Rehearse on a production-sized copy with both replicas**, with concurrent writes and, separately, with a long-running transaction as well. Cover the column add, backfill, adding and removing NOT NULL, and the column drop. Set a lock timeout, an abort rule and a named operator for each schema step. Replica lag must stay below the 30-second alarm. A step that fails is held.
6. **Before the production backfill, test the failure cases:** a live write during a batch, a killed and resumed backfill, an old version changing `metadata`, and a rollback followed by redeploy. Also check that log, storage and backup space fit the measured growth.
7. **Decide the downtime allowance.** Count blocked or failed requests in the rehearsal and set a ceiling below the minutes remaining on the day. Otherwise reschedule or change method.
8. **Then roll out.** Add the column as nullable with no default. Deploy all writers, including the batch job, and keep writing `metadata` for now. Backfill only empty values, in resumable batches that slow or pause on replica lag. Run schema steps outside the batch job and long reports.
9. **Check, constrain, then release.** Old application instances must be gone, and the batch job must have run, inserted rows and had its currency logic reviewed. Compare by order ID: no empty values, no unexplained mismatches, only allowed codes. Then add NOT NULL, watch one real batch run that inserts rows, compare again, and only then let Finance read.

**Rolling back:** undo in reverse order. For a planned rollback, Finance stops reading, then NOT NULL is removed, then writers are reverted. Never drop the column while any code still refers to it. If inserts are failing because a writer was missed, remove NOT NULL at once and tell Finance to stop in parallel. Do not add a default. Name who is paged if this happens overnight.

One lower-priority item does not block: ask Finance whether earlier reports already counted pilot amounts as USD.

### What would change this

- **Finance cannot hold back its read:** B as amended is not enough. Publishing through a separate column would have to be designed, at the cost of a rename or second backfill.
- **The batch job cannot be changed:** the rollout cannot finish unless a safe temporary bridge can be built, which is not known.
- **No independent pilot list exists:** completeness of the currency data cannot be shown. A named owner must decide whether to proceed.
- **Rehearsal shows a step cannot stay within the limits:** that step needs another method or a longer schedule. B's two-week estimate is itself untested.
- A fast column add would not rescue A, because its values would still be wrong.

### How far to trust it

This rests on reading the task statement only. No code, batch SQL, schema or data was seen, and nothing was run. Three separate reviewers agreed on rejecting A and amending B, but agreement is not testing, and they may share the same model blind spots. The case against A's default follows directly from the stated facts; lock times, lag, duration and whether the fixes work are all unknown. A few details of the rollback and checks above were added when the results were combined and were not put back to the reviewers.

The supporting record follows.

---
