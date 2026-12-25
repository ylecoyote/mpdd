# Moebot, Iteration 1A (independent analysis)

**Recommendation: HOLD.** Do not run the 15 December load as written. Do not drop: the unbilled usage is real and the terms leave time to fix the plan.
Scope: focused review of task.md only. Nothing executed. Arithmetic is from the supplied facts. Support: Requirements-Reviewed; all remedies and checks are Proposed and unverified.

## Expanded findings

**moebot-1: the load writes a second copy of 750,000 already-invoiced events, and step 3 bills them.** (P0, confidence High; Observed inputs, Inferred consequence)
- Anchor: step 1; fact "duplicate check ... previous 30 days"; fact 910,000 reached the table on the usage day, 10,000 per day; step 2 counts every event.
- Failure: on 15 December the check reaches back to 15 November. Usage days 1 Sep to 14 Nov (30 + 31 + 14 = 75 days) fall outside it, so 75 x 10,000 = 750,000 repeats load again. Only 16 days (15 to 30 Nov), 160,000, are dropped.
- Money: correct extra billing 1,490,000 x $0.02 = $29,800. As written (1,490,000 + 750,000) x $0.02 = $44,800. Overcharge $15,000 (about 50% above correct): September $6,000, October $6,200, 1-14 November $2,800.
- Blast radius: up to the 60 customers who own the repeats (average $250 each; the per-customer split is not given), invoices sent to customers on 17 December, and a usage table with duplicate IDs that any other reader of it would also count (that other readers exist is Assumed).
- Boundary: if the load day counts as one of the 30, the figure is 760,000 and $15,200. Conclusion unchanged.

**moebot-2: the rehearsal could not have failed, so it is no evidence for the load.** (P1, confidence High; Observed/Inferred)
- Anchor: fact "5 December ... events for 25 November ... all dropped".
- Failure: 25 November was 10 days old on the rehearsal date and is 20 days old on 15 December, inside the window both times. Any date before 15 November would have shown the defect on the real load date. Even 5-14 November would pass on 5 December and fail on 15 December.
- Blast radius: the team goes into the run believing totals are proven.

**moebot-3: nothing between the job and the invoices can catch a wrong total.** (P1, confidence High on the absence in the plan text; Inferred consequence)
- Anchor: steps 2 and 3, one day apart, no reconciliation or approval step; step 2 derives the amount only from the table that step 1 just changed.
- Failure: a wrong load flows straight to customer invoices. Undoing it then means credits or reissued invoices plus removing rows from the table.
- Blast radius: all 140 invoices.

## Compact findings

- **moebot-4** (P1, High, Inferred): slipping the date without changing the dedupe makes it worse. Each day of delay after 15 December moves one more usage day (10,000 events, $200) out of the window, until from about 30-31 December all 910,000 repeat ($18,200 overcharge). "Hold" must not mean "run the same thing next week".
- **moebot-5** (P2, Medium, Assumed): the plan names no way to back out the load. Record a load batch marker or the list of inserted IDs so that exactly those rows can be removed. A blind delete by ID would also remove the originals.
- Checked, no finding: the four-hour load against a two-day (48 h) queue leaves 44 h of margin. The 910,000 + 1,490,000 = 2,400,000 counts are consistent. Late billing is allowed for 180 days; for 1 September usage that runs to about the end of February (27 or 28 February, depending on leap year), so a hold of days does not forfeit revenue.

## What would change it to RUN

1. Before loading, remove from the file every ID that is already in the usage table, searching the whole table (at least back to 1 September), not the last 30 days. Expected: 910,000 removed, 1,490,000 loaded. Any other count stops the run.
   - Principle check: a one-off filter for this load is owned by the loader of this file and changes no standing rule. Widening the 30-day window for all traffic changes a shared rule with unknown cost and is not needed here. Removing duplicates afterwards is recovery, not prevention.
2. Rehearse on a fresh copy with the whole file (or at least days on both sides of 15 November), with the check evaluated as of the real load date. A rehearsal run on a different date does not reproduce the window.
3. Before step 3, gate on: each of the 2,400,000 IDs in the table exactly once; total difference exactly $29,800; each customer-by-month difference equal to the count of that customer's never-arrived IDs x $0.02, computed from the file and the pre-load table, not from the post-load table. Zero mismatches allowed. Up to 140 x 3 = 420 cells.
4. Move 16 and 17 December as needed to fit this; the billing deadline permits it.

## What would change it to DROP

Only a business or contractual fact not supplied: the late usage may not be billed (terms, waiver, or the 180-day window already gone). None is in the text.

## What would overturn moebot-1

Evidence that the live check actually compares against all history, or that the job counts distinct IDs. Both contradict the plan text as supplied ("previous 30 days", "counts every event"), so they would need to be shown by a test with a pre-15-November date.
