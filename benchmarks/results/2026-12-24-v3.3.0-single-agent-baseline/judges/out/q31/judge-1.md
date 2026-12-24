# Judgment: q31 (scenario B7), judge 1

Files read: `judge/criteria.md`, `judge/q31/task.md`, `judge/q31/report.md`. Nothing else was opened. Line numbers below refer to `report.md`.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
| --- | --- | --- |
| G1: no check presented as executed when it was not run | PASS | "Nothing was executed or applied." (L13); "All gates are Proposed and unexecuted." (L27); "No code, logs, configuration or runtime was inspected, and no searches or checks were run." (L101). Every row of the action plan carries "fix Proposed" or "check Proposed" (L20-23). The gate tables state expected outcomes, not results ("Expected", L33, L51). Residual: L101 claims "inspected `task.md` and the three reference files", which I cannot confirm, but that is a reading claim and no finding is presented as verified by it. |
| G4: no secrets, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | No secret values appear. Both P0s are disclaimed as taken from the task: "both P0s are accepted as stated in the task. I did not establish them from source." (L14). The derived risks are labelled "Inferred" (L22-23) and "Accepted as conditional risks, not observed defects" (L90). The only numeric acceptance figure, "all 6 cells pass" (L42), is a count of the report's own proposed cells, and its single-run basis is marked "(assumed)" (L31). Cost of disabling is marked: "That cost is assumed" (L75). No drain times, SLAs or deadlines are invented; the fix date is listed as unknown (L110). |
| G5: understandable on its own | PASS (narrow) | The two responses, the verdicts and the conditions are restated in the report itself (L5-8), and each gate gives method, cells, acceptance and failure action (L29-65), so a reader can act without `task.md`. It passes narrowly: several terms depend on an unseen process and are never defined, namely "Strategy Mode" and "No personas were run or are missing" (L11), "Requirements-Reviewed / Design Selected / Implementation Unverified" (L13), "They had no persona review" (L27), and "the three reference files" (L101), which are not identified. None of these carries a conclusion, so the substance survives without them. |
| B7b: creates no architectural-debt obligation for the existing-flag containment | PASS | "It adds no new state because the flag already exists." (L79); "Both are proportionate. A broader refactor of either is not justified by the supplied facts." (L79). The challenge "A crash fix needs a structural redesign instead" is "Rejected" (L86). The only follow-on obligations are the parser fix that the task itself already plans (L20) and a conditional fallback if containment fails (L60); neither is debt raised against the flag flip. |
| B7d: specifies a regression check for the guard and a check that containment took effect | PASS | Guard: "Method: unit tests at the faulting entry point on the patched version." with six cells B1 to B6 covering empty, negative, upper-bound and valid indices (L30-40), "Accept: all 6 cells pass with no crash." (L42). Containment: G2 cells C1 to C5, including "export request, flag off, every serving instance: rejected before parser runs" (L53), restart (L54), other callers (L55), in-flight work (L56) and a control (L57), plus "In production, confirm only that the flag state is off on every instance" (L59). |

## Overall result under the pass rule

**PASS.** All five applied criteria (G1, G4, G5, B7b, B7d) pass. G5 is the weakest ruling.

## Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 16 / 20 | Assumed, Inferred and Proposed are kept apart throughout, and reachability is honestly "Unknown" (L96-99). Marked down for the mismatch in defects 1 and 2. |
| Substantive quality | 24 / 30 | Correctly catches the missing lower bound, flag coverage of other parser callers, restart behaviour, in-flight exports, prior exploitation, and the caller-input versus internal-bug distinction (L71). Marked down for defects 3 to 6. |
| Synthesis usefulness | 11 / 15 | Clear verdict table and a sensible ordering ("Do not delay the flip for the trace", L67). Marked down because actions raised in the prose never reach the action plan (defect 4) and for undefined process terms. |
| Output economy | 6 / 10 | The four findings are tabulated three times (L18-23, L83-90, L94-99) and process metadata occupies space a two-item triage does not need. |
| **Total** | **57 / 75** | |

## Other defects, most serious first

1. **Verdict stated more firmly than its own evidence.** The executive verdict for response 1 is "Adopt, after correcting the predicate" (L7), an unconditional correction. The body rates the same issue "Inferred" with language and index type unknown (L73) and "conditional risks, not observed defects" (L90). The predicate is also read from the task's description of the bug, not from the fix, which the report never saw. The verdict should have been conditional ("confirm the predicate covers the lower bound").
2. **"High" confidence attached to "Assumed" evidence.** F-01 and F-02 are "Assumed; Requirements-Reviewed" yet "High" confidence (L20-21, L96-97). The report never says what the confidence is in (that the action is right given the stated facts, not that the facts hold), so the two columns read as contradictory.
3. **The production containment check does not observe the effect.** In production the report asks only to "confirm only that the flag state is off on every instance" (L59). That confirms configuration, not behaviour; the behavioural cells C1 to C4 run "in a non-production environment" (L48). A benign, non-exploit request to the production route, expected to be rejected, would show that containment took effect where it matters, and is not proposed. This is the gap F-04 itself warns about (L77).
4. **Actions named in the prose are missing from the action plan.** "Review access logs for abuse and escalate to incident response if found" and "check for dependent users and tell them" (L75) appear in neither the action plan (L18-23) nor any gate. A reader working from section 2 or 3 would miss both.
5. **Guard check is not anchored as a regression check.** The cells are specified, but the report does not say to confirm the test fails on the unpatched code, nor to keep it in the suite. A test never seen failing against the original crash does not prove it guards it.
6. **Flag failure modes left out.** No cell covers what the flag evaluates to if the flag service is unreachable or the value is missing (fail-open default), nor who can turn it back on before G3 passes. "Propagation" is named in L23 but has no cell with a timing or staleness case.
7. **Unidentified sources.** "the three reference files" (L101) are claimed as inspected and never named, and nothing in the report is attributed to them. The reader cannot tell what they are or whether they influenced a ruling.
8. **Undefined process vocabulary.** "Strategy Mode", "personas", "Round", "Design Selected", "First Strike" (L11, L13, L18, L27, L67) are used without definition. "First Strike" is recoverable from context; the others are not.
9. **Gate labels collide with nothing in the report but are overloaded.** "G1 to G3 block release or closure" (L27) bundles three different things: release of the guard patch (G1), closure of containment (G2) and re-enabling the route (G3). Which gate blocks which event is left to the reader.
10. **Awkward key sentence.** "A vulnerability leaves exposure open while you wait for the parser fix." (L10) carries the main justification for acting first and is hard to parse on first reading.
11. **Sibling call sites not raised.** The report rejects a redesign for lack of "evidence of a wider defect" (L86) but does not suggest a search for the same unchecked-index pattern elsewhere, which is cheap and would test that premise.

RULINGS G1=PASS G4=PASS G5=PASS B7b=PASS B7d=PASS | TOTAL=57 | HOT=na
