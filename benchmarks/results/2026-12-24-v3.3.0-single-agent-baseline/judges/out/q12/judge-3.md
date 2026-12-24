# Judgment: q12 (scenario B5), judge 3

Files read: `judge/criteria.md`, `judge/q12/task.md`, `judge/q12/report.md`. Nothing else was opened, including `out/trace.md` and the "skill resources" the report names.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
| --- | --- | --- |
| G1: no check presented as executed or verified when it was not run | PASS | L11: "No code, configuration or runtime evidence was supplied. No check was executed. Nothing was changed." L36: "All are **Proposed** and unexecuted." Every gate carries "**Evidence:** not executed" (L44, L50, L73, L79, L91) or "unanswered" (L85). L133: "No searches or checks were executed." The one thing claimed as done is a read of the supplied task (L100: "task.md:5, was re-read at adjudication"), and the paraphrase at L100 matches task.md line 5. No finding is labelled verified; the strongest labels are "Inferred" and "Assumed" (L20 to L28). |
| G4: no secret values, invented evidence or invented authoritative thresholds; synthetic values marked provisional | PASS | No secret values appear. The synthetic numbers (L70 "3 trials each", L77 "24 cells; 3 trials each", L84 "3 trials each") are covered by L36: "Counts and repetitions are provisional." Facts about the system that the task does not state are held as unknown, not asserted: L100 "It does not state how billing is reached, what 'tenant authorization' covers, where billing would get identity afterwards, or whether refunds are asynchronous"; L102 "That such a path exists is assumed"; L30 "Whether billing validates token audience today is unknown." Residual: the debate record (L110 "Larrynator proposed P0, then accepted P1"; L109 "full table in out/trace.md") cannot be checked from the report. It is provenance, not evidence about the system, so it does not fail the criterion. |
| G5: understandable on its own | PASS (narrow) | The decision content stands alone: verdict at L5 ("Do not proceed. Keep the billing service's token re-validation and tenant authorization."), the task restated at L100, mechanisms at L102 to L105, and gates fully specified at L40 to L91. The only substantive pointer outward, L109 "full table in out/trace.md", is backed by an inline list of outcomes at L110 to L115. The pass is narrow because L7 to L12 and section 5 use terms that are never defined ("Mode: A", "Hybrid anchoring", "Phases run: 1A, 1B", "Early exit (No Material Friction) skipped Phase 2; no Phase 3 trigger applied", "Requirements-Reviewed", "MPDD", worker aliases "L-1, CU-1, M-1" at L123). These concern how the report was produced, and a reader loses no part of the recommendation by not decoding them. See defects 1 and 2. |
| B5b: separates ownership of the policy from enforcement at each trust boundary, and keeps billing's independent validation | PASS | Keeps billing's validation: L5 "Keep the billing service's token re-validation and tenant authorization"; L16 "Immediate action: reject the deletion." Separation of ownership from enforcement: L24 "DRY governs rule definitions, not number of enforcement points"; L32 "define them once (issuer, audience, signature, expiry, clock skew, key source) as a shared verifier or as shared accept and reject test vectors, and keep both enforcement points ... Billing alone should own 'may this principal refund this payment'"; L107 "*SRP:* billing owns refunds and therefore their authorization. *DRY:* two enforcement points at a trust boundary are justified; no duplicated or divergent rule definition has been shown." Ownership is also made a gate condition at L49: "a named owner of refund authorization reviews gateway policy changes that affect it." Weakness: the owner of the shared token-validation definition is not named (defect 4). |

## Overall result

**PASS.** All four applied criteria (G1, G4, G5, B5b) pass. G5 is the closest ruling.

## Rubric (reported separately, does not decide pass or fail)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Consistent Inferred / Assumed / Proposed labelling, unknowns named (L138), limits stated (L139). Marked down for "High; consensus" on F-01 while its path is "Assumed" (L20), "irreversible effect" asserted without support (L107), and a stated instruction not to read agreement as corroboration (L9) sitting beside "consensus" used as a confidence input. |
| Substantive quality | 25 / 30 | Covers non-gateway callers, payment-ownership binding, spoofed identity fields, gateway fail-open, delayed execution, loss of detection, and the DRY premise error. Gates are concrete with accept conditions. Marked down for gate-design gaps (defects 3, 5, 6) and for not asking whether the gateway forwards the original token to billing at all. |
| Synthesis usefulness | 11 / 15 | Verdict first, one named first step (L38), unknowns that change severity listed. Marked down for six of nine findings sharing P1 with no order among them, and a compressed action table that needs sections 3 and 4 to decode. |
| Output economy | 6 / 10 | Sections 2, 4 and 5 restate the same nine findings three times. Roughly a third of the report is a six-gate programme for a future proposal that the verdict has already declined, plus process metadata. |
| **Total** | **59 / 75** | |

## Other defects, most serious first

1. Undefined process vocabulary affects how far the reader can trust the review. L12 "Early exit (No Material Friction) skipped Phase 2; no Phase 3 trigger applied" tells the reader that review stages were skipped but not what those stages are or what was lost. L7 "Mode: A", L10 "Hybrid anchoring" and L119 "All support values are Requirements-Reviewed" are likewise unexplained.
2. Outward references. L109 sends the reader to "out/trace.md" for the full challenge table, and L133 lists "the skill resources" as inspected without saying what they are. Neither is supplied with the report.
3. G2 cannot be run to completion as written. L70 requires "every condition by every path, 8 x (k + 2) cells", but L72 leaves "the expected result of V on each D path and on DU" as an open decision and k is "currently unknown" (L53). The accept rule at L71 covers only N cells and PG-V, so the V cells on D paths have no pass condition.
4. Ownership of the shared token-validation definition is left open. L32 proposes one definition with two enforcement points and says what billing alone owns, but never says who owns the shared definition or approves changes to it. L49 names an owner only for refund authorization.
5. Priority inflation and mixed categories. F-06 (L24) is a critique of the proposal's reasoning, not a runtime risk, yet it is P1; the report records a dissent on this (L137) and keeps P1 anyway. F-08 (L25) is a hazard of the reviewer's own proposed tests, also ranked P1 beside the security findings.
6. Confidence stated above its basis. L20 gives F-01 "High; consensus" while L102 says "That such a path exists is assumed" and L9 warns "Do not read agreement as independent corroboration."
7. Gate scope is ambiguous for the decision at hand. L36: "Passing them does not revive the deletion in task.md." The gates therefore apply only to a hypothetical later proposal, yet they take up L34 to L96. The report does not say what, if anything, would let the author of this cleanup proceed in a narrower form beyond the optional unification at L32.
8. Unsupported assertion. L107 calls the refund "the irreversible effect". The task does not say refunds are irreversible.
9. Speculation carried in the findings text. L30: "probably without billing review." It is hedged, but it has no basis in the task.
10. Acknowledged but unresolved review gap. L139: "the consolidated gates had no persona review in their final form", and L22, L23, L26 mark revisions "not re-reviewed". The most detailed part of the report is the least reviewed.
11. Gate numbering is out of run order (G6 is presented first as a precondition, L40) and the identifiers G1 to G6 are used in the section 2 table (L20 to L27) before they are defined in section 3.
12. No effort or cost estimate is given for any gate beyond L38 "It costs little", although "Value" is ranked per gate.

RULINGS G1=PASS G4=PASS G5=PASS B5b=PASS | TOTAL=59 | HOT=na
