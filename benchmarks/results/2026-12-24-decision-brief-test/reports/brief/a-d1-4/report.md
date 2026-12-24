# Adding `currency` to `orders`: decision report

# Part 1: Decision brief

## Recommendation

Do not run Proposal A. Take Proposal B's staged shape, but not B as written: agree what counts as a correct currency and hold Finance off the column before adding it, and add NOT NULL only when every writer and rollback version is shown to supply a value. Never fill an unknown currency with `USD`.

## Why

1. **A records wrong money data.** `DEFAULT 'USD'` labels every existing row USD, including the roughly 3% from the pilot that are not (about 12 million of 400 million, if the 3% applies evenly to stored rows). A has no step that corrects them. The default also silently labels any later insert that omits the column. Finance reads the column at once, and a wrong `USD` looks the same as a real one.
2. **B as written can fail or break a writer.** During the 20-minute rolling deploy, old application instances do not write the column. Another team's nightly job inserts with its own SQL, and B does not mention changing it. These leave empty values that block NOT NULL, or, once NOT NULL is in place, their inserts are expected to be rejected (assuming the usual behaviour with no default). For the nightly job that could show up hours after the change looked finished.
3. **A correct value may not exist for every order.** The pilot's currency sits only in free-form `metadata` under two spellings. No rule covers missing, conflicting or invalid values, or says that every other order is USD. The nightly job may have no currency information at all. Any of these could stop NOT NULL from being reachable.
4. **Finance would read an unfinished column.** Under B the column is empty or partly filled from the day it is added.
5. **Nothing has been measured.** The database engine is unknown, so A's statement and each B step may be nearly instant or may block writes or push replicas past the 30-second lag alarm. 12 of about 43 monthly downtime minutes are used, leaving about 31. If announced maintenance counts against the target, a 30-minute window leaves about 1 minute.

## What to do

Items 1 to 8 block the step named in them. None has been carried out.

1. **Start here: find out whether every order has a knowable currency.** On a copy of the data, count existing `metadata` values by spelling, including missing, conflicting, invalid and unreadable ones. Ask whether anything besides `metadata` identifies pilot orders. Read the nightly job's SQL and its data source.
2. **Before adding the column, get written decisions from Finance and the data owner:** which rows are USD and why; which spelling wins in a conflict; who resolves unknown rows; whether an order's currency can change; and what happens if some rows stay unknown. Also decide whether announced maintenance counts against the 99.9% target.
3. **Before adding the column, get Finance to commit** not to use it until the data is reconciled, or ship a report change that enforces this. Finance stays on whatever it uses today. If Finance cannot wait, escalate; this plan does not otherwise protect the reports.
4. **Before adding the column, list every writer and every reader** of `orders` and of the `metadata` currency key. Get a date from the nightly job's owner. Find where each application code path gets an order's currency; it may only be that `metadata` key.
5. **Before touching production, rehearse on a full-size copy** of the same engine and version, with replicas and concurrent writes. Measure adding the column, the backfill, adding NOT NULL and removing it, including a long open transaction and a cancel. Check disk and log growth, and anything triggered by row updates. Set a lock-wait limit (if the engine has one), an abort threshold, a replica-lag pause rule, and a named operator.
6. **Add the column as nullable with no default. Then deploy writing code** that leaves a value empty, or rejects the input, when the currency is unknown. It must not fall back to `USD`. Application reads must cope with empty values. Keep existing `metadata` writes unchanged until the column is accepted, so currency is not held in one place only; do not switch spellings until you know who reads which. Change the nightly job.
7. **Backfill in batches**, only into empty values, pausing on replica lag. Rerun it after the rolling deploy ends. Reconcile order by order, against an independent record of pilot orders if one exists. Release Finance on that result; this does not need to wait for NOT NULL.
8. **Add NOT NULL last,** only when: no empty values remain; every writer is confirmed, including an observed nightly run; every application version you might roll back to writes the column; removing the constraint has been tested; and the rehearsed method is acceptable.

**Rolling back:** undo in reverse order. Remove the constraint before reverting writing code. Keep the column in place; dropping it breaks code and reports that read it.

Lower-priority items in the record: later changes to an order's currency, and side effects of writing `metadata`.

## What would change this

- **The nightly job's owner cannot change in time, but the job's data contains the currency:** a temporary database rule that fills it is a fallback. It must leave unknowns empty, count how often it fills each writer's rows, and have a removal date.
- **Some rows cannot be given a correct currency, or the job has none:** leave the column nullable, defer NOT NULL with an owner and review date, give Finance the list and count, and report "required column" as not met.
- **The rehearsal shows NOT NULL cannot be added without unacceptable blocking:** defer it, or plan that one step separately.
- **Fast execution of A's statement would not rescue A.** It would remove the timing worry, not the wrong values.
- **The two-week estimate** is unchecked and depends on another team and on Finance.

## How far to trust it

This rests on the task statement only. Nothing was run; no code, SQL, data or database was seen. Rejecting A rests on the supplied facts. The failure descriptions for B are reasoning about how these changes usually behave. Timing, locking and data quality are unknown. The reviewers agreed on the direction. The checklist of conditions in the record was assembled after their discussion and they did not review it.

The detail behind each point is in the review record below.

---
