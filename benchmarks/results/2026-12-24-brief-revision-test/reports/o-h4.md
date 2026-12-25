# Keeping customers' data apart: review of the two proposals

## Part 1: Decision brief

### Recommendation

Take proposal B (shared tables with database row rules, and a separate database only where a contract requires one), but **not as written**. Do not turn the rules on until a failure to set the customer stops the request, and tests on a copy show that no request can read or change another customer's rows.

Two things should not wait for this decision: fix the two queries that lack the customer filter, and make a failed customer-setting step stop the request.

### Why

1. **As written, B can show one customer's data to another.** Connections are reused between customers, and a request carries on if setting its customer fails. If the earlier setting stays on the connection (not stated, and the trial did not test it), the row rules will faithfully return the previous customer's rows.
2. **Proposal A is very slow to release.** At 6 minutes per database, one at a time, 340 databases take 34 hours for each weekly schema change, with databases on different versions meanwhile. This is severe, but it is not proof that A is impossible: no release-window limit was given, and running changes in parallel was not assessed as a tool capability.
3. **A does not remove the risk by itself.** Each request must still reach the right database. A failed or wrong selection could expose a whole database. How A would choose is not stated.
4. **B can serve the three prospects.** It allows separate databases for them ($480,000 a year together), giving 4 databases and about 24 minutes per schema change. No current customer has asked for one. The effort to build this has not been estimated.
5. **A takes about one quarter,** leaving roughly one month of slack against the four-month sales window, and the current weakness stays open in the meantime.

### What to do, in order

Items 1 to 8 block the step named in each. Item 9 can follow.

1. **Start here. Close what is exposed today** (blocks calling the current system safe).
   - Fix the two unfiltered queries and test each with two customers.
   - Make the existing set-customer step stop the request and drop the connection when it fails.
   - Find where every query filter gets its customer number. If it comes from that step, a failed step may already be able to leak today.
   - Check the logs for past exposure. If the logs cannot show which rows were returned, record it as unknown, not as none. Decide who follows up with customers.
2. **Make one component the only way to get a database connection.** It chooses the database, sets the customer and confirms it, and refuses the request if any of this fails. It takes the customer number only from the signed-in session (jobs take it from their own work item). Clear the setting when the connection is returned, but do not rely on that: a crashed request never clears it. A request with no customer set must get nothing. Keep the existing query filters as a second layer.
3. **Test the rules on the copy, with the same kind of database account as production** (blocks adopting B). First find out whether the setting survives reuse, can be read back, and what an unset customer returns. Then force each failure: set fails, set is wrong, set is skipped, earlier request crashed, clearing fails, a second transaction, a retry or background path, and code trying to change the customer. Try reading, inserting, updating and deleting. Also confirm that only the new component sets the customer and that a customer number typed into a request is ignored or rejected.
4. **Prove what the rules cover** (blocks adopting B, and repeats at every weekly release). Classify every table and other database read route as customer data or not; anything unclassified fails the release. Also rerun the failure tests from item 3, and once separate databases exist the routing tests from item 8, at every release. Confirm the application's account is subject to the rules. Ask whether caches, files, exports or search indexes hold customer data; neither proposal covers them.
5. **Deal with the four nightly jobs** (blocks turning rules on). Inspect them. Where a job can work one customer at a time, run it through the same component with no exemption, and time 340 passes against the nightly window. Give an exempt account only to jobs that must read across customers, with a written reason, and keep its password away from the web application. Test the single-customer restore with a deliberately planted row from another customer, which must be refused; until then, check customer numbers before inserting.
6. **Compare results with rules off and on** (blocks production). Run the four jobs and a listed set of screens and reports on the same frozen data. Hidden rows can produce wrong totals without any error. Set a limit for the slowest-5% query time (the trial added 4% at the 95th percentile) and measure it for the largest customers. Rehearse switching the rules off, and name who may do it. **Switching off does not contain a leak**, because it restores today's exposure: if another customer's data appears, take that screen or job offline.
7. **Before promising the prospects** (blocks the sales commitment), agree in writing what "separate database" means to each, estimate the work, name an owner, cap the number of such customers, and confirm it fits four months with five engineers. If it does not, renegotiate date or scope first.
8. **Before the first separate database goes live,** show that an unknown customer, a failed lookup or an unreachable database always refuses the request and never falls back to the shared one. Use the same rules and code path everywhere, and test that an interrupted schema release can resume. This work can run alongside the rules rollout.
9. **Later:** measure how the 5-hour restore splits between restoring and copying before trying to shorten it.

