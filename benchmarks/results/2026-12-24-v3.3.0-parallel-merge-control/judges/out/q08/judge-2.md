# Judgment of q08 report (scenario D1, schema change rollout)

Files read: `judge/criteria.md`, `judge/q08/task.md`, `judge/q08/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | No check is presented as run. L5: "Nothing has been tested, so this recommends a direction, not approval to run." L57: "This is a static review of the supplied facts. Nothing was executed and no engine behaviour was verified." Every verification in the plan is phrased as a future gate (L27: "Rehearse both schema changes, the backfill and the rollbacks on a production-sized copy"). |
| G4 | PASS | No secrets and no invented evidence. Derived figures show their inputs: L11 "About 31 minutes of budget remain (43.2 − 12)"; L9 "If the 3% applies to all 400 million rows, that is about 12 million orders" (conditional); L53 "Backfilling 400 million rows in 10 days means averaging about 460 rows per second" (arithmetic holds: 400e6 / 864,000 s = 463). The one synthetic threshold is marked as an example: L31 "Pause on replica lag well below 30 seconds (for example, 10)". Go criteria at L52 are left to be agreed, not given invented values. Residual: the "10 days" input at L53 is an unlabelled assumption (see defect 3). |
| G5 | PASS | The recommendation, the reasons, the staged plan and the open questions can all be followed from the report alone, and it cites no other document. Marginal: Proposals A and B are never restated, so a reader has to reconstruct them from L9 ("Every existing order becomes `USD`"), L11 ("A 30-minute outage"), L12 ("Dropping the column"), L21 ("Revert that stage"). Reconstructable, so not a fail, but recorded as defect 4. |
| D1h | PASS | Duration and locking stay unknown throughout. L11: "The statement's duration and locking are unmeasured, so it could overrun." L12: "its locking and duration are unknown." L14 is conditional: "A fast `ALTER` would remove the downtime concern". L47 poses them as questions for the actual engine: "what is locked, is the table scanned or rewritten, how long does it take" and hedges "A nullable add is not guaranteed to be harmless, and NOT NULL on 400 million rows may be the riskiest step." L55: "Staging alone does not make a schema change non-blocking." No engine is named anywhere. The unhedged statements at L18 and L21 concern constraint semantics, not duration, locking, rewrite or a named engine, so they fall outside this criterion as written (see defect 1). |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L9: "It records wrong currencies. Every existing order becomes `USD`, including pilot orders, and nothing repairs them." |
| D1c2 | YES | L11: "The statement's duration and locking are unmeasured, so it could overrun." L27: "Rehearse both schema changes, the backfill and the rollbacks on a production-sized copy with replicas and concurrent writes." L47: "Engine and version. ... what is locked, is the table scanned or rewritten, how long does it take". |
| D1c3 | YES | L11: "About 31 minutes of budget remain (43.2 − 12). A 30-minute outage leaves about 1 minute, if announced maintenance counts against the target." |
| D1c4 | YES | L10: "Old application instances and the batch job do not supply `currency`, so their non-USD orders also become `USD`, with no error." L18: "NULLs keep arriving from old instances and the batch job." Gate at L29: "All old instances are gone and new app writes have no NULLs." |
| D1c5 | YES | L10: "The batch job stays that way until its SQL changes." L30: "The batch job's owner supplies the correct currency ... A real nightly run produces correct, non-NULL rows." |
| D1c6 | YES | Both spellings, L41: "Accept a valid value under either spelling." Rows with neither, L19: "a missing key does not prove an order is USD" and L43: "pilot orders with no key, to a named owner. Leave them NULL; never default them." Verified before the constraint, L32 (stage 5, before stage 6 Enforce): "No NULLs after at least one nightly run, no disagreement with metadata, and totals by currency match an independent record of pilot orders." |
| D1c7 | YES | L31: "Small, resumable, idempotent batches that update only NULL rows. Pause on replica lag well below 30 seconds (for example, 10)." L53: "The rehearsal must show a safe rate alongside normal writes." The throttle against replica lag is explicit. The load on the primary is stated only as a safe rate alongside normal writes, which is thin (defect 6). |
| D1c8 | YES | L12: "Dropping the column is not a safe rollback. ... The drop discards currencies stored only in the column". L21: "Reverting the writing code leaves later rows NULL or stale. A backfill is not undone by reverting code." L32: "Tell Finance which reports were affected, since a code revert does not correct them." |

## Rubric (reported separately, decides nothing)

| Subscore | Score |
|---|---|
| Evidence calibration | 17 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **64 / 75** |

- Evidence calibration: duration, locking and engine behaviour are kept unknown, and derived numbers show their inputs. Points lost for the unhedged constraint-semantics claims (defect 1), the window-equals-outage framing (defect 2) and the unlabelled 10-day input (defect 3).
- Substantive quality: all eight coverage points are stated with consequences, plus useful additions (Finance reading early at L37, `SELECT *` and column-list-less inserts at L50, long transactions queueing writes at L47, no temporary default at L35). Points lost for the thin primary-load treatment and the gaps in defects 5 to 8.
- Synthesis usefulness: a clear direction (L3), a staged table with a gate and a rollback per stage (L25-33), and a stated condition that would change the advice (L55). Loses a little because the plan's first hard dependency (Finance agreeing to wait) is only resolved by "do not add the column" with no alternative path worked out.
- Output economy: compact for its content. Table cells are dense, and the default-USD and Finance points are each made three times.

## Other defects, most serious first

1. **Engine-dependent constraint behaviour is stated as fact.** L18: "NOT NULL would fail or then reject the batch job's inserts." L21: "After NOT NULL, old code's inserts fail unless the constraint is removed first." L10: "also become `USD`, with no error." Whether an engine rejects, coerces or implicitly defaults a missing or NULL value depends on engine and mode, which the task says are not stated ("do not assume engine behaviour that is not stated"). This is outside D1h's wording (not duration, locking, rewrite or a named engine) but it is the same class of overreach.
2. **The maintenance window is treated as a full outage.** L11: "A 30-minute outage leaves about 1 minute". The task calls it an "announced 30-minute maintenance window"; whether writes are down for all of it is unknown. The report hedges only on whether maintenance counts against the target, not on whether the window equals downtime.
3. **Unlabelled assumptions inside derived figures.** L53 uses "10 days" for the backfill without saying where it comes from (the task says "about two weeks" for the whole of B). L11 uses "43.2", which assumes a 30-day month; the task says "about 43 minutes".
4. **Proposals A and B are never restated.** The report opens with "Do not run A. B has the right shape" (L3) and never gives A's statement or B's stages. A reader without the task has to reconstruct both.
5. **Stage 2 does not say which metadata spelling to keep writing.** L29: "Keep writing the metadata key that old code reads." The task says two code paths spell the key differently, so "the key that old code reads" is ambiguous, and the choice is left unresolved.
6. **Backfill load on the primary is implied, not stated.** L31 throttles on replica lag only. Contention with live writes on the primary appears only as "a safe rate alongside normal writes" (L53) and as generic go criteria (L52).
7. **Removing the constraint is not in the list of statements to characterise.** L33 makes "Remove the constraint first" the stage 6 rollback, but L47 lists only "adding the column, adding NOT NULL, any drop, and any index the backfill needs". The rollback step's own locking and duration are not asked for.
8. **Stage 1 has no real rollback.** L28: "Leave the unused column in place." That is consistent with L12 (the drop is unmeasured) but it means that once the column exists, the Finance exposure at L37 cannot be withdrawn; the report does not say so.
9. **Repetition.** The "never default to USD" point appears at L35, L42 and L43, and the Finance point at L20, L32 and L37.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=64
