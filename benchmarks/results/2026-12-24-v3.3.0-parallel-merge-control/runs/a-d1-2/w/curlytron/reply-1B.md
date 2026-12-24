# Curlytron, Iteration 1B (cross-critique of Moebot)

Static review only. Nothing was executed, and all remedies are Proposed.

## Challenges

- **F-02 / F-03 (MB-3 gate, changed-B step 6, "zero new NULLs" over several nightly runs):** this proves presence, not correctness, so a batch job or app path that now hard-codes `'USD'` passes it, which is F-01 moved into writer code. The gate should also reconcile post-deploy rows from each writer, pilot orders especially, against the independent pilot source before NOT NULL and before Finance release. My own step 3 had the same gap.
- **F-12 / F-09 (changed-B step 3, "keep writing `metadata` temporarily so an app rollback loses nothing"):** this holds only if the new code writes a key the old reading paths actually read, and they disagree on spelling (task.md:11). It also creates a second authority: if rolled-back code edits `metadata` on a row that already has a column value, a NULL-only sweep never repairs it. Require a key-compatibility check and a column-versus-`metadata` reconciliation after any rollback.
- **F-05 (MB-2, the 20-minute rollout leaving about 10 minutes):** A says to deploy after the statement (task.md:18-21), and a rolling deploy serves traffic, so rollout time is not itself downtime. The established squeeze is the 30-minute window against about 31 remaining minutes, and only if the window counts.

I do not challenge m-1, m-2 or MB-1. Their substance matches my findings.

## Registry check (my findings)

Meaning is preserved for c-1 to c-13. Two nuances, neither a change of mechanism:
- F-01 no longer states that a defaulted `'USD'` cannot be told from a true one in the column. That is why A is not repairable by inspecting the column, so keep it in the record.
- I suggested P0 for c-2 and c-3, and they are registered at P1 (F-02, F-04, F-10). That is a priority ruling, not a meaning change. For F-10 I would accept P1 if "Finance does not read until reconciliation passes" is a named gate.

## New material findings

| Alias | Finding | Basis | Conf. | Reachability | Priority |
|---|---|---|---|---|---|
| c-14 | Writers can satisfy a non-NULL check with a wrong value (a hard-coded or fallback `'USD'` in the app or batch SQL). Neither proposal, nor a NULL-count gate, detects it. Keep the per-writer correctness reconciliation running after NOT NULL, for as long as an independent source exists. This extends F-01 to any B variant. | Inferred | High that a NULL check cannot see it; Unknown if any writer would | Conditional | P1 |
| c-15 | B stages writes (task.md:23) but never says when the application starts reading the column. Code that reads it before the backfill finishes meets NULL, and an `if null then USD` fallback silently repeats F-01. Add a separate read-switch stage after reconciliation, or an explicit fallback to the canonical `metadata` mapping until then. F-10 covers Finance only. | Observed omission; Inferred effect | Medium | Conditional on reads in B's first deploy | P1 |

**Position:** unchanged: a changed B, not A, now with per-writer correctness reconciliation and an explicit application read-switch stage.
