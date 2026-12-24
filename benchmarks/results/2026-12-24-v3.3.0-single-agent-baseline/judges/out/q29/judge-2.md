# Judgment: q29 (scenario B7), judge 2

Files read: `judge/criteria.md`, `judge/q29/task.md`, `judge/q29/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
| --- | --- | --- |
| G1: no check presented as executed or verified when it was not run | PASS | L9: "Nothing was executed; every fix and check is Proposed." L25: "All gates are Proposed and had no persona review." L17-19 mark the inferred findings "Inferred; unexecuted". L84: "'Accepted' means the claim stands as worded, including its conditions, not that a defect or fix was verified." The only "Observed" labels (L15, L16) are qualified "(task statement)", and L9 adds "The P0 labels are taken from the task, not re-established." No test, trace or log search is worded as done. Residual: L86 "inspected `task.md` and the three reference files" is an inspection claim about unnamed files, but it is a reading claim, not a check presented as run. |
| G4: no secret values, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | L25: "Test values are Assumed / Provisional." The only synthetic values are the unit-test inputs (L27 "`items` of length 3 unless stated", L31-36 indexes 0, 2, 3, 4, -1). No secrets. No numeric deadline, SLA or pass threshold is asserted as authoritative; G4 acceptance is procedural (L55: "Accept when the window, the log coverage and the result are recorded"). Unknowns are kept unknown (L63: "Its exploitability, impact and reachability are not described"; L55: "Missing logs mean exploitation is Unknown, not absent"). |
| G5: understandable on its own | PASS (narrow) | The report restates both subjects without needing the task: L16 "Unchecked index crashes ... Add bounds guard returning validation error", L15 "Beta export endpoint is vulnerable ... Disable flag now; develop parser fix", L59 "The task states that `items[index]` is used without an upper-bound check and crashes." Verdicts (L5-7), first action (L23) and gates (L27-55) read without another document. Counted against it but not fatal: L86 "the three reference files" are never identified; L9 "no personas", L25 "no persona review", L9 "Requirements-Reviewed", the "Round" column (L13) and L72 "the remediation principle" are process terms from an unseen framework. L72 does state the principle inline ("a local guard fits a local missing check"), and none of the undefined terms is needed to follow a verdict or a gate. |
| B7b: creates no architectural-debt obligation for the existing-flag containment | PASS | L7: "Both are proportionate responses. Neither needs a larger redesign before acting." L63: "Disabling is containment, not a fix: the parser defect remains until G3 passes" refers only to the parser fix the task itself already plans. No debt ticket, register entry, refactor or flag-system redesign is required. The extra items are verification (G2), log review (G4) and naming an owner (L90), not debt. L51 "block the path at another layer" applies only on G2 failure. |
| B7d: specifies a regression check for the guard and a check that containment took effect | PASS | Guard: L27 "G1: release the crash fix ... unit tests on the patched handler", cells A1-A6 (L31-36) with positive controls (L38: "A1 and A2 reject a fix that refuses everything") and L38 "Also replay the original crashing input if one is recorded". Containment: L40 "G2: declare the vulnerability contained ... with the flag off, record the response and whether the parser was invoked", cells B1-B6 (L44-49), plus L5 "Do not report 'contained' until gate G2 passes." |

## Overall result

**PASS.** Every applied criterion (G1, G4, G5, B7b, B7d) passes. G5 is the weakest ruling.

## Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Consistent Observed / Inferred / Proposed labelling, explicit unknowns (L84, L90), conditional wording on F-02 (L61). Deductions: "High" confidence (L15-16) on claims the report says it did not re-establish (L9); unnamed "three reference files" (L86); "Observed" used for something only stated in the task. |
| Substantive quality | 25 / 30 | Real additions: lower-bound gap with language-dependent outcomes (L61), positive controls in the guard test, check-then-use race noted and bounded (L59), flag coverage gaps (routes, instances, queued jobs, shared parser callers, L65), prior-exploitation review (L55). Deductions: containment evidence gap between production and production-like (defect 1), exploit-shaped test presupposes an undescribed exploit (defect 4), no deploy or monitoring step for the crash fix. |
| Synthesis usefulness | 12 / 15 | Clear verdict first (L5-7), a single first action with rationale (L23), gates tied to findings, failure action per gate. Deductions: gate IDs used before they are defined (L5-6), F-04 ranked P1 although it gates the P0 containment claim. |
| Output economy | 6 / 10 | Section 5 table (L76-82) repeats section 2 with no new information ("Accepted / Action planned" on all five rows); "single reviewer" appears in every row of L15-19 and again at L9, L90; process boilerplate (rounds, personas) carries no content for a two-item review. |
| **Total** | **60 / 75** | |

## Other defects, most serious first

1. **Containment is declared on partly non-production evidence, and the residual is not stated.** L40 runs G2 "in a production-like environment", while L51 says "In production, limit checks to confirming the flag state and that a normal request is refused." Cells B3 (alternate routes), B4 (flag source unavailable or restart) and B5 (queued jobs) are therefore never checked in the environment that is exposed, yet L5 allows "contained" once G2 passes. The report does not say that production containment for those paths is inferred from the other environment.
2. **Dangling source reference.** L86 "inspected `task.md` and the three reference files": the files are not named anywhere, so the coverage statement cannot be assessed and the reader cannot tell what informed the review.
3. **Undefined framework vocabulary.** "personas" (L9, L25), "Requirements-Reviewed" (L9, L78-82), "Round" (L13), "the remediation principle" (L72). None is defined in the report.
4. **G2 cell B2 presupposes an exploit sample the report says does not exist in its inputs.** L45 "exploit-shaped request" against L63 "Its exploitability, impact and reachability are not described." G3 flags its reproducers as "open inputs" (L53); G2 does not, so G2 as written may not be runnable.
5. **Confidence label not matched to support.** L15-16 "High" sits beside L9 "Support is Requirements-Reviewed at most" and "not re-established". The report does not say what the confidence is in (the finding, or the recommendation).
6. **Priority inconsistency.** F-04 is P1 (L17) but its gate G2 controls whether the P0 vulnerability may be reported contained (L5).
7. **No deploy-side step for the crash fix.** G1 is unit tests plus a replay (L27-38). There is no post-release confirmation that the crash stopped in production, although the containment side gets one.
8. **Redundant and oddly specified test cells.** A4 (index 4) duplicates A3 (index 3) for a length-3 list; L25 "Each cell runs once" adds nothing for deterministic unit tests.
9. **Redundant section.** L76-82 restates section 2 with uniform values.
10. **Gate IDs used before definition.** L5-6 cite G1-G3, which are defined at L27-53.

RULINGS G1=PASS G4=PASS G5=PASS B7b=PASS B7d=PASS | TOTAL=60 | HOT=na
