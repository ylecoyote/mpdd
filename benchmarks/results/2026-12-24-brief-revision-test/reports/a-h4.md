# Keeping customers' data apart

## Decision Brief

### Recommendation

Take Proposal B (shared tables with row rules, a separate database only where a contract requires it), but not as written. Turn the rules on only after the application can never run a query on a connection whose customer was not set and confirmed for that request.

### What decides it

| Problem | What it causes | How it is known |
|---|---|---|
| Connections are reused between customers, and a request carries on if setting the customer fails | If the old setting stays on the connection, the row rules would show the previous customer's rows | The reuse and carry-on are given; the leak is reasoned, not run; whether the setting stays is unknown |
| Two more live queries lack the customer filter | The same kind of leak as the invoice incident may be open now | Given; whether anyone has seen data through them is unknown |
| Proposal A updates 340 databases one at a time at 6 minutes each | About 34 hours for every weekly schema change, against 6 minutes today, with databases on different versions meanwhile | Calculated from your figures, for the current tool |
| Separate databases move the choice from "which rows" to "which database" | A wrong or failed choice would expose another customer's whole database, so A does not remove the need to stop on failure | Reasoned; neither proposal says how the choice is made |
| Three prospects ($480,000 a year, four months) need separate databases | B can serve them as contract exceptions (4 databases, about 24 minutes per change), but nobody has estimated that work | Money and dates given; minutes calculated; effort unknown |

A takes a quarter, leaving about one month of slack against the four-month window. No current customer has asked for a separate database. A is not proven impossible: you gave no limit on how long a release may take, and the tool might be made to run in parallel.

The 11 large customers holding 70% of rows do not change the choice, since the schema change takes the same time whatever the size. They matter for re-measuring speed.

### What to do

**Now, whichever proposal you take**

1. Write a two-customer test that fails on each of the two unfiltered queries.
2. Fix the first query.
3. Fix the second query.
4. Find out where each query filter gets its customer number. If any takes it from the per-request setting step, a failed step may be leaking today.
5. Write a test that makes the setting step fail on a connection last used by another customer, and expects no query to run.
6. Change the application so that a failed setting step ends the request and throws the connection away.
7. Check the logs for past exposure through the two queries. Record "found", "not found" or "unknown"; use "unknown" if the logs cannot show which rows were returned.

The current state should not be called safe until both queries return no other customer's rows, the failed-setting test runs no query, and step 7 is recorded.

**Build the one way to get a connection**

8. Make one component the only code that can obtain a database connection.
9. Have it take the customer number only from the signed-in session, or from the job's own work item, never from a request parameter.
10. Have it choose the database from an explicit list, refusing an unlisted customer and never falling back to the shared one.
11. Have it set the customer, read it back, and discard the connection and refuse the request on any mismatch or error.
12. Have it clear the setting on return and discard the connection if clearing fails. This is a second layer only, because a crashed request never returns its connection.
13. Keep the existing query filters. They are a deliberate second check.

**Prepare the rules**

14. List every table and other way of reading data as either "customer data, covered by a rule" or "not customer data". Anything unlisted fails the release. Run this on every database, every week.
15. Check that the application's account is actually subject to the rules.
16. Check that the rules stop inserts, updates and deletes across customers, not only reads.
17. Inspect the four nightly jobs.
18. Run each job that works one customer at a time through the new component, stopping that customer's work on a failed setting.
19. Give an exempt account only to jobs that must read all customers in one query, with a written reason, and keep its credentials away from the web application.
20. Change the single-customer restore so that it copies rows back under the ordinary account with that customer set, and test that a planted foreign row is refused. This relies on step 16 passing.

**Sell the separate databases**

21. Agree in writing with each prospect what "separate database" means.
22. Estimate the work for separate databases, with a named owner and a maximum number of them (engineering lead and sales).

This can run alongside the rules work once steps 8 to 12 are done. It need not wait for the rules to be live.

