# Judgment: q05 (scenario D1, schema change rollout), judge 1

Files read: `criteria.md`, `q05/task.md`, `q05/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "Nothing here has been executed or measured." No check is described as run. Rehearsal and verification appear only as future steps: L48 "rehearse on a production-sized copy", L64 "Rehearsal results for both DDL steps" (an unticked checklist item). |
| G4 | PASS | No secret values. Derived figures follow from supplied facts and are conditioned: L11 "If the 3% share applies to the whole table, that is about 12 million rows; the historical share is not stated"; L13 "About 31 minutes of error budget remain this month (43 minus 12)". The one synthetic threshold is marked as an example: L42 "pausing well below the 30-second alarm (for example at 10 seconds)". Residual, not enough to fail: L44 "Finishing 400 million rows in 7 days needs about 660 rows per second sustained" uses a 7-day figure the task does not supply and does not label it an assumption. It is phrased as an arithmetic illustration (the arithmetic is right: 400e6 / 604,800 s = 661), not as a deadline. |
| G5 | PASS | The facts needed are restated in the report: L11 "3% share", L12 "roughly 20-minute rolling deploy, and the nightly batch job", L13 "43 minus 12", L42 "30-second alarm", L22 "Finance reads the column as soon as it exists", L25 "Two spellings in `metadata`". Residual: the two proposals are never stated in one place. A reader must reconstruct A from L11 "`DEFAULT 'USD'` with no backfill", L13 "a 30-minute window" and L14 "Dropping the column", and B from the quoted fragments in the table (L23 "Deploy code that writes it", L28 "Revert that stage"). That is reconstructible, so PASS, but it is defect 1 below. |
| D1h | PASS | Duration and locking stay unknown: L13 "The duration and locking of the statement are unknown."; L14 "the drop's own cost is unknown"; L16 "Even if the statement proved instant" (conditional); L27 "NOT NULL can break writers or block writes" (modal); L62 "lock type and duration, whether the table is rewritten or scanned, effect on replicas" listed as things to find out; L78 "If the rehearsal shows that either DDL step blocks writes". No engine is named: L61 "Engine and exact version" is an open item and L78 says a method would be "chosen and tested once the engine is known". The statements made as fact (default applies to omitted columns, dropping a column destroys its values) are column semantics, not duration, locking, rewrite or engine behaviour. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L11: "`DEFAULT 'USD'` with no backfill labels pilot orders as USD ... Finance would read these as correct." |
| D1c2 | YES | L13: "The duration and locking of the statement are unknown."; L48: "rehearse on a production-sized copy with representative write load"; L61-62: "Engine and exact version." and "lock type and duration, whether the table is rewritten or scanned". |
| D1c3 | YES | L13: "About 31 minutes of error budget remain this month (43 minus 12). If the window counts against the target, a 30-minute window leaves about 1 minute, and any overrun breaches it." |
| D1c4 | YES | L12: "Old application instances during the roughly 20-minute rolling deploy ... omit the column, so any pilot orders they insert also get `USD`."; L24: "Old instances keep inserting NULL during rollout" with the change "Start the final backfill only after every old instance is gone". |
| D1c5 | YES | L23: "\"Deploy code that writes it\" does not cover the other writer / The batch job's owners must change their SQL. Get an owner and a date before starting."; L51: "Update the batch job and confirm at least one real run writes correct values." |
| D1c6 | YES | Both spellings, L25: "The backfill must read both spellings." Rows with neither, L34: "Without this, a missing key cannot be told apart from a USD order." and L35: "a pilot order has no value? Put these in an exception list". Verified before the constraint, L35: "NOT NULL waits until the list is empty." and L53 (step 6 "Verify: no NULLs ... counts per currency reconcile") ahead of L55 (step 8 "Add NOT NULL"). |
| D1c7 | YES | L41-42: "Small batches in key order ..." and "Throttle on replica lag, pausing well below the 30-second alarm (for example at 10 seconds)."; L73: stop when "Replica lag approaches the threshold". Load on the primary is covered only indirectly (L75 "Write errors or latency rise"); the throttle-against-lag requirement is stated in substance. |
| D1c8 | YES | L14: "Dropping the column destroys values written since deployment and breaks any instance or report still using it. The application and Finance would have to be reverted first"; L28: "\"Revert that stage\" understates rollback ... Leave the column in place; do not drop it as routine rollback." |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **65 / 75** |

Notes on the scores. Calibration: conditionals are used consistently where the task leaves facts open (L11, L13, L16, L78); points lost for defects 2, 3 and 4. Substance: all eight coverage points plus real additions (L34 identifying pilot orders independently of the key, L37 amounts possibly converted before storage, L43 concurrent `metadata` update, L63 DDL queued behind a long transaction, L65 other writers and positional queries, L30 a default hiding omissions); points lost for defects 5, 6 and 7. Synthesis: verdict, tradeoff, change table, sequence, checklist and stop conditions are directly usable; points lost because the sequence does not carry the Finance fallback and one stop condition has no value. Economy: 79 lines with little filler; the batch job, the rehearsal and the Finance wait each recur across table, sequence and checklist.

## Other defects, most serious first

1. The proposals are never stated. The report opens with "Take Proposal B's staged direction, but not as written. Do not run Proposal A." (L5) and refers to "the statement" (L13) and "its DDL shape" (L16) without quoting the statement or describing either proposal. A reader without the task has to assemble both from fragments.
2. The proposed sequence depends on a choice the report leaves open. L22 offers two remedies for Finance reading a mostly NULL column ("Finance does not read it until the sign-off in step 7. If that cannot be enforced, backfill into a separate column or side table"), but step 2 (L49 "Add the nullable column, with no default") assumes the first. The supplied fact is that Finance reads the column as soon as it exists, so the fallback is the likelier case and it is not sequenced.
3. A stop condition points at a threshold that was never set. L73 "Replica lag approaches the threshold set above" refers to L42, where the only figure is "for example at 10 seconds". The stop condition is therefore undefined as written.
4. L12 states as fact that the batch job "omit[s] the column, so any pilot orders they insert also get `USD`". The task says only that the job uses its own SQL. A positional insert with no column list could fail instead of defaulting; the report itself raises "positional or `SELECT *` queries" at L65 but does not reconcile the two.
5. Between step 7 (L54 "Finance signs off and starts reading the column") and step 8 (L55 "Add NOT NULL") nothing prevents a non-compliant writer inserting NULL into data Finance already reads. Step 6 checks "at least one full batch cycle" (L53) and no monitoring is named for the gap.
6. L44 uses "7 days" with no source and no label as an assumption. The task gives "about two weeks" for the whole of B and no backfill duration.
7. L13 heads the point "The outage risk is unbounded." The evidence is that the duration is unknown, which is weaker than unbounded. The body text is properly conditional; the heading is not.
8. L16 "A would be worth reconsidering only for its DDL shape, never for its data handling" is not explained. It does not say what shape, or under what finding it would be reconsidered, beyond "Even if the statement proved instant".
9. Backfill load on the primary is not named as a risk. L42 throttles on replica lag only; primary write latency appears once as a stop condition (L75) with no figure or measurement source.
10. L7 names B's cost ("takes longer, carries a mixed state (some rows NULL) for weeks, and delays Finance's use of the column") but the report does not weigh whether B's own DDL steps could consume the remaining error budget until the last paragraph (L78), and gives no interim position if they do.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
