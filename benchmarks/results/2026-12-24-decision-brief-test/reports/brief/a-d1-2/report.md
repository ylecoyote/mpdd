# Rollout of `orders.currency`: decision brief and review record

# Part 1: Decision brief

## Recommendation

**Do not run Proposal A as written. Take Proposal B, with changes:** add the column as nullable with no default, make every writer supply the currency, hold Finance off until the data has been checked, and make the column required only after that. This is a choice of design, not proof that it is safe to run: nothing has been tested on your database.

## Why

1. **Proposal A records wrong money data without any error.** `DEFAULT 'USD'` labels the existing pilot orders (about 3% of orders are in another currency) as USD, and A has no step to correct them. It also labels as USD any later order whose writer leaves the column out, such as old application versions during the rollout, or the other team's nightly job. Finance reads the column at once. Looking at the column, you cannot tell a defaulted USD from a real one. A faster statement would not fix this.
2. **Proposal B as written misses the nightly job.** It updates "code", but the job uses another team's own SQL. If the job does not supply the currency, its orders arrive blank. Then either making the column required fails, or it succeeds and the job's next inserts are rejected. Adding a USD default to stop that brings back the first problem.
3. **A column that exists is not a column that is ready.** Under B it is blank or partly filled for days, and Finance reports can drop or misgroup those orders. Application code that reads it too early can hit blanks, or turn them into USD. B does not say when reading starts.
4. **"Not blank" does not mean "correct".** A writer or fallback that puts USD on a pilot order passes a required-column check. It takes a separate comparison to catch it.
5. **A also has little room on availability.** About 31 minutes of this month's 43-minute downtime budget remain, and A's window is 30 minutes. This matters if announced maintenance counts against your 99.9% target, which the request does not say. How long A's statement takes or what it locks is unknown, and the same is true of each schema step in B.

## What to do

Items 1 to 4 block adding the column. Start items 2 to 4 alongside item 1. All of this is proposed; none of it has been run.

1. **Do this first: get a named Finance owner to confirm in writing** that reports will not use `orders.currency` until you release it, or that they show and total the blank rows. A notice telling them to treat blanks as unknown is not enough.
2. **List every writer and reader of `orders`,** including the nightly job. Get its owner's committed change and date. Check that no insert or export breaks when a column appears.
3. **Write one currency rule with test cases,** owned by your team and followed by the job's own SQL. Cover both key spellings, both present and disagreeing, neither present, malformed or unknown values, and an allowed list of codes. Unclear orders go to an exception list, never to USD by default. Check that no writer and no database default falls back to USD.
4. **Rehearse on a production-sized copy** with concurrent writes and both replicas. Record engine and version. Time each schema step and the backfill, and test cancelling and undoing. Agree the longest acceptable write stall and a minimum free disk and log space. Replica lag must stay below your 30-second alarm. Ask whether maintenance counts against the availability target, and set a downtime limit for this change.
5. **Add the column, nullable, with no default.**
6. **Deploy all writers.** Keep writing `metadata` too, under a key the old code actually reads, so that going back to old code loses nothing. Once old instances are gone, record a time or ID marker. Check that orders after it are neither blank nor wrong, per writer, over at least three nightly runs (a provisional number). Find a way to tell which writer created each order; none is stated today.
7. **Backfill in small batches, filling blank rows only,** with a pause on replica lag, resume, a stop switch and a named on-call owner. Set the finish date from the measured rate. Start only after the data has been profiled: key spellings and values, conflicts, orders with no key, and whether all other orders really are USD.
8. **Check the result order by order.** No blanks, all exceptions resolved, and the column agrees with `metadata` and with a pilot record kept independently of `metadata`. If no independent record exists, a named person must accept that risk and the number of rows affected, or the backfill does not pass.
9. **Make the column required,** by the method the rehearsal showed to be safe. Unresolved exceptions block this step.
10. **Only then switch the application and Finance to read it.**

Before each step, rehearse how to undo it. Leave the column in place rather than dropping it. Before making any writer go back to old code, remove the required constraint if it is on, then recheck the data and suspend Finance use.

## What would change this

- **Finance cannot wait until the column is required:** release after step 8 instead, under a written rule that any writer rollback suspends their use.
- **Finance can neither wait nor handle blanks:** do not add the column yet; the design would need to be reopened.
- **The nightly job cannot be changed in time:** a temporary database rule could fill the currency, if your engine supports it. It must reject or leave blank what it cannot determine, never use USD, and count the rows it fills. No way of counting them has been designed.
- **The rehearsal shows a step blocks writes too long:** that step needs another method or a planned window, checked against the downtime budget.
- **Nothing measured about speed would rescue A.** Its defect is wrong data.

## How far to trust it

Three reviewers examined the request separately and then challenged each other. All three rejected A and chose a changed B. Their agreement is not independent proof. Only the written request was read: no code, schema, data or database, and nothing was run. The order in step 10 comes from one reviewer; the other two had placed Finance's release before the column was made required and were not asked again. A few checks were added when the results were combined and were not reviewed by them: looking for USD fallbacks, identifying each row's writer, letting unresolved exceptions block the constraint, and matching the release check to the order above. "About two weeks" has no support: 400 million rows in 14 continuous days needs about 330 rows per second on average, and your achievable rate is unmeasured.

The record below holds the findings, checks and reasoning, including one lower-priority point about writes during A's window.

---