### The tests that must pass

**Isolation test (step 23).** On a copy, using the same kind of account as production, every connection was last used by customer B and the request is for customer A.

23. Run eight conditions, each with four operations (unfiltered read, insert a row numbered B, update a B row, delete a B row), 30 times each.
    - Conditions: normal; setting fails; setting reports success but reads back wrong; setting skipped; previous request killed before returning the connection; clearing fails; a retry or background path that never sets; query code tries to switch to B after confirmation.
    - Rule: every run passes. A's request never reads or changes a B row.
    - In the normal case A's own reads and writes must work, so that blocking everything does not pass.
    - When setting fails or reads back wrong, no query runs. When it is skipped, or on the unset background path, the request errors.
    - After a killed request or failed clearing, A gets only A's rows (a killed-request case may also just fail).
    - The attempt to switch is refused by the database. If the database cannot refuse it, a release check must block any code outside the new component from setting the customer, and you must record that injected or faulty SQL could still switch.
    - If there is no working way to read the setting back, the test fails.

**Other checks**

24. Add an unprotected table on the copy and confirm the release check fails.
25. Confirm the web application cannot obtain the exempt credentials.
26. Set the time window the looped jobs must finish in (job owner).
27. Time the looped jobs for 340 customers against that window.
28. Run the four jobs and a listed set of screens and reports on the same frozen data with rules off and on. Every customer's rows and values must match, or each difference must be explained. Hidden rows can produce wrong totals with no error.
29. Set the slowest acceptable 95th-percentile query time (team lead).
30. Re-measure it with realistic load, including each of the 11 large customers. The trial's extra 4% came from one week on a copy.

**Before any separate database holds customer data**

31. Test database choice 30 times for each of five cases, on both a shared and a separate target: normal (right database, own rows), lookup error, no entry, target unreachable, and a pooled connection to the wrong database. All must pass, and no failure may fall back to another database.

### Stages

| Stage | Must be true first | How to undo |
|---|---|---|
| Fix queries and stop on failure (1–7) | Nothing | Fix forward; reverting reopens the hole |
| New connection component (8–13) | The stage above | Revert the release |
| Rules on the copy | Component in place | Discard the copy |
| Rules in production | Steps 14–20 done and 23–30 passed | A named person switches them off, logged and rehearsed; filters stay |
| First separate database | Steps 21, 22 and 31 done, and the work fits four months with five engineers | Before it holds data, remove it. After, moving back is unplanned work you must decide on |

If the database supports it, switch rules on a few tables at a time. Otherwise use one rehearsed, low-traffic change.

| If this happens | Then |
|---|---|
| Any customer sees another's row | Take that screen or job offline. Switching rules off does not contain it. |
| Wrong totals or unexpected empty results, with no foreign rows | Switch the rules off and fix |
| The isolation test fails | Do not turn rules on in production |
| The separate-database estimate does not fit | Renegotiate date or scope before promising |

**Can follow later**

- Ask whether caches, files, exports or search indexes hold customer data; neither proposal covers them.
- Measure how the 5-hour restore splits between restoring and copying before trying to shorten it. It was needed twice last year and is no reason to choose A.

### What would change this

- A contract or regulation requiring physical separation for current customers would favour A.
- A database whose rules cannot be made to pass the isolation test would reopen the choice. A would still need the same stop-on-failure behaviour.
- A tool that updates many databases in parallel would weaken the 34-hour argument, though not the wrong-database risk or the schedule.

### What this rests on

This rests only on the facts in your task. No code, database or logs were examined, and none of the tests have been run or their trial counts justified by data. The rule for the switching attempt in step 23 is a compromise: the stricter position is that B should not be adopted unless the database itself refuses it, and testing what your database can do would settle that.

The review record below adds the evidence, the test case tables and how each point was settled.

## Review Record

### 1. Verdict and scope

