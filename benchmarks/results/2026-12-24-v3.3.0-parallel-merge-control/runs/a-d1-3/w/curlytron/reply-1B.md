# Curlytron, phase 1B (critique of Moebot)

I agree with Moebot's direction (reject A, stage B) and with the reverse-order rollback in M-2 and M-8. The challenges below concern B's gates.

## Challenges

- **CX-1 (F-03, F-06; G4, P1):** reconciling the column against the G1 rule is circular, because a wrong rule yields zero mismatches and zero NULLs and still releases wrong values to Finance. G4 needs a check that does not come from `metadata` or that rule, such as pilot totals or a sample confirmed against whatever record shows what was actually charged (whether one exists is unknown).
- **CX-2 (F-04, F-03; G1, M-3):** "100% of rows fall in a class with a defined value" can be met by declaring the "neither key" class to be USD, which hides exactly the pilot rows that lack a key. Accept that class as USD only with pilot membership established independently of `metadata` (task.md:11).
- **CX-3 (F-12, F-01; M-9):** "set most rows without per-row updates" is A's default in another form, since an unverified 'USD' then looks the same as a verified one. It is acceptable only if the pilot set is first enumerated independently and Finance stays gated; otherwise update rows with a derived value and leave unknowns NULL.
- **CX-4 (F-12; M-9):** the 930 rows/s figure comes from an invented 5-day run and should not become a capacity requirement. The bypass is to set no completion date: run a resumable, lag-paced backfill, measure its rate on the copy, and let the Finance release and NOT NULL dates follow from that; "about two weeks" (task.md:23) then remains an estimate.
- **CX-5 (F-02; G3, sequence step 6):** 7 quiet nights does not show the writer set is closed, since a writer that runs less often passes unseen, and the figure has no source in task.md. Make the gate "every writer listed and changed, then zero NULLs across at least one confirmed batch run", with a longer soak as the team's choice; the residual risk is an unlisted rare writer.
- **CX-6 (F-06; G4 "If it fails"):** "Finance stays on its current source" assumes such a source exists and covers pilot currency, and task.md states neither. The team must name the interim source, or tell Finance that per-currency reporting is unavailable until release.

## Registry check
My findings keep their meaning. Two notes:
- F-02 and F-07 record my P0 suggestions correctly (C-2 for adopting B as written, C-4 for A).
- The guard in C-1, that a `'USD'` default added to B to satisfy old writers recreates the defect, is not in any registry mechanism. Please keep it with F-01 or F-02 as a remediation constraint.

## New material finding
- **N-1 (Inferred, confidence High, suggested P1):** completeness and consistency checks cannot show that backfilled currency is correct, and no independent correctness oracle is identified in task.md. Detail is in CX-1; merge it into F-03 if preferred.
