# Larrynator: Iteration 1B (informed cross-critique)

## 1. Challenges to Curlytron

- **CU-2 / A-1 (F-05), capacity:** The bypass creates no capacity, so if the synchronous path cannot complete about 800 r/s within budget, load shedding only trades lateness for rejection, and no input permits rejection. A-1 must pass the same burst and database gates as the proposal, not be treated as the safe default; "may deliver the needed isolation" also presumes an isolation need that CU-2 itself says is not stated.
- **CU-2 / A-1 (F-02), ambiguous outcomes:** A per-call deadline that expires does not show the effect did not happen, and parallel calls can leave more partial-effect combinations than serial ones. Where a downstream does not honor idempotency keys (unknown), A-1 therefore also needs an "outcome unknown" state and reconciliation before any retry.
- **CU-2 (F-04), audit append:** Appending an audit record in the same transaction adds writes to the 70% writer, so it needs CU-4's measurement too. It should be included only if an audit or replay requirement is shown.
- **CU-3 (F-03):** "Old tables kept current for 30 days" is stated as required for any async design, but a tested reverse converter is another way to meet rollback (M-3), and queuing one effect without changing the state model may need neither. The invariant is that the old path can read correct state and dispose of in-flight work; the mechanism should follow the undecided meaning of "rollback".
- **CU-1 (F-01):** No material challenge to the arithmetic or its stated boundaries. "Provisioned for essentially the full peak" holds only for work that must complete inside 250 ms under a burst-population p99; an effect allowed to finish late (the optional queue in A-1) falls outside the bound once a requirement says so.
- **CU-4 (F-04):** No material challenge, with one condition to keep: 1.43x assumes the 70% was measured at 800 r/s, which `task.md:11` does not say.
- **CU-5, CU-6, CU-7, CU-8, CU-9, CU-10:** No material challenge.

## 2. Registry fidelity (my 1A findings)

- **F-01:** Meaning kept, but the row compresses away two open decisions that LA-1 made decisive: whether "completed" means all external effects finished or durable acceptance, and the p99 measurement window. Please keep both in the finding or its gate, since either can change the conclusion.
- **F-02 / F-03 (split of LA-2), F-04, F-05, F-06, F-07, F-08, F-09, F-12:** Meaning kept. The split of LA-2 is sound.
- **F-10 / F-11 (split of LA-10):** Meaning kept. F-10 is registered P1 where I suggested P2; I accept P1 because the caller-contract mechanism as worded by M-8 and CU-9 is broader than my read-after-write point.

## 3. New material finding

| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| LA-12 | The inputs do not say whether the current synchronous path completes the 800 r/s, 60 s burst within the 250 ms p99. "70% CPU during peak" covers only the database, at an unstated rate. Without this baseline, neither "keep it" (A-1) nor "replace it" is shown to meet the budget, so the first gate should measure the current path under the burst. | Observed omission / High | P1 (gate) |