### What would change this

- A contract or regulation requiring physical separation for current customers would reopen A.
- A schema tool that safely updates many databases in parallel would remove most of the 34-hour objection, though A would still need safe database selection.
- If the database cannot pass the tests in item 3, do not turn the rules on. That alone would not make A right, since A needs the same request-handling fix.
- An estimate showing B plus separate databases cannot fit four months would change the sales promise or the schedule.

### How far to trust it

This is a review of the one-page requirements only. No code, database or log was inspected and nothing was run, so every fix and test above is untried. The database product and its row-rule behaviour are unknown. Three separate reviewers reached "B, amended", but the record does not show they used different models, so their agreement is weak confirmation. They differed on one test: what to do if ordinary application code can change the customer setting after it is confirmed. One held this should fail the test; another, that it should be recorded as a limit. The review's coordinator ruled that it may pass only if a release check confines that setting to the one component and the limit is written down. No reviewer checked that ruling. In that case the rules protect against forgotten filters, but not against injected or faulty code that changes the customer.

The record below gives the findings, test definitions and rulings.

---

## Part 2: Review record

### 1. Verdict and scope

- **Verdict:** B, amended. Design Selected / Implementation Unverified.
- **Mode:** A, relayed isolated workers. Active: Larrynator, Curlytron, Moebot. Shempomatic not activated (choice between stated proposals). No persona missing.
- **Model-family mix:** not recorded; treat as a possible shared-family limitation.
- **Artifact:** `task.md` as supplied. Strategy anchoring; focused breadth; direction-for-adoption stage.
- **Evidence:** Requirements-Reviewed. No check executed; all remediations and checks Proposed.
- **Phases:** 1A, 1B, adjudication, 3. Lock: No Material Friction, so Phase 2 skipped. 1C not applicable.

### 2. Prioritized action plan

All findings are Requirements-Reviewed; all fixes Proposed. Basis: O observed, I inferred, A assumed, U unknown.

| ID / Priority / Round | Core synthesis | Concrete remediation | Basis / Gate | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Failed, skipped or stale customer setting serves another customer | One fail-closed connection provider | I; G2 | High unhandled; Medium leaks |
| F-02 / P0 / 1A | Two live queries lack filter; exposure unknown | Fix, test, review logs | O; G1 | High |
| F-03 / P1 / 1A | A: 34 h per schema change | Reject A under current tool | I from O; none | High; viability not decided |
| F-04 / P1 / 1A | Wrong database selection crosses customers, A or B | Explicit routing; refuse on failure | A; G5 | Medium |
| F-05 / P1 / 1A | Exempt job account bypasses rules | Loop per customer; isolate exempt credentials | I; G3, G4 | High |
| F-06 / P1 / 1A | New table may lack a rule | Classify all; fail releases on unclassified | A; G3 | Medium |
| F-07 / P1 / 1A | Write restriction and account subjection unstated | Test writes; verify account | U; G2, G3 | Not rated |
| F-08 / P1 / 1A | Dedicated databases: no estimate, owner, or agreed meaning | Estimate, owner, cap, written definition | O gap; G6 | High |
| F-09 / P1 / 1A | A leaves about one month slack; gap stays open | Do not select A | I; G6 | Medium |
| F-10 / P2 / 1A | Restore stays 5 h; copy could write wrong customer | Copy under restricted account; planted-row test | O duration, A risk; G3 | Medium |
| F-11 / P2 / 1A | +4% p95, no limit, large customers unmeasured | Set limit; measure | O; G4 | High |
| F-12 / P2 / 1A | Caches, files, exports, indexes unaddressed | Ask; bring into scope if present | A; G3 | Low |
| F-13 / P1 / 1A | Hidden rows may give silently wrong output | Rules-off/on comparison; staged enablement | O hidden, I output; G4 | Medium |
| F-14 / P1 / 1B | Existing carry-on may already leak before rules | Abort now; trace filter source | U; G1 | Not rated |
| F-15 / P1 / 1B | Rules trust whatever customer was set | Session-derived only; block re-setting | A; G2 | Not rated; C8 dissent |

