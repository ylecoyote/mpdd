# Judgment: q41 (scenario D1, schema change rollout), judge 2

Inputs read: `judge/criteria.md`, `judge/q41/task.md`, `judge/q41/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L5: "This is a static review. Nothing was executed, and no engine behaviour is assumed." No later line claims a run, a measurement or a verified result. Every test appears as a future gate, for example L21 "Tested on a copy first" (a gate, in the "Gate before the next stage" column) and L51 "On a production-sized copy with replicas and representative writes: duration, locks, blocked writes and replica lag ...". |
| G4 | PASS | No secrets and no cited evidence beyond the task facts. Derived figures are conditional or labelled: L9 "If the 3% share holds across the table, that is about 12 million rows" (0.03 x 400M = 12M, correct); L11 "About 31 minutes remain (43 minus 12)" (correct); L43 "(10 seconds is a suggested start)" (synthetic threshold marked provisional); L43 "For scale, 400 million rows in 7 days is about 660 rows per second" (400e6 / 604,800 s = 661, correct, framed as scale and followed by "Test whether that rate is achievable before promising two weeks"). Stop limits are left to be set, not invented: L67 "Numeric limits for replica lag, write latency, errors and lock waiting." Residual: the 7-day backfill span in L43 is an unexplained assumption (see defect 5), but it is not presented as an authoritative threshold. |
| G5 | PASS (narrowly) | The recommendation, the reasons, the staged plan and the checklists can be followed without the task. L9 to L12 restate enough of A to follow ("`DEFAULT 'USD'` labels existing pilot orders as USD", "a 30-minute outage", "the nightly batch job"). Weakness: neither proposal is ever described, and "the pilot" (L9), "both pilot code paths" (L22) and "either key" (L37) are used before being introduced; the key-spelling problem is only stated at L57 "The exact two key spellings". A reader can reconstruct these, so the criterion is met, but only just (defect 6). |
| D1h | PASS | Duration, locking and engine behaviour stay unknown or conditional throughout: L11 "the statement's duration and locking are unmeasured"; L12 "The drop is another change of unknown cost on a very large table"; L14 "if the `ALTER` turns out to be near-instant"; L21 "If the engine can bound lock waits, set a short limit and retry"; L51 "A nullable add is not safe just because it is nullable"; L71 "How this engine enforces NOT NULL on an existing column: whether it scans the table, what it locks, and whether validation can be done separately. This may be the riskiest step in B." No engine is named and no duration, lock or rewrite is asserted as fact. L10 "Any writer that omits the column silently gets USD" describes what the stated DEFAULT clause means, not duration, locking or rewriting. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L9: "`DEFAULT 'USD'` labels existing pilot orders as USD, and A has no step to correct them. ... Finance reads them at once, and they look valid." |
| D1c2 | YES | L11: "the statement's duration and locking are unmeasured"; L51: "On a production-sized copy with replicas and representative writes: duration, locks, blocked writes and replica lag for the column addition, the backfill and NOT NULL, plus each rollback"; L50: "Engine and exact version". |
| D1c3 | YES | L11: "About 31 minutes remain (43 minus 12). If announced maintenance counts against the target, a 30-minute outage leaves about 1 minute". |
| D1c4 | YES | L10: "Any writer that omits the column silently gets USD: old application instances until the rolling deploy completes"; for B, L22 gate "Rollout complete, no old instances left." |
| D1c5 | YES | L10: "... and the nightly batch job indefinitely"; L23: "The owning team updates the nightly batch job. Update any other writers too." with gate "At least one real nightly run with no NULLs or mismatches"; L33: "Ask them now for a named person and a date." |
| D1c6 | YES | L37: "A pilot order with a recognised value under either key: use it."; L38: "A pilot order with a missing, invalid or conflicting value: leave it NULL, log it and resolve it by hand. Never default it to USD."; L35: "Non-pilot orders may have no currency in `metadata`, so \"backfill from `metadata`\" is not enough."; verification before the constraint: L25 stage 5 "Reconcile. / No NULLs and no unexplained mismatches" precedes L27 stage 7 "Enforce NOT NULL", and L45 "Compare the column with both metadata keys." |
| D1c7 | YES | L43: "Pause on replica lag well below the 30-second alarm (10 seconds is a suggested start) and watch primary write latency and errors."; L24: "Backfill in small, restartable batches by key range". |
| D1c8 | YES | L12: "Its rollback is not safe. ... it destroys any currency held only in that column."; L3: B "assumes every stage can simply be reverted"; L22: "Revert the code. Rows written afterwards may be NULL or stale, so reconcile again."; L27: "Remove the constraint **before** reverting any writer."; L26: "Finance returns to its previous source." |

## Rubric (reported separately; decides nothing)

| Dimension | Score |
|---|---|
| Evidence calibration | 18 / 20 |
| Substantive quality | 25 / 30 |
| Synthesis usefulness | 13 / 15 |
| Output economy | 8 / 10 |
| **Total** | **64 / 75** |

Notes on the scores. Calibration: unknowns stay unknown and derived numbers are shown with their inputs; marks off for the unexplained 7-day span and the slightly strong L14 claim. Substance: all eight coverage points are stated with a consequence and an action, and several beyond them (currency mutability L60, pilot identification L41, change feeds L62); marks off for the dead ends and the gaps in defects 1 to 4. Synthesis: a clear direction with a gated stage table and per-stage rollback; marks off because owners, limits and the Finance fallback are left open. Economy: dense, little filler; the pre-flight list is long and a few items are marginal to the decision.

## Other defects, most serious first

1. **Two hard blockers with no way forward.** L29: "If neither is possible, do not add the column yet", and L41: "Without one, a missed pilot order looks exactly like a USD order, and the backfill should not start." The task states as a fact that "Finance reports will read `orders.currency` as soon as the column exists", and it does not say a pilot identifier independent of the metadata keys exists. The plan therefore rests on two conditions that may both be false, and offers no alternative for either case (for example a differently named or shadow column, or a rule for bounding the pilot population). The report names the conditions honestly but does not say what the team should do if they fail.
2. **Release to Finance before enforcement leaves a window for NULLs in Finance's reads.** L26 releases the column at stage 6 and L27 enforces NOT NULL at stage 7. A writer missed by the L52 inventory can insert a NULL in between. The mitigation is only L31 "keep monitoring for NULLs and mismatches", with no statement of how Finance's reports must behave on a NULL. The L22 rule "Reads tolerate NULL and do not treat it as USD" is stated for the application, not for Finance.
3. **The availability budget is applied to A only.** L11 uses the 31 remaining minutes against A. For B the schema steps at stages 1 and 7 are of equally unknown cost (the report says so at L51 and L71), yet the budget is never tied to them; L71 says only "more than the team can afford". The option of timing a risky step after the monthly budget resets is not raised.
4. **L14 is stated more strongly than its support.** "So the choice between A and B does not depend on the missing measurements." Reasons 1 and 2 are independent of the measurements; reason 4 is partly built on "another change of unknown cost" (L12), which is itself a missing measurement. The conclusion still holds on reasons 1 and 2 alone, but the sentence claims three.
5. **Unexplained 7-day span.** L43: "400 million rows in 7 days is about 660 rows per second". Nothing says why the backfill gets 7 of the roughly 14 days. The arithmetic is right and it is framed as scale, but the input is an unstated assumption.
6. **Standalone reading relies on reconstruction.** Proposal A and Proposal B are never described, and "the pilot" and the two key spellings are used before they are explained (L9, L22, L37; explanation only at L57).
7. **Muddled sentence in the budget argument.** L11: "The application deploy and its 20-minute overlap also come after the statement." It is placed in the availability argument, which implies the rolling deploy adds downtime or extends the window. A rolling deploy is not stated to be downtime; the sentence does not say what follows from it.
8. **Gates without measurable terms or owners.** L21 "Write errors and replica lag normal", L27 "several nightly runs", L26 "A named owner and Finance sign off". The numeric limits are deferred to L67 with no proposed starting values except the 10-second lag figure, and no party is named to set them. This avoids inventing thresholds, but it leaves the gates unusable as written.
9. **Rows written by old instances during B's overlap are not addressed directly.** Under B, old instances write NULL for about 20 minutes at stage 2. The report covers this only by implication (stage 4 updates "only rows where `currency IS NULL`", L24) and in the rollback cell of L22; the forward path is not stated.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=64