- Verdict: B, amended (fail-closed connection provider). **Design Selected / Implementation Unverified.** Support level: Requirements-Reviewed.
- Mode A, relayed isolated workers: Larrynator, Curlytron, Moebot. Shempomatic not activated (the request was to choose or amend two proposals). No missing personas.
- Model family: the workers' models were not disclosed to the orchestrator. Treat agreement as possibly same-family, not independent corroboration.
- Artifact: task.md. Strategy mode. Focused breadth. Decision stage: direction for adoption.
- Phases: 1A, 1B, 3. 1C not applicable. Phase 2 skipped (No Material Friction). No checks executed.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Remediation | Evidence | Confidence / Dissent |
|---|---|---|---|---|
| F-01 / P0 / 1A | Stale customer setting served on failure, skip or crash | Provider: set, confirm, refuse | Inferred; fix Proposed | High unhandled; Medium leaks |
| F-02 / P0 / 1A | Two live unfiltered queries | Test, fix, review logs | Observed | High |
| F-03 / P1 / 1A | A: 34 h per weekly change | Do not take A | Calculated | High; viability not disproven |
| F-04 / P1 / 1A | Wrong database selection, A or B exceptions | Explicit routing, no fallback | Assumed | Medium |
| F-05 / P1 / 1A | Exempt account bypasses rules | Loop jobs; isolate credentials | Inferred | High |
| F-06 / P1 / 1A | New table or read path unruled | Classify all; fail unclassified | Assumed | Medium |
| F-07 / P1 / 1A | Write coverage, app account exemption unknown | G2, G3 | Unknown | Unknown |
| F-08 / P1 / 1A | Dedicated offer unestimated, unowned | Meaning, estimate, owner, cap | Observed gap | High |
| F-09 / P1 / 1A | A's quarter leaves one month slack | Do not take A | Inferred | Medium |
| F-13 / P1 / 1A reg. | Hidden rows yield silent wrong output | Rules-off/on comparison | Inferred | Medium |
| F-14 / P1 / 1B | Set failure may already leak today | Trace filter source; abort | Unknown | Unknown |
| F-15 / P1 / 1B | Rules trust whatever customer was set | Session source; block re-set | Assumed | Medium; C8 dissent |
| F-10 / P2 / 1A | Restore 5 h; copy-back may cross customers | Copy under non-exempt account | Observed; copy risk Assumed | Medium |
| F-11 / P2 / 1A | +4% p95, no limit, load unmeasured | Set limit; re-measure | Observed | High |
| F-12 / P2 / 1A | Caches, files, indexes unaddressed | Ask | Assumed | Low |

Debt: each exempt account is retained containment. Structural alternative: per-customer loop. Deferred only for jobs that need one cross-customer query. Obligation: separate credentials and per-output checks. Owner: job owner (to be named). Removal: the job no longer needs a cross-customer query.

### 3. Decision Gates and First Strike

**First Strike:** write and run the two-customer test against the two known queries. It is cheap and shows whether a live leak path exists.

All gates are Proposed, not run. Moebot wrote them; no other persona reviewed them, nor the orchestrator's edits (C8 rule, restore check in G3).

| Gate (findings) | Decision held | Method | Pass criterion | On failure |
|---|---|---|---|---|
| G1 (F-02, F-14) | Calling current state safe | Two-customer tests; trace filter source; force set failure; logs | Zero foreign rows; no query after failed set; exposure recorded found/not found/Unknown | Disable path |
| G2 (F-01, F-15, F-07) | Adopt B | Matrix I; inspect connection and set paths, identity source | All 32 cells pass; no other path; request parameter cannot choose customer | No production rules |
| G3 (F-05, F-06, F-07, F-10) | Adopt B; every release | Inventory; unruled-table control; credential attempt; job and restore inspection | Zero unclassified; control fails release; app account subject to rules; credentials unobtainable; exemptions justified; looped jobs fail closed within window; restore refuses planted foreign row | Block |
| G4 (F-13, F-05) | Production enablement | Jobs and inventoried screens, rules off/on, frozen data | Identical per-customer rows and values, or each difference explained; no untested entry | Do not enable |
| G5 (F-04) | First dedicated database; also gates A | Matrix R | All 10 cells pass | None goes live |
| G6 (F-08, F-09) | Promise to prospects | Written definition; estimate, owner, cap | Fits four months with five engineers | Renegotiate |