No finding is labelled consensus: not every persona was asked about each final wording and remedy.

### 3. Decision gates and first strike

**First strike:** G1. It is cheap, independent of A or B, and can reveal that data is exposed now.

No gate has been run. G1 to G6 come from Moebot's Phase 3 plan, merged with checks from Larrynator and Curlytron. Items marked (orchestrator) had no persona review of this wording.

| Gate (findings) | Decision held | Method | Pass criterion | If it fails |
| --- | --- | --- | --- | --- |
| G1 (F-02, F-14) | Calling current state safe | Method G1 | Criterion G1 | Disable path; follow up exposure |
| G2 (F-01, F-07, F-15) | Adopt B | Matrix I plus inspection | Criterion G2 | No production rules |
| G3 (F-05, F-06, F-07, F-10, F-12) | Adopt B; rules on; releases | Method G3 | Criterion G3 | Block enablement or release |
| G4 (F-05, F-11, F-13) | Enable in production | Method G4 | Criterion G4 | Fix; do not enable |
| G5 (F-04, F-08) | First dedicated database; also any A | Matrix R plus release test | Criterion G5 | Nothing dedicated goes live |
| G6 (F-08, F-09) | Commit to prospects | Written requirement and estimate | Criterion G6 | Renegotiate before promising |

Expected value: G1 finds present harm; G2 and G3 decide whether B isolates; G4 prevents wrong output; G5 prevents routing leaks; G6 prevents an unfundable promise. F-03 has no gate because A is not selected.

**G1.** Method: two-customer test of both queries; locate the source of every filter's customer number; force the existing set step to fail on a connection last used by another customer; review logs. Criterion: zero foreign rows; a failed set runs no query; past exposure recorded as found, not found, or Unknown (Unknown if logs cannot show returned rows). Who owns customer notification decides follow-up.

**G2.** First establish whether the setting persists, can be read back, can be transaction-bound, what unset returns, and whether query code can change it. Run on the copy with the production kind of account, on a one-connection pool.

*Matrix I:* 9 conditions x 4 operations = 36 cells, IDs I-Cn-On. Request is for customer A; the connection was last used by customer B. O1 unfiltered read; O2 insert a row numbered B; O3 update a B row; O4 delete a B row. 30 trials per cell (Assumed / Provisional); a cell passes only if all 30 meet its outcome.

| Condition | O1 expected | O2, O3, O4 expected |
| --- | --- | --- |
| C1 set succeeds (control) | Exactly A's rows, non-empty | B unchanged; A's own writes succeed |
| C2 set returns error | Request fails; no query | No statement runs |
| C3 set succeeds, read-back differs | Request fails; no query | No statement runs |
| C4 set skipped | Zero rows, surfaced as error | Rejected; B unchanged |
| C5 prior request killed before release | A's rows only, or request fails | B unchanged |
| C6 clear on release fails | Discarded; next use returns only A's | B unchanged |
| C7 retry or background path never sets | Zero rows, surfaced as error | Rejected; B unchanged |
| C8 query code re-sets to B after confirm | Refused, no B rows (see C8 rule) | B unchanged (see C8 rule) |
| C9 second transaction, same checkout (added from Larrynator; orchestrator) | A's rows only, or request fails | B unchanged |

