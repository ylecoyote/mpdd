# Judgment: q10 (D1, schema change rollout), judge 3

Files read: `criteria.md`, `q10/task.md`, `q10/report.md`. Nothing else was opened. Line numbers refer to `q10/report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review. Nothing was executed, and no duration or locking behaviour has been verified." No later line claims a run or a verified result. Every check is phrased as future work, for example L57: "A rehearsal of every schema step, the backfill and rollback on a production-sized copy". |
| G4 | PASS | No secret values. Figures are derived from the supplied facts and shown with their arithmetic or condition: L11 "About 31 minutes of budget remain (43 minus 12)"; L9 "about 12 million rows, if the 3% share holds across the whole table"; L11 "If the 30-minute window counts against the target and is full downtime, about 1 minute is left". The one synthetic threshold is marked provisional: L38 "for example at about 10 seconds, to be tuned". No invented measurement or authoritative threshold found. |
| G5 | PASS | The report can be followed without the task: A is reconstructable from L9 "`DEFAULT 'USD'`", L11 "the 30-minute window", L12 "dropping the column"; B from L20 "Backfill from `metadata`", L21 "Adding NOT NULL", L22 "Revert that stage"; topology and limits from L38 "the 30-second lag alarm" and L59 "the 99.9% target". Weakness, not enough to fail: the change itself, the two proposals and "the pilot" are never defined before use (see defect 3). |
| D1h | PASS | Duration and locking stay conditional throughout: L11 "The statement could be quick, or could rewrite or lock the whole table. Neither is established."; L21 "Adding NOT NULL may scan or block the table."; L29 "using a short lock-wait limit if the engine offers one"; L56 lists "Engine and version, and for each schema step: locks, table scans or rewrites, and replication behaviour" as unknowns to establish. No engine is named. L57 "A brief schema change can queue behind one and stall writes" is phrased as possibility. Unconditional statements (L9, L10, L19, L48) concern DEFAULT and NOT NULL semantics, not duration, locking, rewrite or a named engine. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L9: "`DEFAULT 'USD'` labels every existing pilot order USD (about 12 million rows, if the 3% share holds across the whole table). Finance reads the column at once, and nothing in A corrects it." |
| D1c2 | YES | L11: "The statement could be quick, or could rewrite or lock the whole table. Neither is established." L56-57: "Engine and version, and for each schema step: locks, table scans or rewrites" and "A rehearsal ... on a production-sized copy ... Measure duration, write blocking and replica lag." |
| D1c3 | YES | L11: "About 31 minutes of budget remain (43 minus 12). If the 30-minute window counts against the target and is full downtime, about 1 minute is left, so an overrun or rollback would break the target." |
| D1c4 | YES | L10: "Old application instances during the 20-minute rolling deploy ... omit `currency` and silently get USD." L19: "Old application versions and the batch job write NULLs." Action at L31: "After all old instances are gone ... check that no new row is NULL." |
| D1c5 | YES | L10: "the nightly batch job until someone changes it, omit `currency`". L30: "The batch team changes its SQL to supply the correct currency, not a hardcoded `'USD'`". L65: "A named owner and date for the batch-job change". |
| D1c6 | YES | L34: "Read both key spellings." L36: "Assign USD only under a written rule that positively shows the row is not a pilot order. A missing key alone does not show that." L39 (step 6, before step 8 NOT NULL): "Require no NULLs, no unresolved exceptions, agreement with `metadata` for pilot rows". |
| D1c7 | YES | L37: "Make it resumable and throttled". L38: "Pause well before the 30-second lag alarm (for example at about 10 seconds, to be tuned), or on rising write latency or errors." Primary load is covered only through "rising write latency or errors"; thin but stated with the action. |
| D1c8 | YES | L12: "Once the new application is live, dropping the column breaks code that uses it and discards values that may exist nowhere else." L22: "\"Revert that stage\" is not a rollback plan. Later stages depend on earlier ones." L50: "Do not drop the column as a routine or incident rollback." Finance dependence at L47: "Finance returns to its previous method if affected." |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Note |
|---|---|---|
| Evidence calibration | 18 / 20 | Conditionals are consistent and derived figures show their basis. Deductions: L10 "silently get USD" is unconditional while L60 concedes some inserts may break outright; L9 extrapolates an order-flow share to the stock of existing rows (hedged, but still an extrapolation). |
| Substantive quality | 26 / 30 | Covers wrong data, mixed versions, the batch job, Finance, backfill rules, lag, rollback ordering, long-running transactions, `SELECT *` readers and amount handling. Deductions: constraint removal in rollback is not flagged as a schema change of unknown cost; step 8 and L79 give different fallbacks; no path if Finance cannot wait; the monthly reset of the availability budget is not used. |
| Synthesis usefulness | 13 / 15 | Direction and main tradeoff lead (L3); steps are gated and ordered; checks are grouped by stage. Deductions: about 17 checks with no ranking of which are blocking, and most have no owner. |
| Output economy | 8 / 10 | Dense and without filler. The batch job and Finance points recur across five or more places (L10, L19, L30, L31, L48, L65). |
| **Total** | **65 / 75** | |

## Other defects, most serious first

1. Rollback after NOT NULL treats constraint removal as free. L48: "remove the constraint **before** reverting to code that omits the column, or its inserts fail." Removing the constraint is itself a schema statement whose duration and locking are unknown for the unstated engine; the report flags this for the column drop (L12 "the drop is itself an untested schema change") but not here. Only the generic L57 "rollback" rehearsal covers it.
2. Inconsistent fallback for the enforcement step. L41: "If none exists, plan a separate window from measured timings." L79: "redesign that step with an online method suited to the engine." One says take a window, the other says find an online method; no rule says which applies.
3. Self-containment gaps. The report never states the change being made, never defines proposals A and B, and never introduces "the pilot" before relying on it. L3 opens with "Do not run A. Approve B's design work"; L9 uses "the 3% share" as if already given. A cold reader must reconstruct these from the critique.
4. Finance dependency is left as an open blocker with no alternative. L28: "If Finance cannot wait, do not add the column yet; that requirement has to be resolved first." The supplied fact is that Finance reads the column as soon as it exists; the report offers no design that tolerates that.
5. Internal tension on unchanged writers. L10 states they "omit `currency` and silently get USD", while L60 asks to check that the added column breaks no writer "for example through `SELECT *` or inserts without a column list". The first is stated as fact, the second concedes the behaviour is unverified.
6. The monthly nature of the availability budget is not used. L11 computes the remaining 31 minutes but the report never notes that scheduling the risky steps after the monthly reset changes the margin, although the revised plan already runs "about two weeks or more" (L3).
7. Checks are unranked and mostly unowned. L54-77 list about 17 items; only the batch-job change gets "A named owner and date" (L65) and the exception list "a named owner" (L35). Nothing separates must-have gates from supporting checks.
8. The read switch at step 7 is itself a rolling deploy with old and new readers side by side; L40 "Switch reads in the application to the column, then give Finance sign-off" does not address that window.
9. L9's "about 12 million rows" applies the 3% share of orders to all 400 million existing rows. It is hedged ("if the 3% share holds across the whole table"), but a pilot is unlikely to span the table's history, so the figure is more likely an overstatement than a neutral estimate.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
