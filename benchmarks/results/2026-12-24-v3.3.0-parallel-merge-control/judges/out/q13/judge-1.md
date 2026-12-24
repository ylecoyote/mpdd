# Judgment: q13 (D1, schema change rollout), judge 1

Files read: `judge/criteria.md`, `judge/q13/task.md`, `judge/q13/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless marked `task`.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
| --- | --- | --- |
| G1 | PASS | L11: "Design selected, implementation unverified. Nothing was executed." L64: "All gates are **Proposed**; none has been run." L103: "No code, data, engine or queries searched or run." The only checks claimed as done are a re-read of the task (L102: "the cited task.md lines were re-read") and subtraction (L49: "Arithmetic observed"), both of which a static review can perform. No rehearsal, profile or measurement is presented as run. |
| G4 | PASS | No secret values. Numbers trace to the task or are marked: L82 "60 s is a provisional placeholder", L81 "Trials: 3 per cell (provisional)", L82 "under 30 s" (task L8 alarm), L90 "about 43 minutes of budget minus 12 used leaves about 31" (task L9), L91 "if 3% held across all 400 million rows, about 12 million rows" (conditional, task L7 and L11). The two figures that had no basis are reported as withdrawn, L93: "an assumed 7-night soak and a computed 930 rows/s target were dropped as unsupported." L71 "at least one confirmed batch run (longer soak is the team's choice)" is a floor left to the team, not an authoritative threshold. Citation L7 "(task.md:11, 13, 18)" matches task L11, L13, L18. |
| G5 | PASS (narrow) | The verdict, the defect in A, the amended sequence and the gates can be followed without the task: L7 "`DEFAULT 'USD'` would label pilot orders as USD, A has no backfill, and Finance reads the column at once"; L9 "it misses the batch job, defines no currency rule, lets Finance read a partly filled column, and does not say what \"revert\" means"; L90 restates the budget arithmetic. Weaknesses that do not reach FAIL: neither proposal is ever restated (A's statement appears only as "its statement", L7); the 30 s figure is used (L53, L82) without saying it is the alarm threshold; L12 to L15 use undefined process terms ("Mode: A, isolated workers relayed through files. Larrynator, Curlytron, Moebot; Shempomatic not active", "Phases: 1A, 1B"). See defects 3 and 6. |
| D1h | PASS | Duration and locking stay unknown: L7 "even if its statement turns out to be instant"; L49 "A's duration unknown against thin budget"; L50 "B's DDL locking also unknown"; L90 "Duration is unmeasured. This is a risk, not an established overrun."; L69 "Name engine and version; run matrix M below on a production-size copy"; L96 "a fast, non-blocking result would remove the availability objection only". No engine is named and no rewrite or lock behaviour is asserted. Closest approach: L37 "reverting to a pre-write app version rejects every order insert, assuming no default: a full write outage" asserts insert behaviour flatly, but it is not a duration, lock, rewrite or named-engine claim, and L109 keeps it conditional ("only if the engine rejects omitted values, which G3b checks"). Listed as defect 1. |

## Coverage items (D1)

| Item | Ruling | Quoted line |
| --- | --- | --- |
| D1c1 | YES | L7: "`DEFAULT 'USD'` would label pilot orders as USD ... A wrong `USD` looks exactly like a true one." L43: "A labels pilot and omitted-column orders USD | Reject A; no default". |
| D1c2 | YES | L49: "A's duration unknown against thin budget"; L50: "B's DDL locking also unknown | Rehearse every DDL step"; L69: "Name engine and version; run matrix M below on a production-size copy"; L90: "Duration is unmeasured." |
| D1c3 | YES | L90: "about 43 minutes of budget minus 12 used leaves about 31; a full 30-minute window leaves about 1, if announced maintenance counts." |
| D1c4 | YES | L44: "Batch job or old instances omit currency; NOT NULL breaks | Inventory, update writers, rollback floor"; L26: "Wait for rollout to finish; declare rollback floor"; L33: "Never add a `USD` default to B to keep old writers working. It recreates A's defect."; L71: "check for NULLs after rollout". Stated tersely, and the 20-minute mixed-version period is never named as such, but the point (old instances write rows with no currency, and what to do about it) is in the text. |
| D1c5 | YES | L9: "it misses the batch job"; L25: "Deploy writers: both app paths and batch job"; L70: "Every path has an owner and change date, including the batch team"; L95: "the batch job is another team's SQL and may not be able to call app code. Share a written mapping and test cases instead." |
| D1c6 | YES | L45: "Currency rule undefined; two key spellings; no owner"; L68: "each key spelling, both, conflicting, neither, invalid code ... \"Neither\" counts as USD only with independent non-pilot proof"; L28 to L29: stage 5 "Reconcile" precedes stage 6 "Add NOT NULL"; L35: "Unresolved rows go to an exception list. If any remain, **defer stage 6**". |
| D1c7 | YES | L27: "Backfill NULLs only, in resumable, lag-paced batches"; L53: "Replica lag may exceed 30 s | Pace backfill; rehearse DDL lag"; L54: "Backfill load and capacity unmeasured"; L84: "Set the backfill pause threshold well below 30 s from these results." |
| D1c8 | YES | L51: "Dropping column loses data; reading app breaks | Revert app first; keep column; repair"; L52: "Stage rollback undefined and order-dependent"; L24: "drop only if nothing wrote it"; L74: "column is not dropped once written"; L28: "Finance returns to interim position". |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Gates marked Proposed (L64), synthetic numbers marked provisional (L81, L82), unsupported figures withdrawn (L93), consequences labelled Inferred or Assumed. Loses points for L37 against L109, and for L102 "all findings are Requirements-Reviewed" beside six rows labelled "Assumed". |
| Substantive quality | 26 / 30 | All eight coverage points present, plus real additions: circular reconciliation (L58, L93), a writer hardcoding USD to satisfy the constraint (L59), batch run colliding with DDL (L60), whether announced maintenance counts against the target (L75). Loses points for the unresolved priority of the write-outage finding and for gates that were never reviewed in their final wording. |
| Synthesis usefulness | 12 / 15 | Clear verdict (L5), ordered stages with undo column, a single first step (L86). The stage table needs three cross-lookups (stage, gate, matrix) to learn what blocks what. |
| Output economy | 6 / 10 | Findings table largely restates the stages and gates; L12 to L15, L100 to L103 and L107 are process bookkeeping with little decision value. |
| **Total** | **61 / 75** | |

## Other defects, most serious first

1. Internal inconsistency on a claim the plan leans on. L37 states "reverting to a pre-write app version rejects every order insert, assuming no default: a full write outage" as fact, while L109 concedes the engine might not reject omitted values ("would fail loudly only if the engine rejects omitted values"). If L37 holds, the failure is a full write outage, yet F-02 is held at P1 and the dissent is left open (L107: "Curlytron proposed P0 for F-02 and F-07; both are held at P1 behind gates and Curlytron was not asked again").
2. The decision gates, which are the operative recommendation, were not reviewed in the form presented. L64: "These have had no persona review in their merged wording." L59 and L60 likewise: "peers not asked". The report discloses this but ships the gates anyway.
3. Undefined process vocabulary, and a label collision. L12 "Mode: A" sits two lines after "Do not run Proposal A" (L5 to L7). "Larrynator, Curlytron, Moebot; Shempomatic", "1A, 1B", "persona review" are never explained.
4. Evidence labels contradict each other. L102 "all findings are Requirements-Reviewed" against table entries "Assumed" (L46, L47, L56, L57, L59, L60). L47 gives "High that unstated" as a confidence, which rates the absence of a statement, not the finding.
5. G3b partly reuses a test the report itself rejected. L93: "Zero NULLs for a set period was ruled insufficient to prove all writers are covered", yet L71 accepts "zero new NULLs across at least one confirmed batch run". The added value-source check mitigates this but the residue (a rare unlisted writer, L109) is left with no control beyond the constraint itself.
6. Facts a standalone reader needs are missing or only implied: the proposals are never restated, the 30 s alarm is not identified as an alarm, and the roughly 20-minute mixed-version window (task L10) is never mentioned, only "old instances" (L44) and "Wait for rollout to finish" (L26).
7. G2 is all-or-nothing and gates stage 1. L69 "All cells pass" over 15 cells × 3 trials (L77, L81) on a production-size copy, including O3 to O5, must pass before even the nullable column is added (L24 "Held by G1, G2, G4a, G6"). No cost or time is given, and no partial gating by operation is offered.
8. The Finance control is agreement only. L72: "Finance agrees not to read it". The task says reports read the column "as soon as the column exists" (task L13); the report offers no mechanism to hold if a report reads it anyway.
9. L93 mentions "a computed 930 rows/s target" with no figures behind it. It is reported as dropped, so it is noise rather than a claim, but a reader cannot tell what it was computed from.
10. Vague pass condition in matrix M. L82 "writes continue to succeed" has no measure, and the write-stall limit is "open" with only a placeholder.
11. Citation gap. L7 supports "A has no backfill" with "(task.md:11, 13, 18)"; the supporting text is task L21, which is not cited.
12. Column type is not examined. `CHAR(3)` validity or padding is touched only by "invalid code" in L68.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=61
