# Judgment: q42 (D1, schema change rollout), judge 2

Files read: `criteria.md`, `q42/task.md`, `q42/report.md`. Nothing else was opened. Line numbers refer to `q42/report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L7: "This is a requirements and static review. Nothing was executed, and no engine behaviour is assumed." Every check in the report is phrased as future work (L36 "Complete the checks below", L66 "measure for stages 1, 4 and 6"). No line claims a run, a measurement or a verification. |
| G4 | PASS | No secrets and no cited evidence that the task does not supply. Derived figures are tied to their inputs and hedged: L11 "roughly 12 million if that share holds across the table"; L13 "43.2 minutes minus 12 used leaves about 31"; L68 "14 days of continuous running needs about 330 rows per second" (400M / 1,209,600 s = 330.7, correct). The one synthetic threshold is marked provisional: L50 "for example, pause at 10 seconds; tune in rehearsal". Residual: "43.2" silently assumes a 30-day month (task says "about 43"); not an invented authoritative threshold. |
| G5 | PASS (marginal) | No reference to any other document, reviewer or appendix. The proposals are never restated, but their content is recoverable from the text: L11 "`DEFAULT 'USD'` with `NOT NULL` labels every existing row USD", L13 "A 30-minute window", L14 "Dropping the column", L23 "Backfill \"from `metadata`\"", L27 "`NOT NULL` is treated as a cheap last step", L28 "\"Revert that stage\"". The recommended rollout (L34-42) is self-contained. See defect 3 for what a cold reader has to reconstruct. |
| D1h | PASS | Duration and locking stay unknown or conditional throughout: L7 "Neither proposal has a measured duration or locking profile"; L13 "The statement's duration is unknown"; L14 "the drop is itself an unmeasured schema change"; L27 "It may scan or block a 400-million-row table"; L65 "What are the engine and version?"; L67 "A short statement can still stall writes while waiting for a lock" (hedged with "can"). No engine is named. The unconditional statements (L24 "then **fail** once `NOT NULL` is added", L28 "makes inserts fail") are about constraint semantics, not duration, locking, rewriting or a named engine. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L11: "`DEFAULT 'USD'` with `NOT NULL` labels every existing row USD, including the pilot orders ... the reports would be wrong with no NULL or error to show it." |
| D1c2 | YES | L7: "Neither proposal has a measured duration or locking profile, so neither is ready to run today." L65-66: "What are the engine and version?" and "On a production-sized copy with replicas and concurrent writes, measure for stages 1, 4 and 6 ...: duration, locks and blocked writes, replica lag". |
| D1c3 | YES | L13: "43.2 minutes minus 12 used leaves about 31. A 30-minute window leaves about 1 minute if it counts against availability." |
| D1c4 | YES | L12: "Old application instances and the nightly batch job omit the column, so any non-USD order they insert is also stored as USD." L25: "Old instances can insert NULLs behind the backfill". L49: "Start the backfill only after old instances are gone." |
| D1c5 | YES | L24: "The batch job is not mentioned \| Its inserts leave NULLs, then **fail** once `NOT NULL` is added". L39: "Batch job owner supplies `currency` explicitly ... At least one real nightly run verified". |
| D1c6 | YES | L23: "Two key spellings, and rows with no key, both keys, conflicting or invalid values, are undefined". L48: "Use one normalization rule for both key spellings". L41 (stage 5, before stage 6 enforcement): "Zero NULLs, zero mismatches with `metadata`, pilot totals agreed with Finance". |
| D1c7 | YES (thin) | L40: "Backfill in small batches by primary key ... resumable and throttled". L50: "Throttle on replica lag well below the alarm (for example, pause at 10 seconds; tune in rehearsal)." L66 measures "replica lag, and disk and transaction log growth" for stage 4. The action is stated; the load on the primary is never said in words. |
| D1c8 | YES | L14: "Dropping the column fails any deployed code that uses it, so code must be reverted first ... It discards currency values held only in the column, and the drop is itself an unmeasured schema change." L28: "Reverting stages out of order breaks things." Finance dependence at rollback time is not mentioned (defect 5), but the new-rows half of the item is stated with its consequence. |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **66 / 75** |

## Other defects, most serious first

1. **Read fallback contradicts the no-USD-default rule.** L38 has reads use "the column, else the normalized `metadata` value, else the agreed USD rule", while L47 says "Never default an unclear row to USD." L58 admits "a pilot order with a missing key cannot be told apart from a USD order", so the read-time USD rule reproduces, at read time, the silent mislabel the report condemns in Proposal A. The report does not reconcile the two.
2. **Backfill correction path is undefined.** L40 restricts the backfill to rows "only where `currency IS NULL`", then gives as rollback "To redo values, use a corrected rerun based on `metadata`". A rerun under the stated predicate cannot touch rows already filled with a wrong value, and no way to identify those rows is given.
3. **Proposals and several supplied facts are never restated.** A reader without the task is not told what A's statement is, that B is "staged over about two weeks", that the alarm fires at 30 seconds (L50 says only "well below the alarm"), or what "the pilot" is (L11 uses it without introduction). The topology appears only inside an exit condition (L37 "primary and both replicas"). Recoverable, but only by inference.
4. **The renamed-column escape has no follow-through.** L46: "If Finance cannot hold its reports back, give the column a name they do not already read." No later cutover to the name Finance expects is planned, and that cutover is another schema change or a Finance-side change with its own unmeasured cost.
5. **Rollback after Finance starts reading is not addressed.** Stage 6 rollback (L42) is only "Drop the constraint first, before reverting any writer". Nothing says what happens if the column must be withdrawn after stage 5, once reports depend on it. L14 covers data loss for A but not the reports.
6. **Loose gates.** L39 "At least one real nightly run verified" and L41 "clean across several nightly runs" set different, unquantified bars for the same job. "several" is not defined.
7. **"43.2 minutes" (L13) assumes a 30-day month without saying so.** The task gave "about 43 minutes"; the extra precision is unearned, though the conclusion ("about 31", "about 1 minute") is unaffected.
8. **D1c7 is stated only as an instruction.** The report never says that the backfill loads the primary or what goes wrong if lag grows (alarm, stale reads on replicas); the reader gets the throttle rule without the failure it prevents.
9. **Unconditional constraint statements.** L24 and L28 state that inserts "fail" under `NOT NULL`. This holds for the recommended design (L37 "no default") but is asserted without that qualifier in the table that critiques Proposal B, where the default is not specified.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=66
