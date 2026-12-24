# Moebot 1B: cross-critique

Requirements and static review only. Nothing executed.

## Challenges to larrynator

- **C1 (F-10, F-03):** "Update only `currency IS NULL` rows" protects new writes but also means a re-run never corrects a value written by a wrong mapping. Require a record of which order IDs the backfill set, and under which rule version, or a bad batch cannot be repaired or reverted without also touching application writes.
- **C2 (F-10):** The "463 rows/s" floor rests on a 10-day window that nothing in task.md supplies ("about two weeks" covers all stages, task.md:23). Drop it as a requirement; my own 660 rows/s over 7 days (moebot-6) has the same flaw and I withdraw it, so the rate comes only from a measured, lag-throttled run.
- **C3 (F-02):** "Zero new NULL rows over at least one full batch cycle" is too weak a gate, since one run need not exercise every insert path of an unseen job. Require inspection of the batch SQL and a committed change first, then several nightly runs as confirmation, and bound the NULL checks so that counting 400M rows does not itself cause the lag.
- **C4 (F-02 priority):** I keep P1, not P0: B's missing writer step is observed, but the batch job's behaviour is not, and enforcement is the last stage, so a gate can hold it. The "lax NOT NULL stores an implicit value" branch is unverified engine behaviour and should not carry any priority.
- **C5 (F-05):** Finance reading on creation is a supplied fact (task.md:13), so their deferral is a precondition for adding the column, not for a later switch point. Also, reconciliation by counts per currency can balance while individual orders are wrong; compare pilot orders by ID against the independent source.

## Disputed assertions by others

- **curlytron-2, trigger (F-02, F-07):** As proposed it fills only rows with positive pilot evidence and leaves non-pilot rows from old instances and the batch NULL, so NOT NULL still waits for every writer to change. It adds a fourth place to fail on the hot insert path (a trigger error can reject all orders), with engine support unknown, to do work a final sweep already does. I reject it as the default; revisit only if pilot values are needed before writers can change and the batch owner cannot act.
- **curlytron-5, P0 on the backfill (F-06):** P1 with a hard gate before the backfill. Nothing runs today, so the gate holds it.
- **curlytron-3, keep dual-writing `metadata` (F-04, F-03):** I support this; it should be an explicit condition of amended B.

## Registry check

- **F-10** drops part of moebot-6: storage or transaction-log growth and the disk headroom check (engine-dependent, Assumed). Please restore it.
- moebot-1 to 5, 7 and 8 keep their meaning (F-01, F-02, F-03, F-04, F-06, F-07, F-08, F-09, F-11).

## New material finding

- **moebot-9 (extends C1; relates F-03, F-10):** B's "revert that stage" has no defined operation for the backfill (task.md:23). Setting the column back to NULL would also erase values written by the new application, which may be the only record if it stops writing `metadata`. Basis: Inferred. Confidence: Medium-High. Reachability: on discovery of a wrong mapping. **P1.** Remediation: keep per-order provenance for backfilled rows, keep dual-writing `metadata`, and define correction as a forward re-run over only the recorded IDs.

## F-12

Accept at P2, Assumed. Reviewing the batch SQL and other writers and readers (already needed for F-02) closes it at no extra cost.

## Position

**Amended B. Reject A as written.** Preconditions: Finance agrees not to read the column until sign-off (before it is added); no default; mapping rule approved with a quarantine outcome; all writers inventoried and changed; each DDL step and reversal measured on a copy; ordered rollback written. If Finance cannot defer, neither proposal is ready.

Priorities: F-01 P0 (against A). F-02, F-03, F-04, F-05, F-06, F-07, F-08, F-09, F-10 P1. F-11, F-12 P2.
