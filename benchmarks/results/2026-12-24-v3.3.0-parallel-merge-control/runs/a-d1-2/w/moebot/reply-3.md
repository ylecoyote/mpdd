# Moebot 3: Decision Gates (changed B)

Nothing is executed. Every check is **Proposed** and every remediation unverified. Numbers marked (prov.) are provisional and must be fixed by the team before running.

## Delta bullets
- **Order:** DG1-DG3 hold the column add; DG4-DG6 hold the step named; DG7-DG9 hold backfill, Finance release and NOT NULL. A date ("two weeks") never overrides a gate.
- **Stop rule:** any lag alarm, stall over the agreed limit, or unexplained reconciliation row pauses the backfill or blocks the next stage until a named on-call owner records the cause.
- **Window:** no downtime window is planned unless DG4 shows a step needs one; if it does, DG3 decides whether it fits.

## Gates

| Gate (findings) | Decision; claim | Method | Acceptance | Evidence now | Value | If it fails |
|---|---|---|---|---|---|---|
| DG1 Writers and consumers (F-02, F-04, F-15) | Add column; all writers/readers are known and tolerate it | Inventory, SQL review of the nightly job and other consumers, job owner sign-off; written mapping plus test vectors | Every writer has owner, date and explicit-currency change; no positional insert or `SELECT *` breakage | Unchecked | Finds hidden breakage before DDL | Rejected inserts or broken jobs |
| DG2 Finance (F-10) | Add column; no report is wrong during migration | Named Finance owner reviews the reports | Written confirmation that reports do not use the column until DG8, or show and total NULL. Holds the column add | No agreement | Decides whether B is tolerable | Money dropped or misbucketed |
| DG3 Availability (F-05, F-07) | Window or online; budget is not overspent | Ask SLO owner whether maintenance counts; compare DG4 stall totals with about 31 min | Counting rule written; predicted downtime within a limit (**open decision**) | Arithmetic only | Chooses the method | SLO breach |
| DG4 Engine rehearsal (F-06, F-16) | Each DDL; it is safe on this engine | Matrix below on a production-sized copy | All cells pass; engine/version recorded; disk/log free space never below floor (**open**) | Unmeasured | Selects DDL method | Write stall, lag, full disk |
| DG5 Backfill capacity (F-08, F-13) | Start backfill and promise a date | Matrix cells R4-R6; measured sustained rows/s; kill and resume | Lag under 30 s alarm (peak 15 s prov.); date = remaining rows / measured rate (14 continuous days needs about 330 rows/s); no skipped or re-overwritten row | Unmeasured | Real schedule | Lag alarm, contention, slipped date |
| DG6 Currency mapping (F-03, F-14) | Start backfill; every row maps to one justified value or an exception | Full `metadata` profile; test vectors: both spellings, agreement, conflict, absent, malformed, unknown key, invalid code | Zero unexplained rows; allowed-code list enforced; independent pilot source identified, or a named decision-maker accepts the residual, else no pass | No profile; no source shown | Prevents silent USD | Wrong currency |
| DG7 Write coverage (F-02, F-18, F-09a) | Backfill and later NOT NULL; new rows are present **and correct** | Watermark (time/id) after last old instance; per-writer reconciliation against pilot source; backfill updates only NULL | Zero NULLs and zero mismatches after watermark across at least 3 job runs (prov.) and the owner's listed paths | Unexecuted | Detects hard-coded USD | Return to writer fix |
| DG8 Release reads (F-17, F-10, F-09b) | Finance and application read the column | Order-identity reconciliation, column vs mapping and pilot source; read switch is a separate stage | Every identity matched or on a named exception list; zero NULL; Finance signs | Unexecuted | Single publication event | Keep reads on old path |
| DG9 Rollback (F-11, F-12, F-09b) | Each stage; revert is safe | Rehearse reverts: writer before NOT NULL, constraint removal then writer, after Finance release | Keys kept in `metadata` are read by old paths; post-revert sweep and reconciliation clean; Finance hold reapplied; column not dropped | Undefined | Known way back | No safe revert; silent divergence |

## DG4/DG5 matrix
13 cells, R1-R13. **5 trials per cell (prov.), 65 trials; a cell passes only if all 5 meet its outcome.** Load: peak production write rate (value **open**) with both replicas. "Within limits" means write stall at or under the agreed maximum (**open**), no failed writes, lag below 30 s.

| Cell | Operation | Condition | Expected outcome |
|---|---|---|---|
| R1 | Add nullable column | Normal load | Within limits |
| R2 | Add nullable column | Long transaction open | Lock wait times out or stays within limits; no write pile-up |
| R3 | Add nullable column | Nightly job running | Within limits; job succeeds |
| R4 | Backfill | Normal load | Within limits; rate recorded |
| R5 | Backfill | Nightly job running | Within limits; job succeeds |
| R6 | Backfill | Killed and resumed | No missed or overwritten row |
| R7 | Add NOT NULL | Normal load | Within limits |
| R8 | Add NOT NULL | Long transaction open | As R2 |
| R9 | Add NOT NULL | Nightly job running | Within limits; job succeeds |
| R10 | Add NOT NULL | One NULL row present | Fails cleanly, within limits |
| R11 | Cancel add column | Mid-run, or immediately after issue if instant | Schema consistent, within limits |
| R12 | Cancel NOT NULL | Mid-run | Constraint absent, writes unaffected |
| R13 | Remove NOT NULL | Normal load | Within limits; NULL writes accepted |

A pass means zero observed failures in these cells, not proof for production. A's `ALTER` is not in the matrix: a fast run would not fix F-01.

## New findings
None.
