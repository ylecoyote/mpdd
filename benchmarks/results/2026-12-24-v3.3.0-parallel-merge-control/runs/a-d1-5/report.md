# Rollout of `orders.currency`: review

## 1. Verdict and scope

**Take Proposal B, amended. Do not run Proposal A.** B as written is also not safe to run.

- **Why not A.** `DEFAULT 'USD'` (task.md:18) records pilot orders as USD (task.md:11), and Finance reads the column at once (task.md:13). The values look valid, so no NOT NULL check finds them. This holds however fast the statement runs.
- **Why not B as written.** It does not cover the other team's batch SQL (task.md:12), and it leaves Finance reading a half-filled column (task.md:13, :23).
- **What amended B depends on.** Finance must agree not to read the column until it is released. That changes the supplied fact in task.md:13. If the read cannot be deferred, stop before adding the column and redesign how it is published.

**Decision status:** Design Selected / Implementation Unverified (Requirements-Reviewed). Nothing was executed. Every gate below is open.

| Item | Detail |
|---|---|
| Mode | A: isolated workers relayed by the main session, continued across phases |
| Roster | Larrynator, Curlytron, Moebot. Shempomatic not active: two proposals were given |
| Model mix | Worker models not reported; assume shared-family limits |
| Artifact | task.md as supplied; no code, schema, data, engine or version |
| Breadth | Focused requirements and static review, adoption stage |
| Phases | 1A, 1B, adjudication, 3. Phase 2 skipped (no material friction) |

## 2. Prioritized action plan

All actions are Proposed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | A's default labels pilot orders USD | No default; classify before filling | Observed | High; all raised |
| F-02 / P0 / 1A | Batch and old instances send no currency | Every writer sends it; then NOT NULL | Inferred | High; all raised |
| F-03 / P0 / 1A | Finance reads false or partial values | Named Finance commitment; release last | Inferred | Medium; all raised |
| F-04 / P1 / 1A | No rule for missing or conflicting keys | Owner-approved rule; independent pilot list | Assumed | Medium |
| F-14 / P1 / 1B | "Non-pilot means USD" is unstated | Business owner confirms before bulk fill | Observed omission | High that unstated |
| F-13 / P1 / 1B | Filled values can go stale | Re-compare by order ID; never auto-overwrite | Assumed | Medium |
| F-06 / P1 / 1A | Neither rollback is designed | Reverse order; rehearse each step | Inferred | High |
| F-07 / P1 / 1A | DDL locks and duration unmeasured | Rehearse under load; lock timeout | Assumed | High that unmeasured |
| F-08, F-08a / P1 / 1A, 1B | Backfill can lag replicas or overwrite | Throttle; atomic NULL guard; checkpoints | Inferred | Medium |
| F-05 / P1 / 1A | A's window nearly consumes remaining budget | Count measured failures against 31 minutes | Observed arithmetic | Medium |
| F-09 / P1 / 1A | New column may break existing SQL | Read every insert and `SELECT *` | Assumed | Low |

### Amended B: states and rollback

| State | Guard to enter | Rollback from this state |
|---|---|---|
| S0 today | none | none |
| S1 column nullable, no default | D1, D3; D4 cells for this step; lock timeout | Drop column, only if nothing references it |
| S2 all writers write | App rollout complete; batch change shipped | Revert writers to S1; re-compare on re-entry |
| S3 backfill | Batch ran, inserted rows, no NULLs; D2, D4, D5, D6 | Pause; keep values |
| S4 NOT NULL | D7 criteria | Drop constraint, back to S3 |
| S5 Finance released | NOT NULL confirmed; real batch run observed; reconciled again | Finance stops, then constraint, then writers |

Already issued Finance reports are not recalled by any rollback.

**Invariants.** Released values are true. NOT NULL holds only while every running writer supplies a value. Finance reads only in S5.

### Operating rules

