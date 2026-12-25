# Curlytron 3: replacement text

**Summary.** Checkout failed on Tuesday [date] from 14:09 to 14:49 (40 minutes). Customer impact: not yet measured.

**Root cause.** A 14:02 change raised each application server's connection maximum from 50 to 200. Routine scaling for a promotional email (10 to 16 servers) then allowed up to 3,200 connections against a database limit of 2,000. We infer this from the 14:09 refusals and recovery after the undo; connection counts and database errors: [to be confirmed].

**Contributing factors.** Review did not consider the database limit; no connection alert; test environment reaches only 400; response analysis pending.

**Actions** (dates: [to set])

| Action | Owner role | Done when |
|---|---|---|
| Set a connection budget and server maximum; define behaviour at maximum; no pool increase until enforced | Platform | Automated check rejects excess from pool, server-maximum or database-limit changes |
| Fix peak-time waiting, still occurring | Application (proposed) | Measured, fixed within budget, load-tested |
| Alert on database connections | Platform | Fires in lowered-threshold test |
| Show recent changes with pages; runbook checks them early; explain 11-minute undo | On-call lead (proposed) | Exercise passes; explanation recorded |

## New detail (not for the published text)
- Keep one budget record: safe limit L (lower of database limit and memory budget), reserve R, server maximum S. Check `pool <= floor((L - R) / S)`; this is a ceiling, not a target. An unset L, R or S fails the check.
- S must include any temporary extra servers during deploys or restarts, if the platform creates them (not stated).
- Removed actions 1 to 3 need no replacement owner: do not raise the limit; no email approval.

## Gates
- Release: recompute 40, 400, 2,000 and 3,200 from task.md; unknowns remain bracketed. Fail otherwise.
- Before any pool increase: check demonstrably rejects one over-budget case for each of pool, S and L (Proposed, not executed).
