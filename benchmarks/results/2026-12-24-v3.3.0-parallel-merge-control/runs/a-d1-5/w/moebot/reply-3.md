# Moebot, Phase 3 (delta-only remediation and checks)

Full context retained. All checks are **Proposed**, none executed. No new material finding.

## New operating rules
- **A missed writer after NOT NULL:** the first response is the rehearsed constraint removal, never adding a default. Name who is paged for a night-time batch failure.
- **Timing:** run each DDL step outside the batch job and long reports (their schedules are open facts). After NOT NULL, observe one real batch run that inserts rows before releasing Finance.
- **Stale values (F-13):** decide which of column and `metadata` wins after new writers go live, before any repair. Without that rule, a mismatch is listed, not overwritten.

## Decision Gates
Every gate is unanswered. A failed or unanswered gate stops the step it guards.

| Gate (findings) | Method | Pass criterion | If it fails |
|---|---|---|---|
| D1 writers and readers (F-02, F-09, F-10, F-13) | Read the SQL and code of every insert, update and `SELECT *` path, batch included; name engine and version | Each path has an owner and a stated behaviour before, during and after the column exists; whether currency can change after creation is answered | No column added |
| D2 classification (F-01, F-04, F-11, F-14) | Read-only profile; test vectors: each spelling, both agreeing, both disagreeing, missing, blank, malformed, non-ISO, pilot ID with no key | Business owner approves every outcome, the "non-pilot is USD" rule and the allowed codes; no default on the column; unmatched input is never USD | No backfill |
| D3 Finance (F-03) | Named commitment | Owner agrees not to read until D7 passes | No column added; if the read cannot be withheld, redesign publication first |
| D4 rehearsal (F-07, F-08, F-15) | Matrix R below | All cells pass | Step held |
| D5 faults (F-06, F-08a, F-13) | Matrix F below | All cells pass | No production backfill |
| D6 capacity (F-15) | Before backfill, compare rehearsed log and storage growth with free space on the primary, each replica and backup storage | Growth times safety factor (open) fits each; runtime stop level set (open) | No backfill |
| D7 before NOT NULL, then release (F-02, F-04, F-13) | Old writers gone; batch ran, inserted >0 rows, derivation reviewed; reconcile by order ID | Zero NULLs; every independently listed pilot ID correct or explicitly unresolved with an owner; zero unexplained mismatches; NOT NULL confirmed; reconcile again before release | No constraint or no release |
| D8 budget (F-05) | Count blocked or failed requests in D4, restate remaining budget on the day | Predicted loss within a team-set ceiling (open) below the remaining minutes | Reschedule or change method |

If no independent pilot list exists, D7 reports classification completeness as **unverified** (known minimum plus unknown remainder), and a named owner decides whether to proceed.

**Matrix R: 10 cells** = 5 operations × 2 loads, on a production-sized copy with both replicas.

| Operation | L1: concurrent writes | L2: writes plus long-running reader or transaction |
|---|---|---|
| Add nullable column | R1 | R2 |
| Full backfill | R3 | R4 |
| Add NOT NULL | R5 | R6 |
| Remove NOT NULL | R7 | R8 |
| Drop column (full rollback) | R9 | R10 |

- Trials: 3 per cell (Provisional); all 3 must pass.
- Every cell: blocked and failed writes within the ceiling (open); replica lag below 30 s; log and storage growth recorded.
- R1, R5, R7, R9 and R3, R4 must complete.
- R2, R6, R8, R10 must either complete within the ceiling, or abort at the lock timeout (open) with schema unchanged and writes resumed. Aborting every time does not pass R1, R5, R7 or R9.

**Matrix F: 4 cells**, 30 trials each (Provisional), all 30 must pass.

| ID | Fault | Expected outcome |
|---|---|---|
| F1 | Live write sets currency on a row in the current batch | Live value retained |
| F2 | Backfill killed mid-batch, then resumed | Every expected ID filled as approved or listed unresolved; no non-null value overwritten |
| F3 | Old version changes `metadata` currency after fill | Reconciliation lists that order ID. Not applicable only if D1 shows no such path |
| F4 | Constraint removed, writers reverted, then redeployed | Inserts succeed; every NULL or mismatched ID detected, then filled or listed |

## Later Hardening (non-blocking)
- Remove the temporary `metadata` write after acceptance, with an owner and date.
- Ask Finance whether earlier reports summed pilot amounts as USD (F-12).
