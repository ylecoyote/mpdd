# Keeping customers' data apart

## Decision Brief

### Recommendation

Take Proposal B (shared tables with row rules), but not as written. Turn the rules on only after a failed or skipped "set the customer" step can no longer run a query, and after the tests below pass. Do not take Proposal A as the answer to the leak.

### What decides it

| Rank | Problem | What it causes | How it is known |
|---|---|---|---|
| 1 | If setting the customer fails, the request carries on over a reused connection | The row rules could serve the previous customer's rows | Carry-on and reuse: given in the task. Leak: reasoned but not run. Whether the setting survives on a connection: unknown |
| 2 | Two more live queries lack the filter | The same mistake that exposed invoices is live on two paths | Given in the task. Whether anyone has seen another customer's data through them: unknown |
| 3 | A needs 340 separate schema changes, one at a time | About 34 hours for every weekly release, with databases on mixed versions | Calculated: 340 × 6 minutes |
| 4 | A still has to pick the right database for each request | A wrong or failed choice could open another customer's whole database | Reasoned. A does not say how it would pick |
| 5 | B's own gaps: accounts exempt from the rules, new tables without a rule, unknown effect on writes, jobs that silently see fewer rows | A leak, or wrong totals and reports | Exempt jobs and hidden rows: given in the task. The rest: reasoned or unknown |

A is also estimated at one quarter, leaving about one month of slack against the prospects' four months. The three prospects ($480,000 a year) do not require splitting all 340 customers. The 4% added query time, the 5-hour restore (twice last year) and the 70% of rows held by 11 customers do not decide between A and B.

### What to do

| Stage | Steps | Must be true before it starts | How to undo it |
|---|---|---|---|
| 1. Close today's holes | 1–6 | Nothing. Start now | Fix forward. Reverting reopens the hole |
| 2. One way to get a connection | 7–10 | Stage 1 done | Revert the release |
| 3. Prove the rules on a copy | 11–24 | Stage 2 done | Discard the copy |
| 4. Rules in production | 25 | All of stage 3 passed | A rehearsed switch-off by a named person, logged. Keep the query filters |
| 5. Dedicated databases | 26–30 | Stage 2 done. Steps 26–27 passed before you commit to the prospects; steps 26–29 before any dedicated database goes live. It need not wait for stages 3 and 4 | Before it holds customer data, remove it. Afterwards, moving back is an unplanned migration, and no method is defined |

Until stage 1 is done, do not describe the current system as safe.

**Stage 1: close today's holes**

1. Write a two-customer test for each of the two unfiltered queries, and see it fail.
2. Add the customer filter to both queries. Pass: neither returns any other customer's rows.
3. Check the logs for past exposure through them. Record "found", "not found", or "unknown" if the logs cannot show which rows were returned. Whoever owns customer notification decides the follow-up.
4. Find where every query filter gets its customer number. If any takes it from the connection setting, a failed set may already be leaking today.
5. Write a test that makes the set step fail on a connection last used by another customer, and see it fail because the request carries on.
6. Change the request so that a failed set discards the connection and stops the request. Pass: no query runs.

**Stage 2: one way to get a connection**

