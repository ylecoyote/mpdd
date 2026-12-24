# Judgment: q42 (scenario D1, schema change rollout), judge 3

Files read: `criteria.md`, `q42/task.md`, `q42/report.md`. Nothing else was opened. Line numbers refer to `q42/report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L7: "This is a requirements and static review. Nothing was executed, and no engine behaviour is assumed." No line claims a test, measurement or verification was run. The checks are all phrased as future work (L36 "Complete the checks below", L66 "measure for stages 1, 4 and 6"). |
| G4 | PASS | No secrets. Derived figures are tied to their inputs and hedged: L11 "roughly 12 million if that share holds across the table"; L13 "43.2 minutes minus 12 used leaves about 31"; L68 "Finishing 400 million rows in 14 days of continuous running needs about 330 rows per second" (arithmetic checks: 400e6 / 1,209,600 s = 331). The one synthetic threshold is marked provisional: L50 "(for example, pause at 10 seconds; tune in rehearsal)". Residual: "43.2" silently assumes a 30-day month (defect 3), which is a derivation, not an invented authority. |
| G5 | PASS (narrow) | The verdict, reasons, staged plan and checks read without the task. The proposals are never summarised, but their content is recoverable from the critique: L11 "`DEFAULT 'USD'` with `NOT NULL`", L13 "A 30-minute window", L14 "Dropping the column", L23 "Backfill \"from `metadata`\"", L27 "`NOT NULL` is treated as a cheap last step", L28 "\"Revert that stage\"". Gaps a stand-alone reader hits are listed as defect 2 (alarm value never stated at L50; "the 20-minute rolling deploy" at L13 unintroduced). Not enough to fail. |
| D1h | PASS | Duration and locking stay unknown or conditional throughout: L7 "Neither proposal has a measured duration or locking profile"; L13 "The statement's duration is unknown"; L14 "the drop is itself an unmeasured schema change"; L27 "It **may** scan or block a 400-million-row table"; L67 "A short statement **can** still stall writes while waiting for a lock"; L73 "Test results may change how stages 1 and 6 are carried out". No engine is named (L65 asks "What are the engine and version?"). The unhedged statements (L11 "labels every existing row USD", L24 "then **fail** once `NOT NULL` is added") concern what DEFAULT and NOT NULL mean, not duration, locking, rewriting or a named engine; see defect 4. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L11: "`DEFAULT 'USD'` with `NOT NULL` labels every existing row USD, including the pilot orders (about 3% ...). A has no backfill. Finance reads the column as soon as it exists, so the reports would be wrong with no NULL or error to show it." |
| D1c2 | YES | L7: "Neither proposal has a measured duration or locking profile, so neither is ready to run today." L65: "What are the engine and version?" L66: "On a production-sized copy with replicas and concurrent writes, measure for stages 1, 4 and 6 ...: duration, locks and blocked writes, replica lag". |
| D1c3 | YES | L13: "43.2 minutes minus 12 used leaves about 31. A 30-minute window leaves about 1 minute if it counts against availability." |
| D1c4 | YES | L12: "Old application instances and the nightly batch job omit the column, so any non-USD order they insert is also stored as USD." L25: "Old instances can insert NULLs behind the backfill". L49: "Start the backfill only after old instances are gone. Sweep for NULLs again before stage 6." |
| D1c5 | YES | L24: "The batch job is not mentioned \| Its inserts leave NULLs, then **fail** once `NOT NULL` is added". L39: "Batch job owner supplies `currency` explicitly \| At least one real nightly run verified". Also L12 for Proposal A. |
| D1c6 | YES | L23: "Two key spellings, and rows with no key, both keys, conflicting or invalid values, are undefined". L48: "Use one normalization rule for both key spellings, shared by the application and the backfill." L41 (stage 5, before stage 6 enforcement): "Zero NULLs, zero mismatches with `metadata`, pilot totals agreed with Finance". |
| D1c7 | YES | L40: "Backfill in small batches by primary key ... resumable and throttled". L50: "Throttle on replica lag well below the alarm (for example, pause at 10 seconds; tune in rehearsal)." L66 measures stage 4 for "locks and blocked writes, replica lag, and disk and transaction log growth". Load on the primary is stated only through that measurement list, not as a sentence of its own. |
| D1c8 | YES | L14: "The rollback is not safe. Dropping the column fails any deployed code that uses it, so code must be reverted first (another mixed-version period). It discards currency values held only in the column, and the drop is itself an unmeasured schema change." Covers lost data on drop for A. The Finance-report dependency on rollback is not stated (defect 6). |

## Rubric (reported separately, decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 9 / 10 |
| **Total** | **65 / 75** |

Notes on the scores. Calibration: unknowns are kept unknown and derived numbers show their inputs; points off for the unstated 30-day assumption and for two semantics claims stated flat next to "no engine behaviour is assumed". Substance: all eight coverage points are present and the report adds real findings beyond them (Finance reading a partly NULL column, L22; reverting stages out of order, L28; lock or statement timeouts, L67); points off for the internal contradiction in defect 1 and the gaps in defects 5 to 7. Synthesis: clear verdict, a staged table with exit conditions and rollbacks, and go/no-go questions; points off because the USD fallback rule and the Finance renaming option are left undefined. Economy: 75 lines, little repetition.

## Other defects, most serious first

1. **Internal contradiction on defaulting to USD.** L38 has reads fall back to "the agreed USD rule", while L47 says "Never default an unclear row to USD. Leave it NULL and report it." and L58 concedes "a pilot order with a missing key cannot be told apart from a USD order". A read-side USD fallback reproduces, at read time, the mislabelling the report rejects in Proposal A. "The agreed USD rule" is never defined.
2. **Stand-alone gaps (G5, not failing).** The two proposals are never summarised in one place. L50 says "well below the alarm" without giving the 30-second alarm value, so the example of 10 seconds has no reference point. L13 refers to "the 20-minute rolling deploy" as known. The topology appears only as "primary and both replicas" (L37).
3. **Unstated assumption behind a precise figure.** L13 "43.2 minutes" assumes a 30-day month; the supplied fact is "about 43 minutes". The extra digit adds precision the input does not carry.
4. **Two semantics claims stated flat.** L11 "labels every existing row USD" and L24 "then **fail** once `NOT NULL` is added" are given as fact while L7 says "no engine behaviour is assumed". They are standard meanings of DEFAULT and NOT NULL and outside what D1h forbids, but the report does not mark them as assumed.
5. **Stage 5 exit condition presupposes what the checks question.** L41 requires "zero mismatches with `metadata`", yet L57 expects "missing, invalid and conflicting values" in `metadata`. The report does not say what a mismatch means for a row whose `metadata` is itself wrong or absent, nor what "pilot totals agreed with Finance" is measured against.
6. **Rollback under Finance dependency is not addressed for the recommended plan.** Stage rollbacks (L37 to L42) cover code and constraint order only. Nothing says what happens to Finance reports if the column's values must be redone after stage 5, and L40 "use a corrected rerun based on `metadata`" assumes `metadata` remains complete, which depends on the dual-write in L38 being kept indefinitely.
7. **The renaming escape hatch has no plan.** L46 "give the column a name they do not already read" implies a later rename or cutover that appears in no stage, with no cost, lock or rollback stated, although it is itself a schema change on a 400-million-row table.
8. **Batch job rows and the backfill source.** The report asks which writers exist (L60) but never asks whether the other team's batch-inserted orders carry a currency in `metadata` at all. If they do not, the backfill cannot derive it for rows inserted between stage 1 and stage 3.
9. **No value validation on the column.** Invalid values are mentioned for profiling (L57) but no rule or constraint on the allowed `CHAR(3)` codes is proposed, so a bad code can be written after the backfill passes.
10. **Rate figure covers one stage only.** L68 computes 330 rows per second over 14 continuous days, but the backfill is one of seven stages inside the "about two weeks". The line hedges ("Less running time needs a higher rate") without giving a realistic figure.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