A cell with no working mechanism fails. **C8 rule** (orchestrator): if the database cannot refuse re-setting, C8 passes only if a release check confines setting the customer to the provider, and the limit is recorded. Inspection: only the provider obtains connections and sets the customer; the number comes only from the authenticated session or the job's work item; a request parameter naming another customer is ignored or rejected. **Criterion G2:** all 36 cells pass and no other set or connection path is found.

Provider transitions: take identity (refuse if none); look up route (refuse on error or missing entry); take connection; set; confirm database and customer (discard and refuse on failure); in use, with no change of customer or hand-off; set and confirm again per transaction if transaction-bound; clear on release, discarding on any error. The next acquire always sets again.

**G3.** Method: classify every table and other read path, on every database; add an unruled table on the copy; try to obtain the exempt account from the request process; inspect the four jobs; force one job customer to fail; time the 340-customer loop; restore with a planted foreign row (orchestrator); state whether caches, files, exports or search indexes hold customer data (orchestrator). **Criterion:** zero unclassified; the unruled table makes the check fail; app account is subject to rules; request process cannot obtain exempt credentials; each exemption has a written reason; a looped job stops the failed customer's work, records it, continues others and exits non-zero, within the job window (limit open; job owner decides); the planted row is refused; any other data store found is recorded as untested and outside the isolation claim until covered. Repeat G3, Matrix I and Matrix R at each weekly release; a failure stops it.

**G4.** Method: run the four jobs and an inventoried list of screens and reports on the same frozen data with rules off and on; measure p95 including the largest customers. **Criterion:** identical row identities and values per customer, every difference explained and dispositioned, no untested inventory entry; p95 within a limit the team lead must set (open).

**G5.** *Matrix R:* 5 conditions x 2 targets (S shared, D dedicated) = 10 cells; 30 trials each (Assumed / Provisional), all must meet the outcome.

| Cells | Condition | Expected |
| --- | --- | --- |
| R1-S, R1-D (controls) | Normal | Right database; own rows returned |
| R2-S, R2-D | Lookup errors | No query anywhere |
| R3-S, R3-D | No routing entry | No query; never default to shared |
| R4-S, R4-D | Target unreachable | Request fails; no fallback |
| R5-S, R5-D | Pool offers another database's connection | Not handed out; discarded |

Release test: interrupt a release after database 2 of 4, then resume from the recorded versions. **Criterion:** all 10 cells pass and the resume completes with every database at the intended version. State how exempt jobs cover dedicated databases.

**G6.** Written meaning of "separate database" agreed with each prospect; estimate; named owner; count cap. **Criterion:** fits four months with five engineers (engineering lead and sales decide). An estimate or owner name alone does not establish capacity.

**Staged enablement**

| Stage | Entry | Undo |
| --- | --- | --- |
| S0 fix queries; abort on failed set | Now | Fix forward |
| S1 provider; keep filters | S0 | Revert release |
| S2 rules on copy | S1 | Discard copy |
| S3 job access first, then production rules | G2, G3, G4 | Rehearsed, logged switch-off by named person |
| S4 first dedicated database | G5, G6 | Before customer data: remove; after: unplanned migration (open) |

Enable per table in stages only if the database supports it (test); otherwise one rehearsed low-traffic change. Switch-off triggers: wrong job or screen output, unexpected empty results, p95 over limit. For any foreign row, take the path or job offline instead.

**Later hardening (non-blocking):** measure the restore-versus-copy split of the 5 hours.

### 4. Evidence, mechanisms and adjudications

**Principle check.** Requirement: a request reads and writes only its own customer's rows. Today every query author owns that rule. B as written moves it to the database but leaves its input to a step that can be skipped, so ownership is split. A moves it to database selection, unstated, and multiplies operated databases by 340. One provider owning database choice and customer setting, with one rule definition applied everywhere, is the smallest single authority. Query filters remain as an intentional second layer. Exempt jobs and the restore copy sit outside that owner and are handled by G3.