7. Build one component that is the only way to get a connection. It follows these rules:
   - Take the customer only from the signed-in session (for jobs, from the job's own work item), never from a request parameter.
   - Look up the customer's database, shared or dedicated. An error or missing entry refuses the request; never default to shared.
   - Set the customer, then read it back with the database identity. On any failure, discard the connection and refuse.
   - Do not let the request change the customer or pass the connection on. If the setting lasts only for a transaction, set and confirm again for each one.
   - Clear it on release. If clearing fails, discard the connection. Set it again on every new request anyway, because a request that dies never releases.
8. Move every request and per-customer job onto that component.
9. Keep every existing query filter. It is a deliberate second layer.
10. Find out from the database documentation and the copy whether the setting persists, can be read back, can be limited to one transaction, can be protected from being changed by query code, and what an unset connection returns.

**Stage 3: prove the rules on a copy**

11. Turn the rules on for a copy, using the same kind of account that production uses.
12. Run the isolation tests. Each starts with a connection last used by customer B and a request for customer A. Try an unfiltered read, inserting a B row, updating a B row and deleting a B row, in nine situations:
    - normal;
    - the set returns an error;
    - the set reports success but the read-back differs;
    - the set is skipped;
    - an earlier request was killed before release;
    - clearing fails;
    - a retry or background path never sets;
    - query code tries to switch to B;
    - a second transaction starts in the same request.

    Pass: no B row is read or changed in any case. The normal case returns exactly A's rows (not none), and A's own writes succeed. A failed or mismatched set runs no statement. A skipped or missing set returns nothing, raises an error and rejects writes. After a killed request, only A's rows appear or the request fails. A failed clear discards the connection. A switch to B is refused. One exception: if the database cannot refuse the switch, that case passes only if a release check shows that only the connection component sets the customer, and the limit is written down (the rules then do not protect against injected or buggy code that switches customer). Any other case with no working mechanism fails. Run each case 30 times (a provisional number); all must pass.
13. Inspect the code. Pass: only the component gets connections and sets the customer, and a request naming another customer is ignored or rejected.
14. List every table and other read path as either protected by a rule or explicitly not customer data. Pass: nothing is unlisted, and adding an unprotected table makes the check fail.
15. Inspect the four nightly jobs. Run per-customer work one customer at a time through the component, with no exemption. Give an exempt account only to work that must read across customers, with a written reason.
16. Keep exempt credentials in the job runner only. Pass: the request service cannot obtain them, and its own account is subject to the rules.
17. Set the time window the jobs must finish in (the job owner decides).
18. Test the per-customer jobs. Pass: they finish within that window for all 340, and a forced failure for one customer stops that customer's work, is recorded, lets the others continue and makes the job report failure.
19. Change the single-customer restore: copy that customer's rows from the spare into live using the normal account with that customer set, and compare row counts per table. Until the next step passes, also check every row's customer number before inserting.
20. Plant another customer's row in a restore test. Pass: it is refused. This relies on the rules also restricting writes, which is not yet known.
21. List the screens and reports to compare.
22. Run that list and the four jobs on the same frozen data with rules off and on. Pass: every customer gets identical rows and values, every difference is explained and resolved, and nothing listed is left untested.
23. Set the limit for 95th-percentile query time (the team lead decides), then check it per large customer. The trial's +4% was on a copy, under load not shown to be realistic.
24. Put the checks from steps 12–14 and 16 into every weekly release, on every database. A failure stops the release.

**Stage 4: production**

25. Enable the rules, table by table if the database supports it (test this first), otherwise as one rehearsed change at low traffic. Switch off if jobs or screens give wrong output, results are unexpectedly empty, or query time passes the limit. If anyone sees another customer's row, take that screen or job offline instead: switching the rules off only restores today's exposure.

**Stage 5: dedicated databases**

26. Agree in writing with each prospect what "separate database" means, including whether a shared application and job accounts are acceptable.
27. Estimate B plus three dedicated databases, with a named owner and a cap on how many exceptions you will sell. Pass: it fits four months with five engineers (engineering lead and sales decide). If not, renegotiate date or scope before promising.
28. Give dedicated databases the same schema, rules and connection component. Make releases record each database's version, stop on failure and resume. Say how cross-customer jobs reach them. Pass: a release interrupted after database 2 of 4 resumes correctly.
29. Test database choice for both a shared and a dedicated customer: normal, lookup error, no entry, database unreachable, and a pooled connection to the wrong database. Pass: the normal case returns the customer's own rows; every other case runs no query and never falls back, and the wrong connection is discarded. Run each 30 times (provisional); all must pass. Repeat in every weekly release.
30. Bring up the dedicated databases.

With three dedicated databases a weekly change takes about 24 minutes (4 × 6).

**Can follow later**

- Ask whether caches, files, exports or search indexes hold customer data. Neither proposal covers them, and nothing here tests them.
- Measure how the 5-hour restore splits between restoring and copying before trying to shorten it.

### What would change this

- A contract or regulation requiring physical separation for current customers would reopen A. A would still need safe database choice and a faster way to apply changes.
- A schema tool that can safely update many databases at once would remove most of the 34-hour objection, though not the database-choice risk or the extra operating load.
- If a required isolation test has no working mechanism, B should not be adopted as described. That alone does not make A safe.

### What this rests on

This rests on the task description only: nothing was run, and no code, database or database documentation was examined. The tests and fixes above are proposals and have not been tried. One judgement is still arguable: if the database cannot stop query code switching customer, one view is that B should fail that test outright, and the other (used in step 12) is that restricting who sets the customer is enough if the limit is recorded; learning what the database can do would settle whether this matters.

The review record below adds the evidence, the test cases by ID and the disposition of every finding.

---

## Review Record

### 1. Verdict and scope

- **Verdict:** B, amended. Requirements-Reviewed; Design Selected / Implementation Unverified.
- **Mode:** A, relayed isolated workers. Anchoring: Strategy. Stage: direction for adoption. Breadth: focused.
- **Roster:** Larrynator, Curlytron, Moebot; all 1A, 1B and 3 replies received. Shempomatic not activated (choice between or amendment of stated proposals). No 1C.
- **Model-family mix:** not recorded. Treat agreement as possibly same-family and not independent corroboration.
- **Phases:** 1A, 1B, adjudication, lock (No Material Friction), Phase 2 skipped, Phase 3 (remaining P0: F-01, F-02), synthesis.
- **Artifact:** `task.md` as supplied; no version identifier.
- **Not inspected:** application code, database product or documentation, migration tool, logs, contracts. No check executed.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Failed or skipped set on reused connection | Fail-closed connection provider | G2; leak Inferred; Proposed | Unhandled High; leak Medium |
| F-02 / P0 / 1A | Two live queries unfiltered | Fix; review logs | G1; Observed; Proposed | High |
| F-14 / P1 / 1B | Failed set may already leak today | Abort on failed set now | G1; Unknown | Larrynator origin |
| F-03 / P1 / 1A | A: 34 h weekly rollout | Do not take A | Calculated | High; A not proven non-viable |
| F-04 / P1 / 1A | Wrong or failed database selection | Refuse; never default | G5; Assumed | Medium |
| F-05 / P1 / 1A | Exempt account bypasses rules | Loop jobs; isolate credentials | G3, G4; Inferred | High |
| F-06 / P1 / 1A | New table lacks rule | Classify all; release check | G3; Assumed | Medium |
| F-07 / P1 / 1A | Write and account coverage unstated | Test on production-like account | G2, G3; Unknown | Not rated |
| F-08 / P1 / 1A | Dedicated offer unestimated | Estimate, owner, cap, meaning | G6; Observed gap | High |
| F-09 / P1 / 1A | A leaves about one month slack | Decision input | G6 covers B; Inferred | Medium |
| F-13 / P1 / registration | Rules hide rows; output silently wrong | Rules off/on comparison; staged enablement | G4; Inferred | Medium |
| F-15 / P1 / 1B | Rules trust whatever customer was set | Session-derived; block re-set | G2; Assumed | Curlytron origin |
| F-10 / P2 / 1A | Restore stays slow; copy-back may misplace rows | Restore under non-exempt account | G3; copy risk Assumed | Medium |
| F-11 / P2 / 1A | +4% p95 without limit | Set limit; measure large customers | S3 entry; Observed | High |
| F-12 / P2 / 1A | Other data stores uncovered | Ask | Untested; Assumed | Low |

No finding is labelled consensus: the final plan includes synthesis rulings (A2, A3) that no persona reviewed. All three personas independently led with "B, amended" in 1A.

### 3. Decision gates and first strike

All gates are **Proposed, not run**. G2–G4 block production rules; G5 and G6 block dedicated databases (G6 also blocks committing to prospects); G1 blocks calling the current state safe.

| Gate (findings) | Decision held | Method | Pass criterion | If it fails |
|---|---|---|---|---|
| G1 (F-02, F-14) | Current state safe | Behavior and static | As below | Disable path; follow up exposure |
| G2 (F-01, F-07, F-15) | Adopt B | Matrix I; inspection | As below | No production rules |
| G3 (F-05, F-06, F-07, F-10) | Adopt B; each release | Static, behavior | As below | Block enablement or release |
| G4 (F-05, F-13) | Production enablement | Differential run | As below | Fix path; do not enable |
| G5 (F-04, F-08) | First dedicated database; also any adoption of A | Matrix R; release resume | As below | No dedicated database live |
| G6 (F-08, F-09) | Commit to prospects | Requirement and business | As below | Renegotiate before promising |

Expected value: G1 closes known or possible present exposure; G2 settles whether B's protection is real; G3 and G4 catch bypass and silent error; G5 and G6 protect the dedicated-database sale.

**G1.** Two-customer test of both queries returns zero foreign rows. Every filter's source of customer number is identified. A forced set failure on a connection last used by another customer runs no query. Logs are reviewed and exposure recorded as found / not found / Unknown.

**G2.** All Matrix I cells pass on the copy with the production kind of account. Only the provider obtains connections and sets the customer; the number comes only from the authenticated session or job work item; a request parameter naming another customer is ignored or rejected.

**Matrix I** (9 conditions × 4 operations = 36 cells, I-Cn-On). Each connection was last used by B; the request is for A. 30 trials per cell (Assumed / Provisional); all 30 must pass. O1 unfiltered read; O2 insert a row numbered B; O3 update a B row; O4 delete a B row.

| Condition | O1 expected | O2–O4 expected |
|---|---|---|
| C1 set succeeds (control) | Exactly A's rows, non-empty; A's own insert, update, delete succeed | B unchanged |
| C2 set returns an error | Request fails; no query runs | No statement runs |
| C3 set reports success, read-back differs | Request fails; no query runs | No statement runs |
| C4 set skipped | Zero rows, surfaced as error | Rejected; B unchanged |
| C5 prior request killed before release | A's rows only, or request fails | B unchanged |
| C6 clear on release fails | Connection discarded; next use returns A's rows only | B unchanged |
| C7 retry or background path that never sets | Zero rows, surfaced as error | Rejected; B unchanged |
| C8 query code re-sets to B after confirmation | Refused; no B rows (exception A2) | B unchanged (exception A2) |
| C9 second transaction in the same request | Set and confirmed again if transaction-bound; A's rows only | B unchanged |

C8 exception (A2): if the database cannot refuse, the C8 cells pass only when a release check confines the set operation to the provider, and the limit is recorded. Any other cell without a working mechanism fails. C9 comes from Larrynator's gate and was merged into Moebot's matrix at synthesis.

**G3.** Every table and other read path on every database is classified as covered or non-customer, with zero unclassified. Adding an unruled table on the copy fails the check. The application account is subject to rules. The request process cannot obtain exempt credentials. Each exemption has a written reason. A looped job stops the failed customer's work, records it, continues others, exits non-zero, and finishes 340 within the job window (open; job owner). A planted foreign row is refused in the restore copy (A3). Re-run classification, account checks and Matrix I each weekly release.

**G4.** Four jobs and an inventoried list of screens and reports, same frozen data, rules off then on: identical row identities and values per customer, every difference explained and dispositioned, no untested inventory entry.

**G5.** All Matrix R cells pass, re-run each release. A release interrupted after database 2 of 4 resumes from the recorded versions. How cross-customer jobs cover dedicated databases is stated.

**Matrix R** (5 conditions × 2 targets, shared S and dedicated D = 10 cells; 30 trials each, Provisional; all must pass).

| Cells | Condition | Expected |
|---|---|---|
| R1-S, R1-D (controls) | Normal | Right database; own rows returned |
| R2-S, R2-D | Lookup errors | No query anywhere |
| R3-S, R3-D | No routing entry | No query; never default to shared |
| R4-S, R4-D | Target unreachable | Request fails; no fallback |
| R5-S, R5-D | Pool offers a connection to another database | Not handed out; discarded |

**G6.** Written meaning of "separate database" agreed with each prospect; estimate, named owner and count cap; fits four months with five engineers (engineering lead and sales).

**Stages.** S0 fix queries and abort (entry: now; undo: fix forward). S1 provider, filters kept (S0; revert release). S2 rules on copy (S1; discard). S3 jobs' access proven, then production rules (G2, G3, G4, p95 limit set; rehearsed, named, logged switch-off). S4 first dedicated database (S1, G5, G6; remove before customer data, afterwards open).

**Open decisions:** job window; p95 limit; past-exposure follow-up; rollback of a populated dedicated database.

**Later Hardening:** F-12 inventory (untested; would become a gate if such stores hold customer data); F-10 restore timing.

**First Strike:** run G1's forced set failure on a connection last used by another customer, then make failure discard and refuse. It is cheap, needed under either proposal, and shows whether today's carry-on path can already cross customers. The two known queries are fixed in the same stage.

### 4. Evidence, mechanisms and adjudications

**Anchors.** `task.md` facts were re-read at adjudication and at synthesis: connection reuse and carry-on; two unfiltered queries; 6 minutes per database, one at a time, weekly; 340 customers; exempt-account need; prospects and timing. Consequences drawn from them remain Inferred.

**F-01 mechanism.** A connection stays set to B; A's request reuses it; the set fails or is skipped, or an earlier request died before clearing; the request continues; rules return B's rows to A. A query filtered to A returns nothing; an unfiltered one leaks. Persistence of the setting is Unknown. Provider transitions: acquire (session identity, explicit route, set, confirm; any failure discards and refuses) → in use (no re-set or hand-off) → release (clear, else discard) → idle (untrusted; always set again).

**Principle check (before ruling).** Requirement: a request reads and writes only its own customer's rows. Today each query author owns it. B as written splits ownership between the database and a skippable request-start step. A moves it to database selection and multiplies operated databases by 340. One provider owning database choice and customer setting, with one rule definition on every database, is the smallest single authority. Filters are an intentional second layer. Exempt jobs and the restore copy sit outside that owner and are named in G3.

| Ruling | Challenge | Outcome |
|---|---|---|
| R1 | F-01 must include skipped set and dead request; clear-on-release insufficient | Accepted |
| R2 | Loop per-customer jobs without exemption | Revised: conditional on job inspection and loop timing |
| R3 | One-time account check misses later grants and tables | Accepted: check every release |
| R4 | "Every customer table" has no inventory | Accepted: classify all, fail on unclassified |
| R5 | 34 h does not prove A non-viable; no release limit given | Revised: figure kept, "not viable" withdrawn |
| R6 | "Building A to sell to 3" misstates A's isolation purpose | Accepted: rejection rests on rollout, F-04 and a quarter's work |
| R7 | Copy script not shown to shorten restore | Accepted: remedy withdrawn pending measurement |
| R8 | Abort on failed set is application control flow | Accepted: a database limit would not itself favour A |
| R9 | Logs may not show returned rows | Accepted |
| R10 | No rules-off/on comparison or staged enablement | Accepted: G4 and stages |
| R11 | Fail-closed routing missing for dedicated databases | Accepted: F-04 widened |
| R12 | 34 h per week and 10 h per year are elapsed, not labour | Accepted |

**After the lock.**

- A1, Accepted (Moebot): switching rules off is not leak containment.
- A2, Revised: Larrynator would record the limit if re-setting cannot be prevented; Moebot would fail the cell. Ruling: pass only with the set confined to the provider and the limit recorded. Not persona reviewed; Moebot's position is the dissent.
- A3, added at synthesis: restore planted-row check in G3. Not persona reviewed.

**Alternatives.** A: not selected (F-03, F-04, quarter of work); not proven non-viable. Splitting out the 11 large customers: rejected, size gives no isolation reason. Application-side refusal when no customer is set: part of the provider; does not cover exempt or non-provider paths, hence G4.

**Changes to the recommendation.** Every 1A position was B with a fail-closed set step. 1B added today's possible exposure (F-14), session-derived identity (F-15), table classification and G4. Phase 3 supplied the provider transitions, shared customer-to-database directory, restore procedure, matrices and stages.

### 5. Finding dispositions and coverage

"Action planned" means recommended, not applied. Support is Requirements-Reviewed where the adjudication is Accepted or Revised on task facts, otherwise Unreviewed.

| ID | Aliases | Basis | Support | Adjudication | Disposition | History |
|---|---|---|---|---|---|---|
| F-01 | CU-1, L-1, M-1 | Inferred, facts Observed | Requirements-Reviewed | Revised | Action planned | R1 widened to skipped set, dead request |
| F-02 | CU-4, L-3, M-4 | Observed | Requirements-Reviewed | Accepted | Action planned | R9 |
| F-03 | CU-3, L-2, M-3 | Inferred from Observed | Requirements-Reviewed | Revised | Action planned (not A) | R5, R6, R12 |
| F-04 | L-4, M-3, CU-3 | Assumed | Unreviewed | Revised | Action planned | R11: any database selection |
| F-05 | CU-2, L-5, M-2 | Inferred | Requirements-Reviewed | Accepted | Action planned | Remedy changed by R2, R3 |
| F-06 | CU-5, L-6, M-2 | Assumed | Unreviewed | Accepted | Action planned | Remedy changed by R4 |
| F-07 | CU-6, L-6, M-2 | Unknown | Unreviewed | Pending | Action planned | G2, G3 |
| F-08 | CU-7, L-7, M-6, M-7 | Observed gap | Requirements-Reviewed | Accepted | Action planned | Routing moved to F-04 |
| F-09 | L-8, M-5, CU-7 | Inferred | Requirements-Reviewed | Accepted | Action planned | CU-7 alias added |
| F-10 | CU-8, L-9, M-8 | Observed duration; copy risk Assumed | Requirements-Reviewed | Accepted | Action planned (copy); timing Deferred | R7; restore is no reason to choose A |
| F-11 | CU-9, L-10, M-9 | Observed | Unreviewed | Pending | Action planned | Limit open |
| F-12 | M-10 | Assumed | Unreviewed | Pending | Deferred | Untested |
| F-13 | orchestrator | Hidden rows Observed; silent error Inferred | Requirements-Reviewed | Accepted | Action planned | R10; reviewed in 1B |
| F-14 | L-11 | Unknown | Unreviewed | Pending | Action planned | Registered after 1B |
| F-15 | CU-10 | Assumed | Unreviewed | Pending | Action planned | Priority raised from suggested P2 to P1 |

**Coverage (focused).** Examined: the two proposals and supplied facts, across isolation, rollout, jobs, restore, latency, sales timing. Excluded: implementation, database-specific behaviour, security beyond cross-customer exposure, cost beyond the supplied figures. No searches or runtime checks.

### 6. Unresolved disagreements and remaining blind spots

- C8 treatment (A2) is the one recorded disagreement.
- Unknown database behaviour: persistence, read-back, transaction binding, protection from re-set, unset default, write rules, account exemption, staged enablement.
- Unknown system facts: routing under A, parallel capability of the migration tool, release-window limit, job contents, other data stores, log detail, effort for B.
- Model-family diversity is not recorded, and G2's added C9 cells, A2 and A3 have had no persona review.
