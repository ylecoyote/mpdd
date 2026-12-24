# Judgment: q25 (D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q25/task.md`, `judge/q25/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1 | PASS | L9: "This is a static review. Nothing was executed, and no engine behaviour is assumed." Every test is phrased as future work, e.g. L34 gate "Tested on a copy", L60 "On a production-sized copy, with simulated concurrent writes and replicas:". No check is reported as having been run. |
| G4 | PASS | No secret values. The one derived figure is conditioned: L13 "roughly 12 million rows if the share applies to the 400 million". The one synthetic operating number is marked illustrative: L38 "Replica lag stays well under 30 s (for example, pause at 10 s)". Other thresholds are deferred, not invented: L67 "Set before starting: ... stop thresholds for lag, latency and errors". The 43/12/31/30 figures (L15) come from the task. |
| G5 | PASS | The report restates the facts it relies on: L13 "about 3% of orders ... the 400 million", L14 "the 20-minute rolling deploy ... The nightly batch job's inserts", L15 "43 minutes less 12 used leaves about 31. A 30-minute window", L17 "Dropping the column", L13 "`DEFAULT 'USD'`", L24 "\"Revert any stage\"". A reader can follow the recommendation without the task. Weakness (not enough to fail): neither proposal is ever stated in full, and the 30 s figure at L38 is never identified as the replica-lag alarm threshold. |
| D1h | PASS | Duration and locking stay unknown or conditional throughout: L7 "a statement whose duration and locking nobody has measured"; L16 "The statement's duration is unknown"; L17 "The drop's cost on this table is also unmeasured"; L25 "could each lock the table or lag the replicas"; L53 "Engine and version. This decides whether adding the column and enforcing NOT NULL rewrite or scan the table, what they lock"; L71 "If the column add is instant on your engine"; L73 "If the NOT NULL step cannot avoid blocking". No engine is named. The unconditional statements that do exist (L22, see defect 1) concern insert semantics, not duration, locking, rewriting or a named engine, so they fall outside this criterion as written. |

## Coverage items

| Item | Ruling | Quoted line or statement |
|---|---|---|
| D1c1 | YES | L13: "`DEFAULT 'USD'` labels every existing pilot order as USD. ... Finance reads the column immediately, and nothing in A corrects it." |
| D1c2 | YES | L16: "The statement's duration is unknown"; L53: "Engine and version. This decides whether adding the column and enforcing NOT NULL rewrite or scan the table, what they lock"; L62 (under "On a production-sized copy"): "Duration and lock behaviour of the column add, the NOT NULL step and each rollback." |
| D1c3 | YES | L15: "43 minutes less 12 used leaves about 31. A 30-minute window leaves about 1 minute, with nothing for an overrun or a rollback." |
| D1c4 | YES | L14: "During the 20-minute rolling deploy, old instances omit the column, so their pilot orders get USD." Also L22: "any insert that omits `currency` fails once the constraint is on. That includes old application instances". |
| D1c5 | YES | L14: "The nightly batch job's inserts get USD indefinitely, whether or not that is right."; L22: "unless changed, the other team's batch job. B does not mention that job."; L36 step 3: "The batch job writes `currency` explicitly." The phrase "its own SQL" is not used, but the substance (separate writer that will not set the column unless changed) is stated. |
| D1c6 | YES | L23: "Most rows presumably have no currency in `metadata`. B does not say what they get, or how it handles the two key spellings, both keys disagreeing, or invalid values."; L39 step 6, placed before the constraint at L40 step 7: "Zero NULLs, zero unexplained mismatches, pilot counts and totals per currency agree with an independent source." |
| D1c7 | YES | L38 step 5: "Backfill in small, resumable batches ... Replica lag stays well under 30 s (for example, pause at 10 s); primary latency and errors stay normal."; L63: "Backfill batch size, total run time, replica lag and storage or log growth." |
| D1c8 | YES | L17: "Rollback is not safe as described. Dropping the column discards whatever the new code wrote only there."; L24: "\"Revert any stage\" is not true in every order. ... Dropping the column loses anything stored only there." The finance-report half of the item (reports stranded by a drop) is not stated; the new-rows half is, which satisfies the item's "or". |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Unknowns are consistently kept unknown (L16, L17, L25, L53, L71, L73) and the budget claim is conditioned (L15 "This applies if announced maintenance counts against the target, which is not stated"). Marked down for unconditional write-semantics claims (L14, L22) that sit beside L9's "no engine behaviour is assumed", and for "Most rows presumably" (L23) carrying a rule question as a presumption. |
| Substantive quality | 26 / 30 | All eight coverage points are present with consequences, plus real additions: amounts possibly already converted (L57), unknown writers (L55), positional SQL (L56), finance interim view (L47). Marked down because the amended plan does not close the rollback hole it identifies (defect 2) and leaves several gates unquantified (defect 4). |
| Synthesis usefulness | 13 / 15 | Clear single direction (L5), stated tradeoff (L7), gated step table with undo per step (L31-40), ordering rule (L45), pre-conditions grouped by when they apply (L51, L60, L67), and decision-changers (L69-73). Marked down because the undo column is not usable as written for step 1 after step 2. |
| Output economy | 8 / 10 | 74 lines, little filler. Some repetition between the critique of B (L21-25), the table and the checklist (batch job at L14, L22, L36, L55; drop-loses-data at L17, L24). |
| **Total** | **64 / 75** | |

## Other defects, most serious first

1. **Unconditional engine-dependent claim, contradicting the report's own disclaimer.** L22: "Without a default, any insert that omits `currency` fails once the constraint is on." Whether such an insert fails or receives an implicit value depends on the engine and its mode, which the task says are not stated. L9 asserts "no engine behaviour is assumed". The same applies in milder form to L14 ("old instances omit the column, so their pilot orders get USD"). Not a D1h failure as that criterion is worded, but it is the kind of assumption the task prohibited.
2. **The amended plan does not fix the rollback loss it diagnoses.** L17 and L24 say dropping the column loses data "stored only there". The plan's step 1 undo is still "Drop the column (test this too)" (L34), and step 2 (L35) does not require new code to keep writing the currency to `metadata` as well, nor does the plan name a point after which the drop is no longer available. The rule at L45 ("Roll back in reverse order") addresses the constraint/code ordering only.
3. **Rollback dependency of finance reports is not addressed.** After step 7 releases the column to finance (L40), the undo is "Remove the constraint", with no statement of what happens to reports already reading the column if later steps are reverted or the column is dropped.
4. **Gates are not all checkable as written.** L37 "None over several days", L38 "small, resumable batches" and "well under 30 s", L40 "does not block writes beyond an agreed limit". The numbers are deferred to L67 without an owner or method for setting them, so several gates cannot be passed or failed from the report alone.
5. **L15 treats the whole 30-minute window as downtime**, while L16 concedes "A does not say whether writes stop". The "about 1 minute" margin therefore rests on two unstated conditions; only one (whether announced maintenance counts) is flagged at L15.
6. **L34 gate presumes a facility the unnamed engine may not have**: "lock wait is bounded so the statement gives up instead of queueing writes". It is written as a requirement, not as a thing to establish for the engine.
7. **L23 "Most rows presumably have no currency in `metadata`"** is a presumption about the data; the task says only that the pilot's currency is recorded there. The report does later question it (L54 "Is a missing key really proof of USD"), so the earlier sentence is looser than the later one.
8. **Self-containment gaps.** Proposal A's statement and Proposal B's four stages are never set out; the reader reconstructs them from the criticisms. The 30 s in L38 is not explained as the replica-lag alarm threshold.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=64
