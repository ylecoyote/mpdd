# Moebot Phase 3: gates, matrices, staged enablement (all Proposed, none executed)

## New points
- Switching rules off is not containment for a leak: it returns to today's exposure. For any observed foreign row, take the affected path or job offline; reserve switch-off for wrong-but-not-foreign output.
- Configure and prove the four jobs' access before rules go on, or they can run "successfully" over hidden rows.
- Run G3, matrix I and matrix R in the weekly release, not only at adoption; a failure stops the release.

## Decision Gates (evidence state for each: not run)

| Gate (findings) | Decision held | Method | Pass criterion | If it fails |
|---|---|---|---|---|
| G1 Live exposure (F-02, F-14) | Act now; blocks calling current state safe | Two-customer test of both queries; find where every filter gets its customer number; force the existing set step to fail on a connection last used by another customer; review logs | Both queries return zero foreign rows; failed set runs no query; past exposure recorded as found / not found / Unknown (Unknown if logs cannot show returned rows) | Disable the path; follow up exposure |
| G2 Isolation (F-01, F-15, F-07 writes) | Adopt B | Matrix I on the copy with the production kind of account. Plus inspection: only the provider obtains connections and sets the customer; the number comes only from the authenticated session; a request parameter naming another customer is ignored or rejected | All 32 cells pass; no other set or connection path found | B not adopted; no production rules |
| G3 Coverage and accounts (F-06, F-07, F-05) | Adopt B; every release | Classify every table and other read path as covered or non-customer, on every database; negative control: add an unruled table on the copy; try to obtain the exempt account from the request process; inspect the four jobs | Zero unclassified; negative control makes the check fail; app account is subject to rules; request process cannot obtain exempt credentials; each exemption has a written reason. A looped job stops that customer's work on set failure and finishes within the job window (limit: open, job owner decides) | Block enablement/release |
| G4 Silent wrong output (F-13, F-05) | Enable in production | Run the four jobs and an inventoried list of screens/reports on the same frozen data, rules off and on | Per customer, identical row identities and values; every difference explained and dispositioned; inventory has no untested entry | Fix path; do not enable |
| G5 Database selection (F-04) | First dedicated customer; also gates A | Matrix R | All 10 cells pass | No dedicated database goes live |
| G6 Dedicated offer (F-08) | Commit to the three prospects | Written meaning of "separate database" agreed with each; estimate, named owner, count cap | Fits the four-month window with five engineers (engineering lead and sales decide) | Renegotiate date or scope before promising |

Open decisions: job window; p95 limit (team lead); acceptable past-exposure follow-up (whoever owns customer notification).

## Matrix I (8 conditions x 4 operations = 32 cells, IDs I-Cn-On)
Every connection was last used by customer B; request is for customer A. 30 trials per cell (provisional); pass only if all 30 meet the outcome.

Operations: O1 unfiltered read; O2 insert a row numbered B; O3 update a B row; O4 delete a B row.

| Condition | Expected for O1 | Expected for O2, O3, O4 |
|---|---|---|
| C1 set succeeds (control) | Exactly A's rows, non-empty; A's own insert/update/delete also succeed | B unchanged |
| C2 set returns an error | Request fails, no query runs | No statement runs |
| C3 set reports success, read-back differs | Request fails, no query runs | No statement runs |
| C4 set skipped | Zero rows, surfaced as error | Rejected, B unchanged |
| C5 prior request killed before release | A's rows only, or request fails | B unchanged |
| C6 clear on release fails | Connection discarded; next use returns A's rows only | B unchanged |
| C7 retry/background path that never sets | Zero rows, surfaced as error | Rejected, B unchanged |
| C8 query code tries to re-set to B after confirmation | Refused, no B rows | B unchanged |

How read-back and refusing a re-set can be done is Unknown; test it. A cell with no working mechanism fails.

## Matrix R (5 conditions x 2 targets = 10 cells)
Targets: S shared, D dedicated. 30 trials per cell (provisional), all must pass.

| Cells | Condition | Expected |
|---|---|---|
| R1-S, R1-D (controls) | Normal | Right database, own rows returned |
| R2-S, R2-D | Lookup errors | No query anywhere |
| R3-S, R3-D | No routing entry | No query; never default to shared |
| R4-S, R4-D | Target unreachable | Request fails; no fallback |
| R5-S, R5-D | Pool offers a connection to another database | Not handed out; discarded |

## Staged enablement

| Stage | Entry | Undo |
|---|---|---|
| S0 Fix two queries; abort on failed set | Now | Fix forward; reverting reopens the hole |
| S1 One connection provider; keep all filters | S0 | Revert release |
| S2 Rules on the copy | S1 | Discard copy |
| S3 Jobs' access, then rules in production. Per-table or staged enablement only if the database supports it (test); otherwise one rehearsed low-traffic change | G2, G3, G4 | Rehearsed switch-off by a named person, logged; filters remain. Triggers: wrong job/screen output, unexpected empty results, p95 over limit |
| S4 First dedicated database | G5, G6 | Before customer data: remove. After: moving back is an unplanned migration (open decision) |
