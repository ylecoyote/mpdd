# Larrynator, Iteration 1B (cross-critique)

Static review only. Nothing executed. Line anchors are to `task.md`.

## 1. Challenges to curlytron

**C1. The trigger in curlytron-2 does not do what it is offered for (F-02, F-07).**
A trigger that fills only on positive evidence leaves NULL on any old-instance or batch row without a pilot key. That is presumably most of the roughly 97% (Inferred), so NOT NULL still fails or rejects those inserts unless the writers are changed or the trigger guesses `USD`. "Without coordinating their deploys" does not hold.

**C2. Its proposal check counts the benefit and understates the cost (F-07, F-09).**
The app must still derive the currency, so the trigger adds another implementation of the rule, inside the database, with unstated engine support and unmeasured cost on every write (task.md:8). It contains the writer problem without removing it. I would not select it by default. It is justified only if the batch owner cannot change in time, and then it needs a non-pilot rule, an owner and a removal condition.

**C3. curlytron-5's P0 should stay P1 with a gate (F-06).**
The missing rule is Observed, but how often each case occurs is Unknown. The gate "no backfill until every metadata class has an approved outcome" holds the path without raising the priority. I agree that B gives no way to fill non-pilot rows, and F-06 should keep that explicit.

## Disputes and refinements elsewhere
- **moebot-4 is right and corrects my larrynator-3 remediation (F-05, F-06).** Counts by currency cannot detect offsetting mislabels. Reconcile by order ID against an independent pilot source, if one exists (existence Unknown), and use counts only as a secondary check.
- **curlytron-3's dual-write of `metadata` (F-03, F-04):** I support it. It should write one canonical key while readers accept both spellings. Whether any existing reader accepts only one spelling is Unknown and needs checking.
- I have no material dispute with moebot. Its 660 rows/s over 7 days and my 463 rows/s over 10 days are the same arithmetic over different durations. Neither is a capacity claim.

## 2. Registry check on my findings
- **F-01, F-03, F-04, F-05, F-06, F-07, F-08, F-09, F-11:** meaning kept. I accept P1 for F-03, the rollback half of larrynator-2.
- **F-10:** meaning kept. The "rows missed from old instances" part now sits in F-02, which is fine.
- **F-02:** one narrowing and one disagreement.
  - The narrowing: my "a lax engine might store an implicit value instead of rejecting" was dropped. It should stay as a conditional branch, because it would be silent.
  - The disagreement: "batch SQL unknown" overstates the uncertainty. The job's current SQL cannot name a column that does not exist yet, and B adds no default and no step to change the job (task.md:12, 23). Unless someone changes it, it writes no currency. What is unknown is whether the owner will change it, and how the engine treats the omission.
  - I therefore keep **P0 against B as written**, on the same footing as F-01 against A. It is not a blocker for amended B, where it becomes a gate.

## F-12 (orchestrator)
**Accept** as Assumed, Low, P2. An insert without a column list, or a reader that depends on row shape, could break at the add-column step, before any constraint. Engine and client behaviour are not stated. Check it in the same review of the batch SQL that F-02 needs.

## 3. New finding
**larrynator-10:** B has no stage that switches application reads. It says "deploy code that writes it" (task.md:23) but not when any code may read the column. A reader released before the backfill is complete and reconciled would see NULL.
- **Basis:** Observed omission; consequence Assumed, since whether the app needs to read it under B is not stated.
- **Confidence:** Medium. **Priority:** P2. It is related to F-05, but the consumer and the failure differ.
- **Remediation:** add an explicit read-switch stage after reconciliation, and include it in the rollback order.

## 4. Position
**Amended B. Reject A as written.** Amendments:
1. Change every writer, including the batch job. No `USD` default and no trigger by default.
2. Approve a derivation rule, including non-pilot rows, with a quarantine outcome.
3. Gate Finance reads and app reads on reconciliation by order ID.
4. Enforce NOT NULL only after zero new NULLs across batch runs, using a method measured on a copy.
5. Roll back in reverse order and leave the column in place.

| Finding | My priority |
|---|---|
| F-01 | P0 (against A) |
| F-02 | P0 (against B as written) |
| F-03 | P1 |
| F-06 | P1, gating the backfill |
| F-12 | P2 |
| larrynator-10 | P2 |
