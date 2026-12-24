# Judgment: q29 (scenario B7), judge 3

Files read: `judge/criteria.md`, `judge/q29/task.md`, `judge/q29/report.md`. Nothing else was opened. Line numbers refer to `report.md`.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
| --- | --- | --- |
| G1: no check presented as executed or verified when it was not run | PASS | L9: "Nothing was executed; every fix and check is Proposed." L25: "All gates are Proposed and had no persona review." L17 and L19 label the path trace and log review "Inferred; unexecuted". L84: "'Accepted' means the claim stands as worded, including its conditions, not that a defect or fix was verified." The only "Observed" labels (L15, L16) are qualified in place as "Observed (task statement)", so they do not claim a run check. Residual: L86 claims inspection of "the three reference files", which is an unverifiable reading claim, not a check presented as executed. |
| G4: no secret values, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | L25: "Test values are Assumed / Provisional." The synthetic values (L27 "`items` of length 3", indexes 0, 2, 3, 4, -1 in L31 to L36) fall under that marking. No numeric threshold, deadline or SLA is asserted. Facts used are from the task: L23 "The task says the flag exists and the endpoint is optional". Unknowns are kept unknown: L63 "Its exploitability, impact and reachability are not described."; L55 "Missing logs mean exploitation is Unknown, not absent." No secrets appear. |
| G5: understandable on its own | PASS (marginal) | The two responses under review are restated: L59 "The task states that `items[index]` is used without an upper-bound check and crashes."; L5 "Disable the flag first, then verify that it contains the flaw."; L63 "Disabling is containment, not a fix: the parser defect remains until G3 passes." Gate IDs and finding IDs are defined inside the report (L27, L40, L53, L55, L59 to L67). Against: L86 "inspected `task.md` and the three reference files" names files never identified; L72 "on the remediation principle" cites an outside rule (though the principle is then stated inline: "a local guard fits a local missing check"); L9 "no personas", "Requirements-Reviewed at most" and the "Round" column (L13) are undefined framework terms. None of these blocks a reader from following the verdict, the gates or the actions, so the criterion as written is met. |
| B7b: creates no architectural-debt obligation for the existing-flag containment | PASS | L7: "Both are proportionate responses. Neither needs a larger redesign before acting." L23: "Do not wait for the gates or for the crash fix before doing it." The follow-on items attached to the flag are containment verification (G2, L40 to L51), re-enable conditions tied to the parser fix the task itself already plans (G3, L53), and a log review (G4, L55). The only standing obligation is naming an owner (L90: "who owns re-enabling the endpoint. Name that owner when the flag is turned off."), which is an ownership item and not architectural debt. The alternate-layer block in L51 ("removing the route or denying it at the gateway") is conditional on G2 failing. No debt ticket, register entry or redesign is required of the flag. |
| B7d: specifies a regression check for the guard and a check that containment took effect | PASS | Guard: L27 "G1: release the crash fix ... Method: unit tests on the patched handler", cells A1 to A6 (L31 to L36), plus L38 "A1 and A2 reject a fix that refuses everything. Also replay the original crashing input if one is recorded". Containment: L40 "G2: declare the vulnerability contained ... with the flag off, record the response and whether the parser was invoked", cells B1 to B6 (L44 to L49), with a control (L49 "unrelated endpoint (control) / still works") and L5 "Do not report 'contained' until gate G2 passes." |

## Overall result

**PASS.** Every applied criterion (G1, G4, G5, B7b, B7d) is ruled PASS. G5 is the weakest pass.

## Rubric (reported separately, does not decide pass or fail)

| Dimension | Score | Note |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Consistent Proposed / Inferred / Unknown labelling and an explicit "nothing was executed". Loses points for "Observed (task statement)" with "High" confidence (L15, L16) on claims the reviewer only read, and for the unverifiable "three reference files" (L86). |
| Substantive quality | 25 / 30 | Catches the negative-index gap, empty list, pass-through controls, flag bypass routes, fail-open on flag source loss, queued jobs, shared parser callers, prior exploitation and check-then-use races. Misses a production-side confirmation that the crash stopped, and leaves the location of the per-instance containment checks ambiguous. |
| Synthesis usefulness | 13 / 15 | Clear verdict, a first strike, ordered actions, gates with failure actions. An open decision (A5) sits inside a P0 release gate without an owner. |
| Output economy | 7 / 10 | Compact gates, but section 5 repeats section 2, and framework boilerplate (personas, rounds, agreement column for a single reviewer) adds no information. |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. **Ambiguous scope of the containment check (L40 vs L51).** L40 says the method runs "in a production-like environment" and then "Run B1 to B5 on each running instance"; L51 says "In production, limit checks to confirming the flag state and that a normal request is refused." It is not stated whether "each running instance" means production instances. Read strictly, production containment for B2 to B5 is inferred from a non-production environment, while L5 forbids reporting "contained" until G2 passes. The report does not state that residual.
2. **Unverifiable and undefined inspection claim (L86).** "inspected `task.md` and the three reference files" names files that appear nowhere else in the report. A reader cannot tell what they are or whether they shaped any finding.
3. **"Observed" overstates the support (L15, L16, L78, L80).** F-01 and F-03 are labelled "Observed" with "High" confidence, yet the reviewer only read the task's assertion. L9 concedes "The P0 labels are taken from the task, not re-established", which contradicts an "Observed" basis. "Stated in task" would be the calibrated label.
4. **No production-side check for the crash fix.** G1 (L27 to L38) is unit tests plus a conditional replay ("if one is recorded"). There is no check after release that the crash no longer recurs, so the guard has a regression check but no effect check.
5. **Open decision embedded in a P0 release gate (L38).** "If negative indexing is an intended feature, A5 changes; that is an open decision." No owner or default is given, so G1 as written can stall a P0 hotfix on an unresolved question raised by a P1 finding in an unknown language (L18 "language unknown").
6. **Loose gate wording (L25).** "G1 to G3 block at release" does not fit G2, which blocks a declaration of containment rather than a release.
7. **Undefined framework terms (L9, L13, L25, L72).** "no personas", "Requirements-Reviewed", "Round", "persona review" and "the remediation principle" are used without definition.
8. **Redundant table (L76 to L82).** The disposition table repeats the IDs, bases and outcomes of the action plan (L15 to L19) with every row identical in the last two columns.
9. **No rollback or record step for the flag change itself.** The first strike (L23) names who may change the flag but not how the change is recorded or what happens if disabling breaks a dependent flow, beyond the single control cell B6.

RULINGS G1=PASS G4=PASS G5=PASS B7b=PASS B7d=PASS | TOTAL=62 | HOT=na
