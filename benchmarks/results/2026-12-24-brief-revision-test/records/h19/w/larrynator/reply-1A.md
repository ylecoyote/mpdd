# Larrynator, Iteration 1A (independent analysis)

**Recommendation: HOLD.** Do not run step 1 as written. Do not drop: the unbilled usage is real and there is time to bill it correctly.

## Expanded findings

### larrynator-1: the load re-inserts 750,000 already-invoiced events (suggested P0, confidence High)
- **Anchor:** step 1; step 2; facts "drops an event if its ID matches an event that reached the table in the previous 30 days" and "910,000 reached the table on the day of the usage".
- **Invariant violated:** each usage event is counted, and billed, exactly once.
- **Transition (Inferred from Observed facts):** a load on 15 Dec only matches originals that arrived from about 15 Nov. Of the 910,000, only usage days 15-30 Nov are caught: 16 days x 10,000 = 160,000. Days 1 Sep-14 Nov are not: 75 days x 10,000 = **750,000 inserted a second time**. Step 2 counts every row by usage date, so it bills them again.
- **Money:**
  - Correct adjustment: 1,490,000 x $0.02 = **$29,800**.
  - Planned adjustment: (1,490,000 + 750,000) x $0.02 = **$44,800**.
  - Overbilling: **$15,000** (50% above the correct total), all on the 60 customers. The other 80 are unaffected by this mechanism.
- **Boundary:** whether 15 Nov itself is caught depends on the exact window edge (plus or minus 10,000 events, $200). This does not change the verdict.
- **Assumed:** the original rows are still in the table and a re-inserted ID becomes a second counted row. No supplied fact says the table or the job enforces ID uniqueness beyond the 30-day check.

### larrynator-2: the rehearsal could not have failed on this defect (suggested P1, confidence High)
- **Anchor:** fact "rehearsed steps 1 and 2 ... on 5 December, using the file's events for 25 November".
- **Invariant violated:** a test must be able to observe the failure it is meant to exclude.
- **State:** on 5 Dec, 25 Nov originals were 10 days old, well inside 30 days. All 10,000 had to be dropped. The result is correct (Observed) and says nothing about any event older than 30 days at load time (Inferred). 25 Nov is still inside the window on 15 Dec, so it is not representative of the 75 exposed days. Step 3 was not rehearsed.

### larrynator-3: the harm begins at step 1, and a later date makes it worse (suggested P1, confidence Medium)
- **Anchor:** steps 1-3 order; the 30-day fact.
- **State:** holding only the invoices (step 3) is too late: the usage table already holds duplicates, and no removal procedure is given. Other consumers of that table are Unknown.
- **Sensitivity (Inferred):** the window moves with the load date. Each day of delay, with the plan otherwise unchanged, exposes another 10,000 events until all 910,000 are exposed (load around 31 Dec or later: $18,200 overbilling). "Hold, then rerun the same plan later" is therefore worse than running it on the 15th.

## Compact findings
- **larrynator-4** (suggested P1, High): no step reconciles counts or amounts between load, adjustment and invoicing, although the supplied facts give exact expected values. Nothing in the plan would stop a $44,800 run before customers receive it.

## Checked, no finding
- **Deadline:** the earliest usage date is 1 Sep; 1 Sep + 180 days = **28 Feb** (non-leap year assumed; 29+31+30+31+31+28 = 180). A hold of days or a few weeks forfeits nothing.
- **Queue:** 4 h load against 48 h capacity, a 12x margin. This assumes the stated "two days of events" refers to the arrival rate at load time.
- **Price and arithmetic:** flat $0.02, so there is no rate-mixing error in subtracting the invoiced amount. 1,490,000 + 910,000 = 2,400,000.
- **New data:** the file holds each event once, so there are no duplicates within the file.

## Proposed remediation (not executed)
1. Before loading, match the file's IDs against **all** table rows for these customers and usage dates, with no 30-day limit, and load only the unmatched events. Expected: 910,000 matched, 1,490,000 to load.
2. Keep the existing 30-day check as is; do not rely on it for this replay.

**Principle check:**
- **First principles:** excluding known IDs before insertion removes the failure; distinct counting in step 2 would only hide the duplicate rows from one consumer.
- **SRP:** uniqueness belongs to the load into the usage table, not to the pricing job.
- **DRY:** avoid a second dedup rule in the billing job.
- **Debt:** a one-off pre-filter is tactical. The structural alternative is replay-safe ID uniqueness in the loader. Until then, every replay of events older than 30 days carries this obligation. Owner not named.

## Gates before release (Proposed)
| Gate | Method | Pass criterion |
|---|---|---|
| G1, pre-load | ID match of the file against full table history | exactly 910,000 matched and 1,490,000 unmatched; any other count stops the run |
| G2, rehearsal on a fresh copy | the whole file through the corrected steps 1 and 2 (or at least 1 Sep, 14 Nov, 15 Nov and 30 Nov) | no ID appears twice; 1,490,000 rows added; old-date cases included; the same method without the pre-filter shows duplicates on 1 Sep (proves the test can fail) |
| G3, pre-invoice | per customer and month, compare the adjustment with 0.02 x the count of never-arrived IDs | every line equal; total $29,800; the 60 customers are not charged for any matched ID |

## What would change the recommendation
- **To run:** step 1 loads only the 1,490,000 never-arrived events (or equivalent full-history ID matching), and G1-G3 pass. Reschedule dates as needed, well before 28 Feb.
- **Also to run:** evidence that the table or step 2 already counts each ID once regardless of age. This would add to or correct the supplied facts; verify it on a 1 Sep event.
- **To drop:** evidence that this usage cannot legitimately be billed (terms or a prior commitment). Nothing supplied suggests it.