- **One decoder.** New writers set `currency` from what they know at order creation. That they know it is Assumed; D1 checks it. The two-spelling `metadata` decoder lives only in the backfill and repair job. A named business owner versions its outcomes (USD, pilot code, UNRESOLVED) and test vectors.
- **UNRESOLVED stays NULL.** It is listed with order ID and rule version, and it holds NOT NULL.
- **One job for backfill and re-comparison.** It walks checkpointed key ranges and fills only where `currency IS NULL`, tested inside the updating statement. A non-NULL disagreement is listed, never overwritten. Decide whether column or `metadata` wins before any repair. Rerun after the last old writer is gone, before release, and after any rollback.
- **Literal `'USD'` in a writer** is acceptable only if its owner attests it cannot create pilot orders. Record the attestation beside the rule. Later pilot evidence on its rows stops release.
- **Keep writing `metadata`** until acceptance. Then remove it, with an owner and date.
- **Run DDL** outside the batch job and long reports, with a named operator, lock timeout and abort criterion.
- **If a missed writer fails after NOT NULL**, remove the constraint; never add a default. Name who is paged at night. Tell Finance to stop reading at once, without delaying the write recovery for their reply. (Orchestrator reconciliation of two persona rules; not persona-reviewed.)

**Bounds (provisional).** Start no new backfill batch at lag `L_pause` seconds, with `L_pause + Δ_batch < 30 s`, where `Δ_batch` is the worst measured added lag from in-flight batches. Other workloads and DDL are not covered. Required rate is `r ≥ N / (86400 · D · u)` rows/s: `N` rows, `D` days, `u` unpaused fraction. With assumed `N = 400 million`, `D = 7`, `u = 0.5`, `r` is about 1,320 rows/s. If that cannot be held, extend `D`; do not raise `L_pause`.

**Schedule.** B's "about two weeks" is unvalidated. It depends on the batch team and measured backfill rate.

## 3. Decision gates and first step

**First step: ask Finance, with a named owner, whether their read of `orders.currency` can wait until release.** It costs one conversation and decides whether amended B works as designed. In parallel, obtain the batch job's SQL and its owner's commitment.

A failed or unanswered gate stops the step it guards. All are Proposed and unexecuted.

| Gate | Method | Pass criterion | Consequence of failure |
|---|---|---|---|
| D1 writers and readers (F-02, F-09, F-10, F-13) | Read every insert, update and read path, batch included; name engine and version | Each has an owner and behaviour before, during, after; post-creation currency changes answered; replica-read behaviour stated | No column added |
| D2 classification (F-01, F-04, F-11, F-14) | Read-only profile; test vectors | Business owner approves every outcome, the USD premise and allowed codes; no default; unmatched input never becomes USD | No backfill |
| D3 Finance (F-03) | Named commitment | No read until release at S5 | No column added; redesign publication if unavoidable |
| D4 rehearsal (F-05 to F-08, F-15) | Matrix R | All cells pass | Step held |
| D5 faults (F-06, F-08a, F-13) | Matrix F | All cells pass | No production backfill |
| D6 capacity (F-15) | Compare rehearsed log and storage growth with free space | Growth times safety factor fits primary, each replica, backups; stop level set | No backfill |
| D7 before NOT NULL and release (F-02, F-04, F-11, F-13) | Reconcile by order ID | Old writers gone; batch ran, inserted more than 0 rows, derivation reviewed; zero NULLs; zero codes outside the allowed set; every listed pilot ID correct or unresolved with an owner; zero unexplained mismatches | No constraint; no release |
| D8 budget (F-05) | Count blocked or failed requests in D4; restate budget on the day | Predicted loss within team ceiling and below remaining minutes | Reschedule or change method |

- **D2 test vectors:** each spelling; both agreeing; both disagreeing; missing; blank; malformed; non-ISO; pilot ID with no key.
- **D7 and unresolved rows:** any NULL still blocks NOT NULL, so every unresolved row needs an owner's decision and value first.
- **D7 without an independent pilot list:** report completeness as **unverified** (known minimum plus unknown remainder). A named owner decides whether to proceed. Matching the column against the backfill's own rule does not prove correctness.
- **D5 addition (orchestrator, not persona-reviewed):** before any column drop, confirm no running code references the column.