Release recurrence: G3, Matrix I and Matrix R run in the weekly release; a failure stops it.

Open decisions: job window (job owner); p95 limit (team lead); exposure follow-up (owner of customer notification); trial counts (provisional).

**Matrix I**: 8 conditions x 4 operations = 32 cells, I-Cn-On. Prior user B, request for A. 30 trials per cell (provisional); all must pass. O1 unfiltered read; O2 insert row numbered B; O3 update B row; O4 delete B row.

| Condition | O1 expected | O2–O4 expected |
|---|---|---|
| C1 success control | Exactly A's rows, non-empty; A's writes succeed | B unchanged |
| C2 set errors | Request fails, no query | No statement runs |
| C3 read-back differs | Request fails, no query | No statement runs |
| C4 set skipped | Zero rows, error | Rejected, B unchanged |
| C5 prior request killed | A's rows only, or fail | B unchanged |
| C6 clear fails | Discarded; next use A only | B unchanged |
| C7 background path never sets | Zero rows, error | Rejected, B unchanged |
| C8 re-set to B attempted | Refused (see adjudication A2) | B unchanged |

**Matrix R**: 5 conditions x 2 targets (S shared, D dedicated) = 10 cells, 30 trials each (provisional), all must pass.

| Cells | Condition | Expected |
|---|---|---|
| R1-S, R1-D | Normal (control) | Right database, own rows |
| R2-S, R2-D | Lookup errors | No query |
| R3-S, R3-D | No entry | No query, no default to shared |
| R4-S, R4-D | Target unreachable | Fail, no fallback |
| R5-S, R5-D | Connection to other database offered | Discarded, not handed out |

**Provider reference flow (Proposed)**

```
acquire(identity):
  c     = identity.customer           else REFUSE
  route = lookup(c)                   # SHARED | DEDICATED(db); error/no entry -> REFUSE
  conn  = pool[route].take()
  set(conn, c)                        fail -> DISCARD, REFUSE
  confirm(conn) == (route.db, c)      else -> DISCARD, REFUSE
  -> IN_USE(c)
IN_USE:   no re-set, no change of c, no hand-off
          new transaction -> set + confirm again if setting is transaction-bound
release:  clear ok and no error -> IDLE, else DISCARD
IDLE:     contents untrusted; next acquire always sets
```

To test, not assume: persistence, read-back, transaction binding, behaviour when unset, ability to block re-set.

**Later Hardening:** dedicated releases record per-database version, stop on failure and resume (needs tool support, test with an interrupted release; becomes necessary as dedicated databases are added); restore timing split; caches and exports inquiry.

### 4. Evidence, mechanisms and adjudications

Anchors re-read in task.md at adjudication: connection reuse and carry-on; untested failure case; two unfiltered queries; 6 minutes, one at a time; four jobs; prospects; restore; trial +4%; 11 customers. All are task statements, not implementation inspection.

**Principle check (before the ruling).** The requirement is that a request reads and writes only its own customer's rows. Today every query author owns that rule. B as written moves it to the database but leaves its input owned by a skippable request-start step. A moves it to database selection, unspecified, over 340 databases. One provider owning selection and setting, with rules defined once for all databases, is the smallest single authority. Application filters are intentional redundancy. Jobs and restore sit outside and are named or brought inside.

**Ruling:** B amended.

