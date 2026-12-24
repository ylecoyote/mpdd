# `orders.currency` rollout: decision report

# Part 1: Decision brief

## Recommendation

Take the staged approach (B), but not as written, and do not run A. Before Finance relies on the column or it is made NOT NULL, the team must show that every writer sets the right currency and that the historic values have been checked.

## Why

1. **A would record wrong currencies as fact.** It gives existing rows `USD`, including pilot orders paid in another currency, and it contains no step to correct them. Finance reads the column at once. A wrong `USD` cannot be told from a true one by looking at the column. Old application instances, and the other team's nightly job, would also get `USD` without any error if they do not set the column. This rests on the proposal text and the supplied facts, and no timing test would remove it.
2. **B as written misses writers.** It changes "code", but the nightly job uses its own SQL, and old and new application versions overlap for about 20 minutes. Assuming there is no default, these writers leave NULLs. The NOT NULL step then fails, or their inserts are rejected afterwards. We have not seen the job's SQL.
3. **Finance could read incomplete or unverified data.** During B the column is empty or partly filled, possibly for the whole two weeks. Checking it against the same `metadata` rule used to fill it proves only that the copy matches, not that it is right.
4. **Nothing is known about blocking or duration, for either proposal.** About 31 minutes of this month's downtime allowance remain (43 minus 12). A 30-minute window would leave about 1 minute, if announced maintenance counts. Staging alone does not make B's schema steps non-blocking.

## What to do

In order. "Blocks" says what each action holds up.

1. **First action. Profile the existing data and find an independent record of pilot orders.** Read only. Count rows with each of the two key spellings, both, conflicting values, invalid values, and no key. Find a source outside `metadata` that says which orders are pilot orders and, ideally, what was actually charged. It is not known that one exists. *Blocks the backfill and Finance's use.*
2. **Agree the rules.** A named owner in Finance or product decides what each class of row means, including whether all non-pilot orders are USD and whether the pilot uses one currency. Write this as one mapping with shared test cases, for historic rows. New orders should take their currency from whatever actually determines the transaction; confirm that such a source exists. Never treat "no key" as USD unless pilot membership is independently established. Unresolved rows stay empty. *Blocks writing and backfilling.*
3. **List every writer to `orders`.** Use evidence from the database as well as code repositories. For each, record where its currency value comes from, so a hardcoded `USD` does not pass. Get a committed change date from the nightly job's owner, and ask about its run time and whether it can be safely re-run. *Blocks NOT NULL; the schedule question blocks any schema change.*
4. **Tell Finance now.** They should not read the column until step 9. Name what they use in the meantime, or say that per-currency reporting is unavailable until then. No interim source is stated in the request. *Blocks release to Finance.*
5. **Rehearse on a production-sized copy**, with replicas and replayed write load: add the nullable column, a backfill slice, add NOT NULL, remove it, and drop the column. Include the nightly job's inserts running during the schema steps. Measure write blocking, duration, replica lag, and disk and log growth. Name the engine and version first. Set the blocking limit beforehand, well inside the remaining allowance; replica lag must stay under the 30-second alarm. Set an abort point and an owner for each production step. *Blocks any production change.*
6. **Add the column as nullable with no default.** Adding a `USD` default "to keep old writers working" brings back A's defect.
7. **Deploy all writers**, both application code paths and the nightly job. New readers must tolerate empty values. Keep writing `metadata` during the transition. Wait for the rolling deploy to finish. From then on, do not roll the application back to a version that does not write the column.
8. **Backfill** in small, resumable batches that fill only empty rows, pause on replica lag well below 30 seconds, and can be re-run for stragglers. Let the measured rate set the dates; "two weeks" is an estimate.
9. **Check, then release to Finance.** Compare stored values with the mapping and, separately, with the independent record (totals or a sample). If no independent record exists, Finance must accept that risk explicitly before using the column.
10. **Add NOT NULL last**, only after every listed writer is changed, no empty rows remain, and at least one confirmed run of the nightly job has passed. If any row is unresolved, do not add it yet.

**Rollback.** Write it down per stage before starting. Once new code is writing the column, stop and keep the data; do not drop the column, and do not revert past the writing version. If an older version is unavoidable after NOT NULL, remove the constraint first, or every insert from that version is likely to fail. Rehearse that as a last resort.

## What would change this

- **A rehearsal showing A's statement is fast and non-blocking** removes only the downtime objection. The wrong-currency objection stays.
- **Proof that every existing order really is USD and every writer can only create USD orders** would remove the case against A's default. This contradicts the supplied facts.
- **A rehearsal showing B's schema steps block writes too long** would not revive A. The team would need a different method for that engine.
- **No way to identify pilot orders independently:** the direction holds, but the column cannot be certified correct, NOT NULL may have to wait, and Finance must decide whether to accept it.

## How far to trust it

Only the request text was read. Nothing was run, and no schema, code, job SQL, data or engine documentation was examined. The rejection of A follows from the supplied facts and is the firmest part. Claims about locking, replica lag and failures of specific writers are inferred or unknown, and every proposed fix and check is untested. Three separate reviewers reached the same direction; their independence is limited and agreement is not proof. Two of them would have ranked the writer gap or A's downtime risk as immediate blockers in their own right. Here those are held by the checks above, which does not change the advice. Two late points, the hardcoded-`USD` risk and the nightly job colliding with a schema change, were not reviewed by the others.

A few lower-priority items (values changing after backfill, and other readers or writers breaking on a new column) are in the review record below, with the supporting detail.

---
