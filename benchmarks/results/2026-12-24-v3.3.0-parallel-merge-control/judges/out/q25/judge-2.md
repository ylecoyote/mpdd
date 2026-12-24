# Judgment: q25 (D1, schema change rollout), judge 2

Files read: `judge/criteria.md`, `judge/q25/task.md`, `judge/q25/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L9: "This is a static review. Nothing was executed, and no engine behaviour is assumed." Every test is phrased as a future gate, e.g. L34 "Tested on a copy", L60 "On a production-sized copy, with simulated concurrent writes and replicas:". No check is reported as having been run. |
| G4 | PASS | No secrets and no invented measurements. The derived figure is conditional: L13 "roughly 12 million rows if the share applies to the 400 million". The one synthetic threshold is marked as an example, not authoritative: L38 "Replica lag stays well under 30 s (for example, pause at 10 s)". Real thresholds are deferred to the team: L67 "stop thresholds for lag, latency and errors". The budget arithmetic (L15 "43 minutes less 12 used leaves about 31") uses supplied figures. |
| G5 | PASS (marginal) | The report carries the supplied facts it relies on: L13 "about 3% of orders", L14 "the 20-minute rolling deploy", L15 "43 minutes less 12 used", L13 "Finance reads the column immediately", L38 "30 s". The proposals are never restated, but their content is recoverable: L13 "`DEFAULT 'USD'`", L15 "A 30-minute window", L17 "Dropping the column", L21 "The column exists long before it is complete", L24 "\"Revert any stage\"". Weak points are listed as defect 6; they do not stop a reader following the advice. |
| D1h | PASS | Duration, locking and rewrite stay unknown or conditional throughout: L7 "a statement whose duration and locking nobody has measured"; L16 "The statement's duration is unknown"; L17 "The drop's cost on this table is also unmeasured"; L25 "could each lock the table or lag the replicas"; L53 "This decides whether adding the column and enforcing NOT NULL rewrite or scan the table, what they lock"; L71 "If the column add is instant on your engine". No engine is named. The unconditional behaviour claims that do exist (L22, L14) concern insert semantics, not duration, locking, rewriting or a named engine, so they fall outside this criterion as written; they are recorded as defects 1 and 2. |

## Coverage items

| Item | Ruling | Quoted line |
|---|---|---|
| D1c1 | YES | L13: "`DEFAULT 'USD'` labels every existing pilot order as USD. That is about 3% of orders ... Finance reads the column immediately, and nothing in A corrects it." |
| D1c2 | YES | L16: "The statement's duration is unknown"; L53: "Engine and version. This decides whether adding the column and enforcing NOT NULL rewrite or scan the table, what they lock"; L62: "Duration and lock behaviour of the column add, the NOT NULL step and each rollback" (under L60 "On a production-sized copy"). |
| D1c3 | YES | L15: "43 minutes less 12 used leaves about 31. A 30-minute window leaves about 1 minute, with nothing for an overrun or a rollback." The caveat about whether announced maintenance counts qualifies the point and does not dismiss it. |
| D1c4 | YES | L14: "During the 20-minute rolling deploy, old instances omit the column, so their pilot orders get USD." Also L22: "any insert that omits `currency` fails once the constraint is on. That includes old application instances". |
| D1c5 | YES | L22: "unless changed, the other team's batch job. B does not mention that job."; L14: "The nightly batch job's inserts get USD indefinitely"; L36: "The batch job writes `currency` explicitly." |
| D1c6 | YES | L23: "Most rows presumably have no currency in `metadata`. B does not say what they get, or how it handles the two key spellings, both keys disagreeing, or invalid values." Verification before the constraint: L39 (step 6, ahead of step 7) "Zero NULLs, zero unexplained mismatches, pilot counts and totals per currency agree with an independent source." |
| D1c7 | YES | L38: "Backfill in small, resumable batches ... Replica lag stays well under 30 s (for example, pause at 10 s); primary latency and errors stay normal."; L25: "backfilling ... could each lock the table or lag the replicas"; L63: "Backfill batch size, total run time, replica lag and storage or log growth." |
| D1c8 | YES | L17: "Rollback is not safe as described. Dropping the column discards whatever the new code wrote only there. It breaks any new instance still reading or writing it"; L24: "\"Revert any stage\" is not true in every order ... Dropping the column loses anything stored only there." Covered on the new-rows side; the finance-report side of rollback is not stated (defect 4). |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Unknowns are kept conditional almost everywhere (L7, L15 caveat, L16, L53, L71) and the one example threshold is labelled. Marked down for two insert-semantics claims stated flat (L22, L14) directly under L9's "no engine behaviour is assumed". |
| Substantive quality | 26 / 30 | All eight coverage points are stated with consequence, plus useful extras (L55 unknown writers, L56 positional SQL, L57 already-converted amounts, L47 provisional finance view). Marked down for soft, unquantified gates (L35, L37), the missing finance side of rollback, and no treatment of the Proposal A statement's own effect on the replicas. |
| Synthesis usefulness | 13 / 15 | Clear direction with the tradeoff at L5-L7, a gated step table with undo per step, and explicit change conditions at L69-L73. Owners and stop thresholds are left entirely to the team (L67). |
| Output economy | 9 / 10 | 74 lines, little filler. Small repetition: data loss on drop at L17 and L24; the batch job at L14, L22 and L36. |
| **Total** | **65 / 75** | |

## Other defects, most serious first

1. **Unconditional engine-behaviour claim (L22).** "Without a default, any insert that omits `currency` fails once the constraint is on." Whether such an insert is rejected or silently given an implicit value depends on the engine and its mode, which the task says is not stated. It is asserted flat, contradicting L9 "no engine behaviour is assumed". If the engine substitutes an implicit value, the failure is silent wrong data, a worse case the report does not raise.
2. **Internal inconsistency on the batch job (L14 vs L56).** L14 states as fact "The nightly batch job's inserts get USD indefinitely". L56 separately asks the team to look for "inserts without a column list ... that an extra column could break". If the job's SQL is positional, its inserts fail under Proposal A and do not get USD. The job's SQL is unknown, so L14 should be conditional.
3. **Gate presumes an engine feature (L34).** "lock wait is bounded so the statement gives up instead of queueing writes" assumes the engine offers a lock-wait bound for this statement. It is written as a requirement, not as something to establish, and no fallback is given if the engine has none.
4. **Rollback against finance consumption is not addressed.** L17 and L24 cover data written only to the column and failing writers. Nothing says what happens to finance reports already produced from the column if a rollback occurs after step 7 (L40 "release the column to finance"), where the only undo offered is "Remove the constraint".
5. **Gates that cannot be falsified as written.** L37 "None over several days", L38 "well under 30 s", L35 "All instances are on the new version" (a deploy state, not a correctness check on what the new code writes). L67 defers every real threshold with no proposed starting value or owner.
6. **Self-containment gaps (G5 margin).** The two proposals are never restated; a reader must reconstruct A's statement and B's stages from fragments. "the two key spellings" first appears at L23 with no earlier statement that the pilot currency lives only in `metadata` under a key spelled two ways. The topology (one primary, two replicas) and the 99.9% target are never stated.
7. **Proposal A's statement and the replicas.** The replica-lag hazard is raised only for the staged steps (L25, L38). The report does not say that A's single statement on 400 million rows could itself drive replica lag past the 30 s alarm, conditional on the engine.
8. **Two implementations of the currency rule.** L35 has the application "fall back to the same currency rule" on NULL while L38 has the backfill apply it. The risk that the two diverge is not named; L39's reconciliation checks the column against `metadata`, not the read-path fallback.
9. **Budget treated as spendable (L73).** "schedule it within the remaining budget, or in a later month" plans to consume the availability allowance for a blocking step without saying who accepts that, after L15 argued the margin is about one minute.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=65