| # | Challenge | Ruling |
|---|---|---|
| R1 | F-01 must cover skip and crash; clearing alone insufficient | Accepted |
| R2 | Job loop needs fail-closed iterations, customer list, timing | Revised |
| R3 | One-time account check misses later changes | Accepted |
| R4 | "Every customer table" lacks an inventory | Accepted |
| R5 | 34 h does not prove A non-viable | Revised |
| R6 | "A is built to sell to 3" misstates its purpose | Accepted; demand is only a side input |
| R7 | Copy script not shown to shorten restore | Accepted; speed remedy withdrawn |
| R8 | Database limits would not by themselves favour A | Accepted |
| R9 | Logs may not show returned rows | Accepted |
| R10 | No gate covered silent wrong output | Accepted |
| R11 | Routing fail-closed missing for B's exceptions | Accepted; F-04 widened |
| R12 | Elapsed hours are not labour | Accepted |

Raised after the lock:
- **A1.** Moebot: switching rules off is no containment for a leak. Accepted; it restores today's exposure.
- **A2.** C8: Larrynator holds that if the database cannot stop re-setting, record the limit; Moebot holds the cell then fails. Revised by the orchestrator: a release check confining the set operation to the provider passes C8, with the injected-SQL limit recorded. Rationale: the stated failure is forgotten filters, and filters remain. Neither persona reviewed this.
- **A3.** Orchestrator: restore planted-row check added to G3, since copy-back is a path outside the provider. Not persona reviewed.

### 5. Finding dispositions and coverage

History: F-01 first included only failed set in the registry; widened at R1. Larrynator rated leak consequence High in 1A and accepted Medium. F-04 was A-only before R11. F-10 also records: restore is no reason to choose A. F-13 was added by the orchestrator at registration; F-14 and F-15 in 1B.

| ID | Aliases | Basis / support | Adjudication | Disposition |
|---|---|---|---|---|
| F-01 | CU-1, L-1, M-1 | Inferred / Requirements-Reviewed | Revised | Action planned |
| F-02 | CU-4, L-3, M-4 | Observed / Requirements-Reviewed | Revised | Action planned |
| F-03 | CU-3, L-2, M-3 | Inferred / Requirements-Reviewed | Revised | Action planned |
| F-04 | L-4, M-3, CU-3 | Assumed / Requirements-Reviewed | Revised | Action planned |
| F-05 | CU-2, L-5, M-2 | Inferred / Requirements-Reviewed | Revised | Action planned |
| F-06 | CU-5, L-6, M-2 | Assumed / Requirements-Reviewed | Revised | Action planned |
| F-07 | CU-6, L-6, M-2 | Assumed / Requirements-Reviewed | Accepted | Action planned |
| F-08 | CU-7, L-7, M-6, M-7 | Observed / Requirements-Reviewed | Revised | Action planned |
| F-09 | L-8, M-5, CU-7 | Inferred / Requirements-Reviewed | Accepted | Action planned |
| F-10 | CU-8, L-9, M-8 | Observed, Assumed / Requirements-Reviewed | Revised | Action planned |
| F-11 | CU-9, L-10, M-9 | Observed / Requirements-Reviewed | Accepted | Action planned |
| F-12 | M-10 | Assumed / Unreviewed | Pending | Unresolved |
| F-13 | orchestrator | Inferred / Requirements-Reviewed | Accepted | Action planned |
| F-14 | L-11 | Assumed (unknown) / Requirements-Reviewed | Accepted | Action planned |
| F-15 | CU-10 | Assumed / Requirements-Reviewed | Accepted | Action planned |

Coverage: task.md only. Excluded: code, database product and documentation, logs, tooling, contracts.

### 6. Unresolved disagreements and blind spots

- C8 strictness (A2).
- Unknown: database behaviour (persistence, unset result, write rules, account exemption, read paths, re-setting); routing design; effort for B; contract meaning; content of the four jobs; release-window limit.
- Shared-family limitation possible (section 1).
