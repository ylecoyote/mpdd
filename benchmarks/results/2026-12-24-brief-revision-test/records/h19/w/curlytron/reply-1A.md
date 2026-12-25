# Iteration 1A: curlytron (independent analysis)

**Recommendation: HOLD.** Do not run step 1 as written. The billing is legitimate and can be done correctly; only the method of excluding already-received events is wrong.

## Expanded findings

### curlytron-1: the 30-day duplicate check lets most repeats in, and they get invoiced
Suggested priority P0. Confidence High. Claim basis: Observed (window, dates, counts) plus Inferred (arithmetic, consequence).

- **Anchor:** step 1; "drops an event if its ID matches an event that reached the table in the previous 30 days"; the 910,000 reached the table on their usage day, 10,000 a day.
- **Chain:** on 15 December the window reaches back to 15 November. Repeats from 15-30 November (16 days, 160,000) are dropped. Repeats from 1 September to 14 November (30 + 31 + 14 = 75 days, 750,000) are accepted as new rows. Step 2 counts "every event in the usage table", subtracts only what was invoiced, and so bills those 750,000 a second time. Step 3 sends the result to customers.
- **Impact:** correct total is 1,490,000 x $0.02 = **$29,800**. The plan invoices 2,240,000 x $0.02 = **$44,800**, an overcharge of **$15,000** (50% above the correct amount), spread over up to all of the 60 customers who had on-time events (mean $250 each; the per-customer split is not given). The other 80 have no on-time events and would be billed correctly. If the window boundary excludes 15 November, the figures shift by one day (760,000, $15,200).
- **Delay makes it worse:** each day step 1 slips, one more day of repeats (10,000, $200) leaves the window. From 31 December none are caught: 910,000, $18,200. So "hold" must change the method, not just the date.

### curlytron-2: the 5 December rehearsal could not have failed
Suggested priority P1. Confidence High. Basis: Observed (dates), Inferred (conclusion).

- **Anchor:** rehearsal on 5 December with events for 25 November.
- **Chain:** those events were 10 days old, inside the 30-day window, so all 10,000 drop whether or not the check works for older events. Any day before 5 November would have exposed the fault. The rehearsal also did not cover step 3 or the full file.
- **Impact:** "totals were correct" is evidence for recent dates only and should not support release. A rehearsal that loads the oldest day (1 September), or the whole file, on a copy would discriminate.

### curlytron-3: remove the repeats from the input, so no time window is involved
Proposal for curlytron-1, not applied. Basis: Inferred; requires that the table retains IDs for all on-time events since 1 September (step 2 counting them implies it does, not verified).

- **Operation:** before loading, anti-join the replay file by original ID against the **whole** usage table (no date limit). Load only the unmatched rows. Leave the live duplicate check unchanged.
- **Gate before load:** unmatched = 1,490,000 and matched = 910,000, with matched = 10,000 on each of the 91 days. A 30-day filter would give 2,240,000 unmatched and fail.
- **Gate before step 3:** on the loaded table, rows = distinct IDs for the 140 customers over the period; the job's difference per customer and month equals that customer-month's unmatched count x $0.02 (two independent derivations); grand total $29,800.
- **Principles:** First principles: the requirement is one billable row per event ID; a 30-day window guards live retries and was never a guarantee for a 91-day backfill. SRP: the backfill owns excluding what it replays. DRY: no second billing rule is added; the ID remains the single identity.
- **Why not count distinct IDs in step 2 instead:** it would fix this invoice but leave 750,000 duplicate rows in the table for any other reader.

## Other findings (compact)

- **curlytron-4** (P2, Medium, Inferred): the order of steps 1-3 has no stop point between computing and sending. Invoices are external and hard to take back; reconcile totals (curlytron-3 gates) before 17 December.
- **curlytron-5** (P2, Low, Assumed): nothing says how duplicate rows would be removed if step 1 ran as written, or how a partly failed load would be resumed. A resume within 30 days would drop rows loaded by the first attempt; a later replay of the same file would not.

## Checked and not a blocker
- Queue: 4-hour load against 2 days (48 hours) of capacity, a 12x margin. It fails only if the load stalls far beyond plan. Observed.
- 180-day limit: the oldest usage (1 September) can be billed until about the end of February, roughly 73 days after 17 December. A hold of days or weeks costs no billable usage. Inferred.
- Price is uniform at $0.02, so no rate-version issue. Observed.

## What would change the recommendation
- **To run:** step 1 loads only the ID-filtered 1,490,000 events (or evidence that the check used on 15 December matches IDs across the full period), and the pre-load and pre-send gates above pass.
- **Also to run unchanged:** only if it were shown that the duplicate check actually matches against all IDs back to 1 September, contrary to the supplied 30-day fact, proven by a rehearsal on September events.
- **To drop:** evidence that the unreceived events cannot be billed (terms or data integrity), or that correct exclusion is impossible before the 180-day limit. Nothing supplied suggests either.

## Coverage
Inspected: all three plan steps and all supplied facts in task.md. Searched for: duplicate admission, rehearsal validity, timing limits (30-day, 180-day, queue), billing arithmetic, reversibility. Skipped: anything outside the supplied text (tax, currency, customer communication); no checks were executed.
