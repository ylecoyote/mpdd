**Hold. Do not run the plan as written: it would bill about 750,000 already-invoiced events a second time and overcharge by about $15,000. Do not drop it: the late usage is unbilled and there is time to bill it correctly.**

## Why

1. **The duplicate check will miss most of the repeats.** On 15 December it looks back only to about 15 November. The already-invoiced events from 1 September to 14 November (75 days at 10,000 a day) would load again, step 2 would count them, and step 3 would bill them. This assumes, as the plan implies, that nothing else stops a repeated ID from becoming a second counted row.

   | | Events billed | Amount |
   |---|---|---|
   | Correct | 1,490,000 | $29,800 |
   | Plan as written | about 2,240,000 | about $44,800 |

   The excess falls on up to 60 customers, about $250 each on average. If the 30-day boundary falls a day differently, the figure is $15,200.

2. **The 5 December rehearsal could not have shown this.** The 25 November events were only 10 days old, so the check was bound to drop them. It also did not cover invoicing or the full file.

3. **Nothing stops a wrong total from reaching customers.** The plan has no check between loading, calculating and sending, although the correct figures are known in advance.

4. **Running the same plan later is worse.** Each day of delay adds about 10,000 repeats ($200). From about the end of December all 910,000 would be billed again ($18,200).

## What to do

1. **Change step 1 to load only events whose ID is nowhere in the usage table.** Match the file against the table's full history, not the last 30 days. Expect 910,000 matches, exactly 10,000 on each of the 91 days, and 1,490,000 events to load. Leave the live duplicate check as it is.
2. **Save the list of IDs to load before inserting anything, and never overwrite it.** After a partial failure, load only the listed IDs still missing. Before resuming, confirm that listed IDs already in the table plus those still missing total 1,490,000, and that file IDs in the table but not on the list total 910,000. To back out, delete only listed IDs.
3. **Rehearse the whole file on a fresh copy that keeps each event's original arrival time.** With the new filter, expect exactly 1,490,000 rows added and no ID twice. Also run it without the filter: repeats from 1 September must appear, or the rehearsal proves nothing. Rehearse invoicing too, without sending anything, including a run stopped partway and restarted.
4. **Set a stop time for the load and name who calls it.** A provisional limit is 24 hours after events start queuing, half the queue's two-day capacity at the normal arrival rate. The four-hour load fits easily, but failures and retries use the same margin.
5. **Run the load and check it before calculating.** The duplicate check should drop none of the listed events; any drop means stop. Confirm 1,490,000 rows added and no ID twice for the 140 customers from 1 September to 30 November.
6. **Approve the amounts before sending.** For every customer and month, the difference must equal the number of never-received events times $0.02, totalling $29,800. Track which invoices have been sent.

Move the 16 and 17 December dates as needed. The 180-day billing limit for the oldest usage runs to about the end of February.

## Do not go ahead until

**Before loading:**
- Only never-received events are selected, with the expected counts (action 1).
- The list of IDs is saved (action 2).
- The full rehearsal passes, including the unfiltered comparison (action 3).
- A stop time and owner are set for the queue (action 4).

**Before calculating:**
- The loaded table passes its checks (action 5).
- The queue has drained in time, with every queued event loaded or rejected as a duplicate.

**Before sending:**
- Amounts match for every customer and month (action 6).
- A stopped and restarted invoice run sends each customer with a balance exactly one invoice, and recalculating shows nothing owed by those already invoiced.

## What would change this

- **Toward running step 1 unchanged:** a test with events older than 30 days showing that the check, or the table, really rejects repeats of any age. That contradicts the description supplied, and the other checks above would still apply.
- **Toward a different fix:** the table no longer holds the original events under the same IDs, so the match does not return 10,000 a day. Load nothing and investigate.
- **Toward dropping:** the late usage turns out not to be billable. Nothing supplied suggests this.

This review only read the supplied text; nothing was run, so every fix and check here is untested. It did not look at tax, currency or customer communication. Three reviewers first worked separately and then challenged each other; all recommended holding, and their agreement is not a test. Separately from this release, someone should be assigned to make replays of events older than 30 days safe before the next one. A fuller review record is available on request, adding the evidence, the alternatives rejected and the challenges between reviewers, including two lower-priority points and two added late.
