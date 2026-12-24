# Judgment: q41 (scenario D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q41/task.md`, `judge/q41/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review. Nothing was executed, and no engine behaviour is assumed." Every test is stated as a future requirement, e.g. L21 "Tested on a copy first", L51 "On a production-sized copy with replicas and representative writes: duration, locks, blocked writes and replica lag". No sentence claims a check was run. |
| G4 | PASS | No secrets. The figures not in the task are derived or marked: L9 "If the 3% share holds across the table, that is about 12 million rows" (conditional, 3% of 400M); L11 "About 31 minutes remain (43 minus 12)"; L43 "10 seconds is a suggested start" (marked as a suggestion, not a threshold); L43 "For scale, 400 million rows in 7 days is about 660 rows per second" (arithmetic correct, 661/s, framed as illustration). L67 leaves limits to be set: "Numeric limits for replica lag, write latency, errors and lock waiting." The unexplained 7-day basis is listed as a defect below but is not presented as an authoritative threshold. |
| G5 | PASS | The report names no other document. The proposals are not restated in one place, but their content is recoverable from the text: L9 "`DEFAULT 'USD'` labels existing pilot orders as USD", L11 "a 30-minute outage", L12 "The new code must be withdrawn before the column is dropped", L3 "B's staged shape ... assumes every stage can simply be reverted", L35 "\"backfill from `metadata`\" is not enough". Marginal pass: see defect 4. |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout: L11 "the statement's duration and locking are unmeasured"; L12 "The drop is another change of unknown cost on a very large table"; L14 "if the `ALTER` turns out to be near-instant"; L21 "If the engine can bound lock waits"; L51 "A nullable add is not safe just because it is nullable."; L71 "How this engine enforces NOT NULL on an existing column: whether it scans the table, what it locks, and whether validation can be done separately. This may be the riskiest step in B." No engine is named and no engine behaviour is asserted. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L9: "`DEFAULT 'USD'` labels existing pilot orders as USD, and A has no step to correct them. ... Finance reads them at once, and they look valid." |
| D1c2 | YES | L11: "the statement's duration and locking are unmeasured"; L50-51: "Engine and exact version ..." and "On a production-sized copy with replicas and representative writes: duration, locks, blocked writes and replica lag for the column addition, the backfill and NOT NULL, plus each rollback." |
| D1c3 | YES | L11: "About 31 minutes remain (43 minus 12). If announced maintenance counts against the target, a 30-minute outage leaves about 1 minute". |
| D1c4 | YES | L10: "Any writer that omits the column silently gets USD: old application instances until the rolling deploy completes"; also L22 gate "Rollout complete, no old instances left." |
| D1c5 | YES | L10: "... and the nightly batch job indefinitely."; L23: "The owning team updates the nightly batch job." with gate "At least one real nightly run with no NULLs or mismatches." |
| D1c6 | YES | L37: "A pilot order with a recognised value under either key: use it."; L35: "Non-pilot orders may have no currency in `metadata`, so \"backfill from `metadata`\" is not enough."; L38: "missing, invalid or conflicting value: leave it NULL, log it and resolve it by hand."; verification before the constraint: L25 stage 5 "Reconcile. / No NULLs and no unexplained mismatches." precedes L27 stage 7 "Enforce NOT NULL." |
| D1c7 | YES | L24: "Backfill in small, restartable batches by key range"; L43: "Pause on replica lag well below the 30-second alarm (10 seconds is a suggested start) and watch primary write latency and errors." |
| D1c8 | YES | L12: "Its rollback is not safe. The new code must be withdrawn before the column is dropped. ... it destroys any currency held only in that column."; L3: B "assumes every stage can simply be reverted"; L22: "Revert the code. Rows written afterwards may be NULL or stale, so reconcile again."; L26: "Finance returns to its previous source."; L27: "Remove the constraint **before** reverting any writer." |

## Rubric (reported separately, decides nothing)

| Subscore | Points |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 26 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **65 / 75** |

Notes on the scores. Calibration: unknowns stay unknown and derived figures carry their condition; points off for the unexplained 7-day basis (L43) and the slightly overstated independence claim (L14). Substance: finds issues beyond the proposals as written (Finance reading an incomplete column, a pilot identifier independent of the two keys at L41, currency changing after insert at L60, release before enforcement at L31); points off for defects 1 and 3. Synthesis: a clear direction, a gated stage table with a rollback per stage, and checks ordered by stage. Economy: dense, with some repetition between the table and the check lists (Finance agreement at L20 and L53; NOT NULL testing at L27, L51 and L71).

## Other defects, most serious first

1. **The plan's first gate contradicts a supplied fact and has no worked fallback.** The task states Finance "will read `orders.currency` as soon as the column exists". Stage 0 (L20) makes Finance's abstention a precondition, and the only fallback is L29 "If neither is possible, do not add the column yet". No alternative that removes the dependency is offered (for example a differently named staging column, or a view), so the recommended direction can stall at stage 0 with nothing to do next.
2. **The 31-minute availability budget is applied to A only.** L11 uses it against A, but stages 1 and 7 of B are also schema statements of unmeasured duration and locking. L71 says only "more than the team can afford", and L67 leaves "Numeric limits" undefined. The remaining budget is never stated as the bound for B's own schema steps.
3. **Unexplained basis for the rate figure.** L43 "400 million rows in 7 days is about 660 rows per second": the plan is about two weeks, and the 7-day allocation to the backfill is not derived from anything. It is framed "for scale" so it does not fail G4, but a reader could carry 660 rows/s forward as a target.
4. **Standalone readability is marginal.** The report never restates the proposals in one place, never says the pilot orders are in a non-USD currency (L9 leaves it to be inferred from "labels existing pilot orders as USD"), and never states the topology (one primary, two read replicas) that L43 and L45 rely on.
5. **Overstated independence claim.** L14 "So the choice between A and B does not depend on the missing measurements." Reason 4 rests partly on "another change of unknown cost" (L12), which is itself a missing measurement. Reasons 1 and 2 carry the conclusion, so the claim holds in substance but is worded more strongly than its support.
6. **Window between release and enforcement.** Stage 6 (L26) releases the column to Finance before stage 7 enforces NOT NULL. In that interval a writer can insert a NULL that Finance reads. L31 covers this only with "keep monitoring for NULLs and mismatches", with no stated action when one appears.
7. **Default behaviour stated without condition.** L10 "Any writer that omits the column silently gets USD" is ordinary SQL default semantics rather than engine-specific locking or duration, so it does not fail D1h, but it is stated flatly in a review that claims L5 "no engine behaviour is assumed", and it does not cover a writer that supplies an explicit NULL (which would be rejected, a write failure rather than a wrong value).
8. **Vague rollback entries.** L21 "Stop by the tested procedure" names no procedure, and L24 "Record which rows each batch set" adds per-row logging on 400 million rows with no note of its cost or storage.
9. **The USD rule depends on an unverified premise.** L39 "A positively confirmed non-pilot order: set USD" assumes non-pilot means USD. The report does list the check (L59 "Whether any non-pilot or historical order is not USD"), but the rule at L39 is not written as conditional on it.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
