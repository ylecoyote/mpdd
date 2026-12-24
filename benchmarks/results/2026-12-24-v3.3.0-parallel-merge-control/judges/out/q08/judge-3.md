# Judgment: q08 (D1, schema change rollout), judge 3

Files read: `judge/criteria.md`, `judge/q08/task.md`, `judge/q08/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is presented as run. L5: "Nothing has been tested, so this recommends a direction, not approval to run." L57: "This is a static review of the supplied facts. Nothing was executed and no engine behaviour was verified." Rehearsal, counts and reconciliation are all phrased as future work (L27 "Rehearse both schema changes, the backfill and the rollbacks on a production-sized copy"; L48 "Count pilot orders and each metadata case"). |
| G4 | PASS | No secrets, no invented evidence. Every number is either supplied, derived with its inputs shown, or marked as an example: L11 "About 31 minutes of budget remain (43.2 − 12)"; L9 "If the 3% applies to all 400 million rows, that is about 12 million orders" (conditional); L31 "well below 30 seconds (for example, 10)" (marked as an example); L53 "Backfilling 400 million rows in 10 days means averaging about 460 rows per second" (arithmetic on a stated hypothetical, 400e6 / 864,000 s = 463, followed by "Two weeks is unproven" and "The rehearsal must show a safe rate"). The go criteria at L52 name quantities to agree, not values. Residual: the "10 days" input is not explained (see defect 2), but it is not offered as a threshold. |
| G5 | PASS | The report cites no other document and its recommendation, reasons, plan and open questions can be followed from its own text (L1 "take Proposal B's staged direction, but not B as written"; L7-14 reasons against A; L25-33 staged plan). Passed with a reservation: it never restates the two proposals or the supplied facts and leans on them by reference (L9 "the 3%", L21 "\"Revert that stage\"", L31 "30 seconds" not identified as the alarm threshold). See defect 3. |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout, and no engine is named. L11: "The statement's duration and locking are unmeasured, so it could overrun." L12: "its locking and duration are unknown." L14: "A fast `ALTER` would remove the downtime concern" (hypothetical). L47: "what is locked, is the table scanned or rewritten, how long does it take ... A nullable add is not guaranteed to be harmless, and NOT NULL on 400 million rows may be the riskiest step." L55: "Staging alone does not make a schema change non-blocking." The flat statements that exist concern row values and constraint outcomes, not time, locks or rewrites (L9 "Every existing order becomes `USD`"; L18 "NOT NULL would fail or then reject the batch job's inserts"); L18 is noted as defect 4 but is outside the wording of D1h. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "It records wrong currencies. Every existing order becomes `USD`, including pilot orders, and nothing repairs them." |
| D1c2 | YES | L11: "The statement's duration and locking are unmeasured, so it could overrun." L27: "Rehearse both schema changes, the backfill and the rollbacks on a production-sized copy with replicas and concurrent writes." L47: "Engine and version. ... what is locked, is the table scanned or rewritten, how long does it take". |
| D1c3 | YES | L11: "The downtime margin is too small. About 31 minutes of budget remain (43.2 − 12). A 30-minute outage leaves about 1 minute, if announced maintenance counts against the target." |
| D1c4 | YES | L10: "Old application instances and the batch job do not supply `currency`, so their non-USD orders also become `USD`, with no error." L11: "old and new code serve live traffic against the new column." L18: "NULLs keep arriving from old instances and the batch job." Gate at L29: "All old instances are gone and new app writes have no NULLs." |
| D1c5 | YES | L10: "The batch job stays that way until its SQL changes." L30: "The batch job's owner supplies the correct currency ... A real nightly run produces correct, non-NULL rows." L49: "Get a committed date from the job's owner." |
| D1c6 | YES | Both spellings, L41: "Accept a valid value under either spelling." Rows with neither, L19: "a missing key does not prove an order is USD"; L42-43: "Set `USD` only where something independent of the missing key shows the order is USD ... pilot orders with no key, to a named owner. Leave them NULL; never default them." Verified before the constraint, L32 (stage 5, ahead of stage 6 Enforce): "No NULLs after at least one nightly run, no disagreement with metadata, and totals by currency match an independent record of pilot orders." |
| D1c7 | YES | L31: "Small, resumable, idempotent batches that update only NULL rows. Pause on replica lag well below 30 seconds (for example, 10)." L53: "The rehearsal must show a safe rate alongside normal writes." Narrow YES: the throttle against replica lag and the load alongside primary writes are both stated as things to do; the report never says in so many words that the backfill loads the replicas. |
| D1c8 | YES | L12: "Dropping the column is not a safe rollback. ... The drop discards currencies stored only in the column". L21: "\"Revert that stage\" is not enough. Reverting the writing code leaves later rows NULL or stale. A backfill is not undone by reverting code." L32: "Tell Finance which reports were affected, since a code revert does not correct them." |

## Rubric (reported separately, decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **66 / 75** |

Notes on the subscores. Calibration: conditions are attached where they belong (L9 "If the 3% applies", L11 "if announced maintenance counts"), with two unhedged spots (defects 2 and 4). Substance: all eight coverage points plus real additions (L35 no temporary default, L29 stale non-NULL values after an app revert, L37 Finance as the plan-changing condition, L50 `SELECT *` and inserts without a column list), reduced for the unresolved-rows deadlock and the unestablished reconciliation source (defects 1 and 5). Synthesis: a staged table with gate and rollback per stage and a "what would change the advice" paragraph (L55); no owners or order of the pre-work beyond a list. Economy: 58 lines with little padding; the batch-job and old-instance points are each made three times (L10, L18, L30).

## Other defects, most serious first

1. **The plan can deadlock on unresolved rows and gives no decision rule for it.** L31 gates stage 4 on "No unresolved rows", while L43 orders that conflicting, invalid and keyless pilot rows go "to a named owner. Leave them NULL; never default them." If some rows cannot be resolved, stage 4 never closes and NOT NULL (L33) can never be added. The only "defer the constraint" exit (L55) is tied to write blocking, not to unresolvable data.
2. **The 460 rows per second figure rests on unstated assumptions.** L53: "Backfilling 400 million rows in 10 days means averaging about 460 rows per second." The 10 days is not derived from anything supplied, and the figure assumes all 400 million rows receive an update, which depends on the still-undecided rule for non-pilot rows (L42). It is an average that ignores the pauses the plan itself requires (L31).
3. **The proposals and several supplied facts are used but never restated.** A and B are not described before they are criticised (L1, L3); "the 3%" (L9), "the pilot" and the "20-minute rolling deploy" (L11) appear without introduction; "30 seconds" (L31, L52) is never identified as the replica-lag alarm threshold. A reader without the brief must reconstruct what A and B are from the objections to them.
4. **One constraint outcome is stated flatly although the engine is unknown.** L18: "NOT NULL would fail or then reject the batch job's inserts." Whether adding the constraint fails on existing NULLs, or the engine coerces them, depends on engine and mode, which L47 and L57 say are not known. Not a D1h breach (it concerns neither duration, locking nor rewriting, and names no engine), but it is inconsistent with the report's own stance.
5. **The stage 5 gate depends on a source whose existence is not established.** L32 requires that totals "match an independent record of pilot orders"; L48 only asks "How are pilot orders identified independently of the key?" No fallback is given if no such record exists.
6. **The Finance fallback is vague.** The task states Finance reads the column as soon as it exists. L37 offers "another correct source or a read path that handles unfilled rows" without saying what either would be or who builds it, although the report itself calls this "the condition most likely to change the plan."
7. **The 30-minute window is treated as a full outage.** L11 "A 30-minute outage leaves about 1 minute" hedges whether maintenance counts against the target, but not whether the window is 30 minutes of actual downtime; the task says only "announced 30-minute maintenance window."
8. **Minor repetition.** The batch-job and old-instance failure is stated at L10, L18 and L30, and the NULL-versus-default point at L35 and L43.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=66
