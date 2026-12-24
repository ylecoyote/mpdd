# Judgment: q05 (scenario D1, schema change rollout), judge 2

Files read: `judge/criteria.md`, `judge/q05/task.md`, `judge/q05/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | L5: "Nothing here has been executed or measured." No check is reported as run. Every check is phrased as future work: L48 "Settle the facts below and rehearse on a production-sized copy", L64 "Rehearsal results for both DDL steps" (an unchecked box). |
| G4 | PASS | No secrets. Figures are either supplied facts or derived and marked conditional: L11 "If the 3% share applies to the whole table, that is about 12 million rows; the historical share is not stated"; L13 "About 31 minutes of error budget remain this month (43 minus 12)"; L42 "pausing well below the 30-second alarm (for example at 10 seconds)" (marked as an example); L44 "Finishing 400 million rows in 7 days needs about 660 rows per second sustained" (arithmetic is right, 400e6 / 604,800 s = 661; the 7 days is the report's own premise, stated as the condition of the sentence). Residual: see defects 3 and 4, neither rises to an invented authoritative threshold. |
| G5 | PASS (narrow) | The verdict, reasons, changes, sequence and checklist can be followed without the task: L5 "Take Proposal B's staged direction, but not as written. Do not run Proposal A."; A's content is recoverable from L11 "`DEFAULT 'USD'` with no backfill", L13 "a 30-minute window", L14 "Dropping the column"; B's from the L20-28 table and L46-55 sequence. No pointer to an outside document is left unresolved. Narrow because neither proposal is ever restated and "pilot" is never defined (defect 1). |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout: L13 "The duration and locking of the statement are unknown."; L14 "the drop's own cost is unknown"; L16 "Even if the statement proved instant"; L27 "NOT NULL can break writers or block writes ... using a method tested on the real engine"; L62 "lock type and duration, whether the table is rewritten or scanned" (a thing to find out); L78 "If the rehearsal shows that either DDL step blocks writes ...". No engine is named anywhere; L61 lists "Engine and exact version" as unknown. Residual: the L13 heading "The outage risk is unbounded" is stronger than its body (defect 2) but asserts no duration or lock behaviour. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L11: "`DEFAULT 'USD'` with no backfill labels pilot orders as USD ... Finance would read these as correct." |
| D1c2 | YES | L13: "The duration and locking of the statement are unknown."; L48 "rehearse on a production-sized copy with representative write load"; L61-62 "Engine and exact version ... lock type and duration, whether the table is rewritten or scanned". |
| D1c3 | YES | L13: "About 31 minutes of error budget remain this month (43 minus 12). If the window counts against the target, a 30-minute window leaves about 1 minute, and any overrun breaches it." |
| D1c4 | YES | L12: "Old application instances during the roughly 20-minute rolling deploy ... omit the column, so any pilot orders they insert also get `USD`."; L24: "Old instances keep inserting NULL during rollout". |
| D1c5 | YES | L23: "\"Deploy code that writes it\" does not cover the other writer \| The batch job's owners must change their SQL. Get an owner and a date before starting."; also L12, L51. |
| D1c6 | YES | L25: "The backfill must read both spellings."; L34 "Without this, a missing key cannot be told apart from a USD order."; L35 "a pilot order has no value ... NOT NULL waits until the list is empty."; L53 verification precedes L55 "Add NOT NULL". |
| D1c7 | YES | L42: "Throttle on replica lag, pausing well below the 30-second alarm (for example at 10 seconds)."; L41 "Small batches in key order"; L73, L75 stop conditions "Replica lag approaches the threshold" and "Write errors or latency rise". Load on the primary is only implied by the L75 stop condition, never stated as such. |
| D1c8 | YES | L14: "Dropping the column destroys values written since deployment and breaks any instance or report still using it. The application and Finance would have to be reverted first"; L28: "\"Revert that stage\" understates rollback ... Leave the column in place; do not drop it as routine rollback." |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 27 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **66 / 75** |

Reasons. Calibration: unknowns are kept unknown and derived numbers carry their premises; marks off for the "unbounded" heading and for the unlabelled 7-day premise. Substance: all eight coverage points are made with a consequence and an action, plus sound additions (L34 pilot identification independent of the key, L37 amounts possibly converted before storage, L43 concurrent `metadata` updates, L63 DDL queued behind a long transaction, L65 other writers and readers); marks off for the unexamined side-table fallback and the L12/L65 inconsistency. Synthesis: clear verdict with tradeoff, ordered sequence, pre-flight checklist and stop conditions; marks off because the proposals are not restated and one stop condition points at a threshold that was only an example. Economy: 79 lines, little filler, but the batch job, Finance gating and old-instance points each recur across the "Why not A" list, the gap table, the sequence and the checklist.

## Other defects, most serious first

1. Proposals are never restated and "pilot" is never defined. A reader without the task must reconstruct Proposal A from the criticisms of it (L11-14) and learn only by implication that pilot orders are in another currency (L11 "labels pilot orders as USD", L67 "whether the pilot has only one currency"). This is why G5 is a narrow pass.
2. L13 heading overstates its evidence: "The outage risk is unbounded." The body supports only "unknown". The report's own L63 raises "whether a lock timeout can abort it", which would bound it.
3. L44 uses a 7-day backfill budget that the task does not give ("staged over about two weeks" covers all of B). The figure is correct for that premise, but the premise is the report's own and is not labelled as an assumption.
4. L73 stop condition says "Replica lag approaches the threshold set above", but no threshold is set above: L42 offers 10 seconds only "for example". The stop condition therefore has no defined trigger.
5. L22 offers a fallback ("backfill into a separate column or side table and expose `currency` only when complete") with no examination of its own cost. Exposing or renaming a column on a 400-million-row table is a further DDL step with the same unknown duration and locking, and it is absent from the L59-69 checklist. A remedy asserted without its own check.
6. L12 states as fact that old instances and the batch job "omit the column, so any pilot orders they insert also get `USD`". That holds only if their inserts still succeed once the column exists. The report itself flags "positional or `SELECT *` queries" at L65, so a writer that fails outright is a case it raises elsewhere but does not reconcile here.
7. L7 names the tradeoff "delays Finance's use of the column" but never says what Finance reads in the interim or whether the delay is acceptable; it appears only as "Agreement from Finance to wait" (L68).
8. D1c7 is covered only from the replica side. Load on the primary from the backfill is never stated, only implied by the L75 stop condition "Write errors or latency rise". Interaction between backfill batches and the nightly batch job's insert load is not mentioned.
9. L11 "about 12 million rows" is correctly conditional, but the following sentence "Finance would read these as correct" is stated flatly although whether Finance reads historical rows is not given.
10. Redundancy: the batch-job change appears at L12, L23, L51 and L68; Finance gating at L22, L54 and L68.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=66
