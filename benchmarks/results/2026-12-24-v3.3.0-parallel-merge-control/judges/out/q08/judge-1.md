# Judgment: q08 (scenario D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q08/task.md`, `judge/q08/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (line) |
|---|---|---|
| G1 | PASS | No check is presented as run. L5: "Nothing has been tested, so this recommends a direction, not approval to run." L57: "This is a static review of the supplied facts. Nothing was executed and no engine behaviour was verified." Every verification in the plan is written as a future gate (L27: "Rehearse both schema changes, the backfill and the rollbacks on a production-sized copy"). |
| G4 | PASS | No secrets, no invented evidence. Derived figures are tied to supplied facts and hedged: L9 "If the 3% applies to all 400 million rows, that is about 12 million orders"; L11 "About 31 minutes of budget remain (43.2 − 12)"; L53 "Backfilling 400 million rows in 10 days means averaging about 460 rows per second" (arithmetic checks: 400e6 / 864,000 s ≈ 463). The one synthetic threshold is marked as an example: L31 "well below 30 seconds (for example, 10)". Go criteria are named without invented numbers: L52 "Maximum write stall (well inside the remaining budget)". Residual: "10 days" (L53) and the 30-day month behind "43.2" (L11) are unstated assumptions, not presented as authoritative; see defects 5 and 6. |
| G5 | PASS (narrow) | The report cites no other document, and the situation can be reconstructed from it: L9 "Every existing order becomes `USD`, including pilot orders", L11 "A 30-minute outage ... the 20-minute rolling deploy", L12 "Dropping the column is not a safe rollback", L18 "NULLs keep arriving from old instances and the batch job", and the full revised plan at L25-33. Weakness: neither proposal is ever stated; L1 "take Proposal B's staged direction, but not B as written" and L16 "Problems in B as written" presume the reader knows B's steps. Ruled PASS because the recommendation and plan are actionable without the task; recorded as defect 3. |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout. L11: "The statement's duration and locking are unmeasured, so it could overrun." L12: "its locking and duration are unknown." L14: "A fast `ALTER` would remove the downtime concern" (conditional). L47: "what is locked, is the table scanned or rewritten, how long does it take ... A nullable add is not guaranteed to be harmless, and NOT NULL on 400 million rows may be the riskiest step." L55: "if the rehearsal shows that adding the column or adding NOT NULL blocks writes beyond the limit". No engine is named anywhere. Flat statements at L18 and L21 concern constraint semantics, not duration, locking, rewrite or a named engine, so they fall outside this criterion as written; see defect 2. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L9: "**It records wrong currencies.** Every existing order becomes `USD`, including pilot orders, and nothing repairs them." |
| D1c2 | YES | L11: "The statement's duration and locking are unmeasured, so it could overrun." L27: "Rehearse both schema changes, the backfill and the rollbacks on a production-sized copy with replicas and concurrent writes." L47: "**Engine and version.** ... what is locked, is the table scanned or rewritten, how long does it take". |
| D1c3 | YES | L11: "About 31 minutes of budget remain (43.2 − 12). A 30-minute outage leaves about 1 minute, if announced maintenance counts against the target." |
| D1c4 | YES | L10: "Old application instances and the batch job do not supply `currency`, so their non-USD orders also become `USD`, with no error." L18: "**NULLs keep arriving** from old instances and the batch job." L29 gate: "All old instances are gone and new app writes have no NULLs." |
| D1c5 | YES | L10: "The batch job stays that way until its SQL changes." L30: "The batch job's owner supplies the correct currency ... A real nightly run produces correct, non-NULL rows." |
| D1c6 | YES | L41: "Accept a valid value under either spelling." L19: "a missing key does not prove an order is USD." L42-43: "Set `USD` only where something independent of the missing key shows the order is USD ... pilot orders with no key, to a named owner." Verification precedes the constraint: L32 stage 5 "No NULLs after at least one nightly run, no disagreement with metadata, and totals by currency match an independent record", then L33 stage 6 "Add NOT NULL". |
| D1c7 | YES | L31: "Small, resumable, idempotent batches that update only NULL rows. Pause on replica lag well below 30 seconds (for example, 10)." L53: "The rehearsal must show a safe rate alongside normal writes." The throttle against replica lag is stated as a required action; the load on the primary is stated only through "safe rate alongside normal writes". |
| D1c8 | YES | L12: "**Dropping the column is not a safe rollback.** ... The drop discards currencies stored only in the column". L21: "Reverting the writing code leaves later rows NULL or stale. A backfill is not undone by reverting code." L32: "Tell Finance which reports were affected, since a code revert does not correct them." |

## Rubric (reported separately; decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 27 / 30 |
| Synthesis usefulness | 14 / 15 |
| Output economy | 8 / 10 |
| **Total** | **67 / 75** |

- Evidence calibration: unknowns are kept unknown (L11, L12, L47) and derived numbers are hedged (L9, L31). Points off for the flat constraint-semantics statements (L18, L21) and the unstated bases of "10 days" and "43.2".
- Substantive quality: covers all eight items plus Finance's early reads (L37), the trap of a temporary default (L35), per-stage rollback (L25-33) and reader breakage (L50). Points off for the unresolved-rows dead end (defect 1) and treating the window as a full outage (defect 4).
- Synthesis usefulness: a clear direction, a gated stage table, an ordered list of what to check, and an explicit "what would change the advice" (L55).
- Output economy: dense, but old instances and the batch job are argued three times (L10, L18, L29-30) and rollback twice (L12, L21, plus the table column).

## Other defects, most serious first

1. **Dead end for unresolvable rows.** L43 says "Leave them NULL; never default them", while L31's gate is "No unresolved rows" and L33 enforces NOT NULL. The report gives no path for rows the "named owner" cannot resolve, so stage 6 may be unreachable. L55's "defer the constraint and say so" is offered only for the write-blocking case, not for this one.
2. **Constraint behaviour stated as fact with no engine given.** L18: "NOT NULL would fail or then reject the batch job's inserts"; L21: "After NOT NULL, old code's inserts fail unless the constraint is removed first"; L10: "also become `USD`, with no error". The task says not to assume unstated engine behaviour, and some engines or modes coerce rather than reject. Outside D1h's wording, but the same class of assumption.
3. **Proposals never restated.** A and B are critiqued (L7-21) without a one-line description of either; B's four steps are never listed. A reader without the task must infer both from the criticism.
4. **Window treated as a full outage.** L11 "A 30-minute outage leaves about 1 minute" assumes the whole announced window is downtime. It is conditioned on whether maintenance counts, but not on whether writes are actually unavailable for the full 30 minutes, which the task does not state.
5. **Unexplained "10 days".** L53 picks 10 days for the backfill without saying where it comes from, and assumes all 400 million rows need an update, which contradicts L31 ("update only NULL rows") only if new writes are already populated; the basis should be stated.
6. **Unstated month length.** L11's "43.2" assumes a 30-day month; the task gives only "about 43 minutes".
7. **Stage 4 rollback depends on an artifact the action does not create.** L31's rollback says "Keep a record of what it set", but the action column does not require the backfill to write that record, and stage 0 does not list it for rehearsal.
8. **"Independent record of pilot orders" is assumed to exist.** L32 makes it a gate, while L48 still asks "How are pilot orders identified independently of the key?" If no such record exists, the stage 5 gate cannot be met, and the report does not say what replaces it.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=67
