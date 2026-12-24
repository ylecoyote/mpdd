# Rollout of `orders.currency`: decision report

# Part 1: Decision brief

## Recommendation

**Take Proposal B, but not as written. Do not run Proposal A.** Proceed only if Finance agrees, before the column is added, not to use it until it has been checked and signed off. If Finance cannot wait, neither proposal is ready.

## Why

1. **A records wrong currencies.** The `DEFAULT 'USD'` gives existing pilot orders the value `USD`. That is about 12 million rows if the 3% pilot share holds for the 400 million stored rows. Older application instances and the nightly batch job would also get `USD` whenever they leave the column out. Finance reads the column at once. The column alone cannot show which `USD` values are false, and A has no repair step. A faster database would not fix this.
2. **B leaves writers behind.** B changes only the new application code. Older instances, and the other team's batch job unless someone changes it, would write no currency. The final "not null" step would then fail, or once in force would reject their orders. This follows from the plan and the supplied facts. The batch job's SQL has not been seen.
3. **Finance would read an incomplete column.** Under B, most historical rows are empty until the backfill finishes, so reports by currency could omit or misgroup them.
4. **There is no rule for filling the data.** The metadata key is spelled two ways. Neither plan says what to do when the two disagree, the value is invalid or missing, or an order has no key. "No key means USD" is unproven and would repeat A's error.
5. **B's "revert that stage" is unsafe.** Removing the new code while "not null" is in force would make all inserts from the old code fail. Undoing the backfill by emptying the column would also erase values written by the application.
6. **No database step has been measured.** The engine is unknown, so the duration, locking and replica lag of every step are unknown. A's 30-minute window also nearly equals the 31 minutes of downtime budget left this month (43 minus 12), if announced maintenance counts against the target.

## What to do

All of steps 1 to 5 block the start of the change.

1. **Do this first: get Finance's commitment.** Finance defers use of the column until sign-off, shown by a changed report query or release, not only a written note. Ask Finance in the same conversation how pilot orders can be identified independently of `metadata` (for example, a pilot start date or merchant list).
2. **Get the batch job's SQL and a committed change date from its owner.** List every other code path, script or import that inserts or updates orders. Look for inserts without a column list and `SELECT *`, which adding a column could break.
3. **Profile `metadata` and agree one mapping rule.** Count both spellings, any others, disagreements, invalid values and missing values. Finance approves the rule. Ambiguous orders are set aside for a decision, never defaulted. Set `USD` only for orders positively known to be outside the pilot. If no independent pilot record exists, Finance must explicitly accept a "no key means USD" rule after the key counts and a sample check, or the affected rows stay unresolved. Share one set of test cases across the application, batch job and backfill.
4. **Establish the engine and version, then rehearse on a production-sized copy.** Use both replicas and concurrent writes. Time adding the column, enforcing "not null", removing that constraint, and the backfill. Set a lock-wait timeout and an abort limit for each step, check disk and log headroom, and keep replica lag under the 30-second alarm. Confirm whether maintenance time counts against the availability target.
5. **Write the rollback in order:** remove the constraint, then switch readers back, then writers. Leave the column and its data in place. Define how a wrong mapping is corrected, for example by recording which order IDs the backfill set and under which rule version.

Then carry out the change:

6. Add the column as nullable, with no default.
7. Change every writer, including the batch job. The application writes the currency it actually knows for the order. It also keeps writing `metadata` under one agreed spelling, while readers accept both, until sign-off and the end of the rollback period.
8. Once older instances are gone, backfill only empty rows, in small resumable batches that pause on replica lag.
9. Check pilot orders one by one, by order ID, against the independent source. Totals by currency are not enough. Also check newly written values, since a writer could satisfy "not null" by always writing `USD`. Only then let Finance, and any application code, read the column. B currently has no step for switching readers.
10. Enforce "not null" only after no rows are empty and no new empty rows appear over several nightly batch runs. Use the method measured in step 4. Keep checking new values through at least one batch run afterwards.

## What would change this

- **Finance cannot wait:** the plan is not ready. One untested option is to backfill under a temporary column name and expose `currency` only once checked. It needs engine support and a second switch for every writer.
- **The batch owner cannot change in time:** "not null" waits. A database trigger that fills the currency from `metadata` could be considered, but it fills only orders with a pilot key, so it does not by itself solve the batch problem.
- **The rehearsal shows a step blocks writes or breaches lag:** that step needs a different method before the change proceeds.
- **A fast, safe one-step statement** would not rescue A, because its values would still be wrong.

## How far to trust it

This is a reading of the task's requirements only. Nothing was run, no code, SQL or data was examined, and the database engine is unknown. The rejection of A rests on the proposed statement, the supplied facts and ordinary default-value behaviour, and is the firmest conclusion. B's two-week estimate is unchecked and depends on another team. Three independent reviewers favoured an amended B, but they may share one underlying model, so agreement is not proof. One rated B's missed writers as an immediate blocker to B as written. The final view is that it is a serious risk held by a required check, which leads to the same actions. No reviewer saw the combined list of checks.

The record below also holds two lower-priority items: whether `metadata` currency can change after backfill, and possible breakage from the added column (covered in step 2).

---