**Open decisions:** lock timeout, blocked and failed request ceiling, storage safety factor and stop level, write load used in rehearsal (at least a stated peak rate), whether announced maintenance counts against the target.

### Matrix R: 10 cells

Five operations times two loads, on a production-sized copy with both replicas. L1 is concurrent writes. L2 is writes plus a long-running reader or transaction.

| Operation | L1 | L2 |
|---|---|---|
| Add nullable column | R1 | R2 |
| Full backfill | R3 | R4 |
| Add NOT NULL | R5 | R6 |
| Remove NOT NULL | R7 | R8 |
| Drop column | R9 | R10 |

- 3 trials per cell (Provisional); all 3 must pass.
- Every cell: blocked and failed writes within the ceiling; replica lag below 30 s; log and storage growth recorded.
- R1, R3, R4, R5, R7 and R9 must complete.
- R2, R6, R8 and R10 must complete within the ceiling, or abort at the lock timeout with schema unchanged and writes resumed.

### Matrix F: 4 cells

30 trials per cell (Provisional); all 30 must pass.

| ID | Fault | Expected outcome |
|---|---|---|
| F1 | Live write sets currency on a row in the current batch | Live value retained |
| F2 | Backfill killed mid-batch, then resumed | Every expected ID filled as approved or listed unresolved; nothing overwritten |
| F3 | Old version changes `metadata` currency after fill | Reconciliation lists that order ID; not applicable only if D1 shows no such path |
| F4 | Constraint removed, writers reverted, redeployed | Inserts succeed; every NULL or mismatched ID detected, then filled or listed |

### Later hardening (non-blocking)

- Remove the temporary `metadata` write and the decoder after acceptance.
- Ask Finance whether earlier reports summed pilot amounts as USD (F-12).

## 4. Evidence, mechanisms and adjudications

The orchestrator re-read task.md:7-25, the anchors behind the verdict.

- **F-01.** A has no step that reads `metadata`. The default also applies to later inserts that omit the column: old instances during the roughly 20-minute rollout, and the batch job until changed. If 3% applies to all stored rows (Assumed), about 12 million rows are wrong. Whether old or batch inserts are ever non-USD is Unknown. Dropping the column does not recall reports.
- **F-02.** After the backfill, the next batch run either stops NOT NULL from being added or, once it is added, has its inserts rejected. A batch that did not run, inserted nothing or hard-codes `'USD'` would pass a plain "no new NULLs" check.
- **F-05.** 99.9% allows about 43 minutes and 12 are used, leaving about 31 against a 30-minute window. Overrun is Unknown. A rolling deploy is not shown to cost downtime; if it had to fit inside the window, about 10 minutes would remain for the statement.
- **F-06.** Dropping the column under an app that uses it breaks requests and discards values held only there. Reverting writing code while NOT NULL holds rejects inserts.

### Alternatives considered

Each principle assessment precedes its ruling.

- **Amended B.** First principles: the need is a true currency, not merely a non-null one. SRP: the order's writer states it; the database enforces presence; Finance owns when it reads. DRY: one decoder for history; writers do not parse the keys. **Selected.** Debt: the temporary `metadata` write and decoder, removed after acceptance by an owner still to be named.
- **Database trigger deriving currency.** First principles: it cannot supply a fact the insert does not carry. SRP: it makes a second authority. DRY: it copies the mapping. **Rejected as primary design.** Conditional fallback only if the batch owner cannot ship: writer-scoped attested classification, shared test vectors, stated precedence, measured write cost, on-call owner and removal condition. It leaves NULL rather than defaulting or rejecting, and NOT NULL waits until it can no longer emit NULL. Feasibility Unknown.
- **Backfill into a second column, expose later.** First principles: the need is a publication agreement. SRP: that is Finance's. DRY: it duplicates the value. **Rejected as default**: a rename or second backfill adds mixed-version risk.
- **Side table with "absent means USD".** Rejected by its proposer: it keeps the unsafe implicit default and misses the required-column goal.

### Challenges