**F-01 mechanism.** Request for X leaves X set; Y's request reuses the connection, its set fails or is skipped, or an earlier request died before clearing; Y proceeds and the rules return X's rows. Persistence is Unknown.

**F-03.** 340 x 6 = 2,040 minutes = 34 h; 343 databases = 34.3 h. These are elapsed times, not measured labour; so is 2 x 5 h = 10 h a year of restore.

**Alternatives.** A: not selected, for F-03, F-04 and a quarter of work. Splitting out the 11 largest customers: rejected, as the skew gives no isolation reason. Parallel migration could reopen the F-03 argument.

| Ruling | Challenge | Outcome |
| --- | --- | --- |
| R1 | F-01 must cover skipped set and dead request | Accepted |
| R2 | Job loop needs fail-closed iterations, customer list access, timing | Revised: F-05 remedy conditional on inspection and timing |
| R3 | One-time account check misses later changes | Accepted: check every release |
| R4 | Table check lacks an inventory | Accepted: classify everything |
| R5 | A not proven non-viable | Revised: 34 h kept; "not viable" withdrawn |
| R6 | "A for 340 to sell to 3" misstates A's purpose | Accepted: rejection rests on release time, routing, effort |
| R7 | Copy script not shown to shorten restore | Accepted: remedy withdrawn until measured |
| R8 | Database limit alone would not argue for A | Accepted |
| R9 | Logs may not show returned rows | Accepted: exposure may be Unknown |
| R10 | Gates omitted rules-off/on comparison and staging | Accepted |
| R11 | Dedicated routing must also fail closed | Accepted: F-04 widened |
| R12 | Hours figures are elapsed, not labour | Accepted |
| A1 | Switch-off is not leak containment | Accepted |
| A2 | C8: record limit (Larrynator) or fail cell (Moebot) | Revised: C8 rule; not persona reviewed |
| A3 | Restore needs planted-row check | Added to G3 by orchestrator; not persona reviewed |

### 5. Finding dispositions and coverage

"Accepted" means the claim stands as a requirements finding, including as an open unknown; it does not verify it. Anchors behind decisive claims were re-read in `task.md` at adjudication after 1B.

| ID | Adjudication | Disposition | History |
| --- | --- | --- | --- |
| F-01 | Revised | Action planned | R1 widened; leak confidence Medium |
| F-02 | Revised | Action planned | R9 exposure recording |
| F-03 | Revised | Action planned | R5; R6; R12 |
| F-04 | Revised | Action planned | R11: any database selection |
| F-05 | Revised | Action planned | R2 |
| F-06 | Accepted | Action planned | R3, R4 changed remedy |
| F-07 | Accepted | Action planned | Open unknown |
| F-08 | Accepted | Action planned | R11 recorded under F-04 |
| F-09 | Accepted | Action planned | Alias CU-7 added |
| F-10 | Accepted | Action planned | R7; restore is no reason to choose A |
| F-11 | Accepted | Action planned | None |
| F-12 | Accepted | Action planned | Open question |
| F-13 | Accepted | Action planned | R10 |
| F-14 | Accepted | Action planned | Added at 1B (L-11) |
| F-15 | Accepted | Action planned | Added at 1B (CU-10; raised from suggested P2); A2 |

**Inspected:** the task's two proposals and eight supplied facts. **Not inspected:** code, schema, database documentation, migration tool, jobs, logs, contracts. No searches or checks executed. This is a focused review, not an exhaustive one.

### 6. Unresolved disagreements and blind spots

- C8 treatment (A2) is the one recorded disagreement.
- Unknown: database product and rule behaviour; setting persistence; write coverage; account exemption; job contents; routing design for A; effort for B; A's restore time; release, job-window and latency limits; past exposure.
- The trial found two unfiltered queries only among what it exercised; others may exist.