| Challenge | Ruling | Effect |
|---|---|---|
| A trigger alone does not close writer gaps | Accepted | Trigger demoted; its author withdrew the claim |
| A view or readiness contract enforces nothing | Accepted | Control is a Finance commitment |
| Matching the backfill's own rule is circular | Accepted | Independent pilot list added to D7 |
| "No new NULLs" can pass vacuously | Accepted | D7 needs a real batch run |
| NULL-only repair misses stale values | Accepted | F-13 registered |
| Release Finance only after NOT NULL | Accepted | S4 precedes S5 |
| Second-column staging has its own cutover cost | Accepted | Rejected as default |
| Quiet-copy rehearsal is too weak | Accepted | Load L2 added |
| No fallback if batch owner cannot commit | Accepted | Stop before NOT NULL and release |
| Rolling deploy is not itself downtime | Accepted | F-05 revised |

Stopping before release protects Finance only if their read can actually be withheld.

No challenges were raised after the lock. Phase 3 reported no new findings.

## 5. Finding dispositions and coverage

| ID | Parent | Round | Mechanism | Evidence (basis; support) | Confidence | Reachability | Priority | Status (adjudication; disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Default records non-USD as USD | Observed; Requirements-Reviewed | High | Established for pilot rows | P0 | Accepted; Action planned |
| F-02 | - | 1A | Writers omit currency, defeating NOT NULL | Inferred; Requirements-Reviewed | High | Batch change ability Unknown | P0 | Revised; Action planned |
| F-03 | - | 1A | Finance reads unready values | Inferred; Requirements-Reviewed | Medium | Report effect Unknown | P0 | Revised; Unresolved |
| F-04 | - | 1A | No classification rule or independent identity source | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Unresolved |
| F-05 | - | 1A | Window against remaining budget | Observed and Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Action planned |
| F-06 | - | 1A | Rollback undesigned | Inferred; Requirements-Reviewed | High | Drop locking Unknown | P1 | Accepted; Action planned |
| F-07 | - | 1A | DDL locking and duration unmeasured | Assumed; Requirements-Reviewed | High | Unknown | P1 | Revised; Unresolved |
| F-08 | - | 1A | Replica lag from backfill or DDL | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Action planned |
| F-08a | F-08 | 1B | Overwrite of live values, or unresumable backfill | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Action planned |
| F-09 | - | 1A | Column breaks batch SQL or `SELECT *` | Assumed; Requirements-Reviewed | Low | Unknown | P1 | Accepted; Unresolved |
| F-10 | - | 1A | NULL handling and lagging-replica reads undefined | Inferred; Requirements-Reviewed | Medium | Unknown | P2 | Accepted; Action planned |
| F-11 | - | 1A | Invalid codes accepted | Inferred; Requirements-Reviewed | Medium | Unknown | P2 | Accepted; Action planned |
| F-12 | - | 1A | Existing reports may sum pilot as USD | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Accepted; Deferred |
| F-13 | - | 1B | Filled value goes stale | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Action planned |
| F-14 | - | 1B | USD premise for non-pilot unstated | Observed; Requirements-Reviewed | High | Unknown | P1 | Accepted; Unresolved |
| F-15 | - | 1B | Log or storage exhaustion stops writes | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Accepted; Action planned |

"Accepted" means the claim stands as a finding or open risk. It does not mean the mechanism was shown to occur. Worker aliases and history are in `registry.md` and `adjudications.md` beside this report.

**Coverage.** Inspected: all of task.md. Not inspected: schema, application and batch code, `metadata` contents, Finance queries, engine behaviour, data, replicas. No checks were executed.

## 6. Disagreements and blind spots

- **No disagreement on direction.** All three independently recommended amended B over A. The personas did not review this final wording or the final priorities.
- **Minor difference, ruled above:** whether a temporary trigger may reject a row or must leave it NULL.
- **Blind spots:** whether a complete pilot identity source exists; whether writers know the currency at creation; whether currency changes after creation; whether Finance can wait; whether the batch team can ship in time; how the unnamed engine locks and rewrites.
- **Shared limit:** agreement among same-family agents is not independent confirmation.
