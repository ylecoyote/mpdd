# Adding `currency` to `orders`: which rollout to take

## Part 1: Decision brief

### Recommendation

Take Proposal B, but not as written. Do not run Proposal A. Add the column only after all writers are known, the other team has been asked to change its batch job, and Finance has agreed not to read the column until the data has been checked.

### Why

1. **A records wrong currencies.** Its default labels every existing row USD, including the pilot orders (about 3% of orders; about 12 million rows if that share holds across the table). It has no step that reads `metadata`. Later inserts that send no currency also get USD. The values look valid, so no constraint will catch them, and dropping the column does not recall reports Finance has already produced.
2. **B misses a writer.** "Deploy code that writes it" does not cover the other team's nightly job. By inference, adding NOT NULL would then fail, or would succeed and reject the next night's inserts.
3. **Both show Finance bad data.** Finance reads the column as soon as it exists: false values under A, empty or partial ones under B.
4. **Nobody knows what the schema changes will lock or how long they take.** A needs a 30-minute window when about 31 minutes of this month's downtime budget remain. It is not stated whether announced maintenance counts against that budget. Staging alone does not make B non-blocking.

### What to do

Nothing below has been run or tested. Actions 1 to 9 each block the step named in them.

1. **Do first: list every path that inserts, updates or reads all columns of `orders`**, including the batch job's SQL. Name the database engine and version. For each path, record an owner and how it behaves before, during and after the column is added, including reads from replicas. Find out whether an order's currency can change after creation. No column is added until this is done.
2. **Get a named Finance owner to agree not to read the column until action 9 passes.** If Finance's read cannot be held back, stop and redesign how the column is published before adding it.
3. **Ask the batch job's owner to send currency explicitly.** If they cannot commit, stop before NOT NULL and before Finance reads. A database trigger is only a temporary fallback, with strict conditions given in the record.
4. **Have a named business owner approve the currency rules.** First profile `metadata` without changing it: both key spellings, disagreements, missing, blank and malformed values, and pilot orders with no key. Confirm that non-pilot orders really are USD, whether the pilot uses only one currency, and which codes are allowed. Unmatched values stay empty and listed; they never default to USD. Look for a list of pilot orders that does not depend on the `metadata` key. No backfill before this.
5. **Rehearse on a production-sized copy with both replicas**, with concurrent writes and, separately, with a long-running transaction as well. Cover the column add, backfill, adding and removing NOT NULL, and the column drop. Set a lock timeout, an abort rule and a named operator for each schema step. Replica lag must stay below the 30-second alarm. A step that fails is held.
6. **Before the production backfill, test the failure cases:** a live write during a batch, a killed and resumed backfill, an old version changing `metadata`, and a rollback followed by redeploy. Also check that log, storage and backup space fit the measured growth.
7. **Decide the downtime allowance.** Count blocked or failed requests in the rehearsal and set a ceiling below the minutes remaining on the day. Otherwise reschedule or change method.
8. **Then roll out.** Add the column as nullable with no default. Deploy all writers, including the batch job, and keep writing `metadata` for now. Backfill only empty values, in resumable batches that slow or pause on replica lag. Run schema steps outside the batch job and long reports.
9. **Check, constrain, then release.** Old application instances must be gone, and the batch job must have run, inserted rows and had its currency logic reviewed. Compare by order ID: no empty values, no unexplained mismatches, only allowed codes. Then add NOT NULL, watch one real batch run that inserts rows, compare again, and only then let Finance read.

**Rolling back:** undo in reverse order. For a planned rollback, Finance stops reading, then NOT NULL is removed, then writers are reverted. Never drop the column while any code still refers to it. If inserts are failing because a writer was missed, remove NOT NULL at once and tell Finance to stop in parallel. Do not add a default. Name who is paged if this happens overnight.

One lower-priority item does not block: ask Finance whether earlier reports already counted pilot amounts as USD.

### What would change this

- **Finance cannot hold back its read:** B as amended is not enough. Publishing through a separate column would have to be designed, at the cost of a rename or second backfill.
- **The batch job cannot be changed:** the rollout cannot finish unless a safe temporary bridge can be built, which is not known.
- **No independent pilot list exists:** completeness of the currency data cannot be shown. A named owner must decide whether to proceed.
- **Rehearsal shows a step cannot stay within the limits:** that step needs another method or a longer schedule. B's two-week estimate is itself untested.
- A fast column add would not rescue A, because its values would still be wrong.

### How far to trust it

This rests on reading the task statement only. No code, batch SQL, schema or data was seen, and nothing was run. Three separate reviewers agreed on rejecting A and amending B, but agreement is not testing, and they may share the same model blind spots. The case against A's default follows directly from the stated facts; lock times, lag, duration and whether the fixes work are all unknown. A few details of the rollback and checks above were added when the results were combined and were not put back to the reviewers.

The supporting record follows.

---

## Part 2: Review record

### 1. Verdict and scope

**Verdict:** amended B; A rejected. **Design Selected / Implementation Unverified.**

| Item | Value |
| --- | --- |
| Execution mode | A, isolated workers, relayed |
| Active | Larrynator, Curlytron, Moebot |
| Not used | Shempomatic: the request chooses between two given proposals |
| Missing or failed contributions, retries | None |
| Model-family mix | Not recorded; assume possible shared-family limitations |
| Artifact | `task.md` as supplied; no version identifier |
| Stage and breadth | Adoption; focused |
| Anchoring | Hybrid |
| Evidence achieved | Requirements-Reviewed; no execution; all remedies and checks Proposed |
| Phases | 1A, 1B, lock, 3, synthesis. 1C not applicable. Phase 2 skipped |

The orchestrator re-read the decisive anchors, `task.md:7-25`, at adjudication. Lock result: **No Material Friction**. The open items are facts to obtain. Phase 3 ran because F-01 to F-03 remain open in both proposals.

### 2. Prioritized action plan

Every check named is unexecuted. "Agreement" reflects recorded positions, not verification.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | A's default records non-USD orders as USD | No default; evidence-based classification | D2, D7; Requirements-Reviewed | High; all reject A |
| F-02 / P0 / 1A | B omits batch and old writers before NOT NULL | Explicit writer changes, batch included | D1, D7; Inferred | High; P0 over two P1 suggestions |
| F-03 / P0 / 1A | Finance reads false or partial values | Named Finance commitment; NOT NULL before release | D3, D7; Inferred | Medium; report effect unknown |
| F-04 / P1 / 1A | Backfill lacks classification and completeness rules | Approved rule; independent pilot list | D2, D7 | Medium |
| F-05 / P1 / 1A | A's window nearly consumes remaining budget | Measure loss; set ceiling | D4, D8 | Medium; overrun Assumed |
| F-06 / P1 / 1A | Rollback asserted, stages not independent | Reverse-order rollback | D4, D5 | High |
| F-07 / P1 / 1A | DDL locks and duration unmeasured | Rehearse; lock timeout; abort rule | D4 | High that unmeasured |
| F-08 / P1 / 1A | Backfill or DDL may breach replica lag | Lag-throttled batches | D4 | Medium; reachability Unknown |
| F-08a / P1 / 1B | Backfill overwrites live values or cannot resume | Atomic NULL guard; checkpoints | D5 (F1, F2) | Medium; Inferred |
| F-09 / P1 / 1A | New column may break batch or `SELECT *` | Read all paths first | D1 | Low |
| F-10 / P2 / 1A | NULL reads and lagging-replica reads undefined | Define behaviour per path | D1 | Medium |
| F-11 / P2 / 1A | CHAR(3) accepts invalid codes | Approve and check allowed codes | D2, D7 | Medium |
| F-12 / P2 / 1A | Existing reports may already mis-sum pilot amounts | Ask Finance | Later Hardening | Low |
| F-13 / P1 / 1B | Filled values go stale against metadata | Precedence rule; re-compare | D5 (F3, F4), D7 | Medium; Assumed |
| F-14 / P1 / 1B | "Non-pilot means USD" is unsupplied | Business owner confirms | D2 | High that unstated |
| F-15 / P2 / 1B | Updates may exhaust log or storage | Measure headroom; set stop level | D4, D6 | Low; Assumed |

**Operations behind the table**

- **Writers** set `currency` from what they know at order creation, not by re-parsing the two `metadata` keys. A literal `'USD'` is acceptable only if the writer's owner attests that it cannot create pilot orders; record the attestation beside the rule. Later pilot evidence on its rows stops release. How to identify those rows is unknown until the batch SQL is read.
- **One decoder, one job.** The key decoder lives only in the historical and repair job, and is retired after acceptance. A business owner versions its outcomes (USD, pilot code, UNRESOLVED) and test vectors. UNRESOLVED stays NULL, is listed with order ID and rule version, and holds NOT NULL.
- **Backfill and re-comparison** walk checkpointed key ranges. Filling uses `WHERE currency IS NULL`, evaluated atomically in the updating statement. A non-NULL disagreement is listed, never overwritten, until the owner decides which of column and `metadata` wins. Rerun after the last old writer is gone, before release, and after any rollback or redeploy. The job cannot show that the rule is complete.
- **Lag bound:** `L_pause + Δ_batch < 30 s`, where `L_pause` is the lag in seconds at which no new batch starts and `Δ_batch` is the worst measured further lag in seconds from batches in flight. It excludes lag from other workloads and DDL.
- **Time bound:** `r ≥ N / (86400 · D · u)` rows per second; `N` rows to update (at most about 400 million when writers are first deployed), `D` days, `u` unpaused fraction. With assumed `D = 7`, `u = 0.5`, `r` is about 1,320. If that cannot be sustained within the lag bound, extend `D`; do not raise `L_pause`.

**Rollout states**

| State | Guard to enter | Permitted rollback |
| --- | --- | --- |
| S0 today | None | None needed |
| S1 nullable, no default | D1, D2 inventory/profile, D3, rehearsal, lock timeout | Drop column only if unreferenced |
| S2 all writers write | Application rollout complete; batch change shipped | Revert writers to S1; re-compare on re-entry |
| S3 backfill | Batch inserted rows, no NULLs; rules approved; D4 to D6 | Pause; keep values |
| S4 NOT NULL | D7 first stage | Drop constraint, return to S3 |
| S5 Finance reads | D7 second stage | Finance stops, then constraint, then writers |

Issued reports are not recalled by any rollback.

### 3. Decision Gates and First Strike

All gates are **Unanswered / Proposed**. A failed or unanswered gate holds the step it guards. Gates D1 to D8 and both matrices come from Moebot's Phase 3 contribution. Orchestrator additions without persona review: replica-read behaviour in D1, the allowed-code criterion in D7, the rule against dropping a referenced column, and the tracing of D4 to F-05.

| Gate (findings) | Method | Pass criterion | If it fails | Decision value |
| --- | --- | --- | --- | --- |
| D1 writers and readers (F-02, F-09, F-10, F-13) | Read code and SQL of every insert, update, `SELECT *` and replica read; name engine and version | Each path has owner and stated behaviour before, during, after; post-creation currency change answered | No column added | Shows whether B can complete |
| D2 classification (F-01, F-04, F-11, F-14) | Read-only profile and test vectors (below) | Owner approves every outcome, USD premise, allowed codes; no default; unmatched never USD | No backfill | Protects value correctness |
| D3 Finance (F-03) | Named commitment | Owner agrees not to read until D7 passes | No column added; if read cannot be withheld, redesign publication | Decides whether B suffices |
| D4 rehearsal (F-05, F-06, F-07, F-08, F-15) | Matrix R | All cells pass | Step held | Replaces unknown lock and lag behaviour |
| D5 faults (F-06, F-08a, F-13) | Matrix F | All cells pass | No production backfill | Tests recovery and data preservation |
| D6 capacity (F-15) | Compare rehearsed log and storage growth with free space on primary, each replica, backups | Growth times safety factor (open) fits each; runtime stop level set (open) | No backfill | Avoids stopping writes |
| D7 NOT NULL, then release (F-01 to F-04, F-11, F-13) | Old writers gone; batch review; reconcile by order ID | See below | No constraint or no release | Final correctness check |
| D8 budget (F-05) | Count blocked or failed requests in D4; restate remaining budget on the day | Predicted loss within team ceiling (open), below remaining minutes | Reschedule or change method | Protects availability target |

**D2 test vectors:** each spelling; both agreeing; both disagreeing; missing; blank; malformed; non-ISO; pilot ID with no key.

**D7 criteria.** Before NOT NULL: the batch ran, inserted more than 0 rows and its currency derivation was reviewed; zero NULLs; every independently listed pilot ID is correct or explicitly unresolved with an owner; zero unexplained mismatches; only allowed codes. An unresolved row that is NULL still holds NOT NULL. Before release: NOT NULL confirmed, one real batch run with inserts observed afterwards, and reconciliation repeated. If no independent pilot list exists, classification completeness is reported as **unverified** (known minimum plus unknown remainder), and a named owner decides whether to proceed.

**Matrix R: 10 cells**, 5 operations by 2 loads, on a production-sized copy with both replicas.

| Operation | L1: concurrent writes | L2: writes plus long-running reader or transaction |
| --- | --- | --- |
| Add nullable column | R1 | R2 |
| Full backfill | R3 | R4 |
| Add NOT NULL | R5 | R6 |
| Remove NOT NULL | R7 | R8 |
| Drop column (full rollback) | R9 | R10 |

- 3 trials per cell (Provisional); all 3 must pass.
- Every cell: blocked and failed writes within the ceiling (open); replica lag below 30 s; log and storage growth recorded.
- R1, R3, R4, R5, R7 and R9 must complete.
- R2, R6, R8 and R10 must either complete within the ceiling, or abort at the lock timeout (open) with the schema unchanged and writes resumed.

**Matrix F: 4 cells**, 30 trials each (Provisional); all 30 must pass.

| ID | Fault | Expected outcome |
| --- | --- | --- |
| F1 | Live write sets currency on a row in the current batch | Live value retained |
| F2 | Backfill killed mid-batch, then resumed | Every expected ID filled as approved or listed unresolved; no non-NULL value overwritten |
| F3 | Old version changes `metadata` currency after fill | Reconciliation lists the order ID; not applicable only if D1 shows no such path |
| F4 | Constraint removed, writers reverted, then redeployed | Inserts succeed; every NULL or mismatched ID detected, then filled or listed |

The matrix IDs F1 to F4 are test cells, distinct from finding IDs F-01 onward.

**Later Hardening (non-blocking):** remove the temporary `metadata` write after acceptance, with an owner and date; ask Finance about earlier reports (F-12).

**First Strike:** run D1, starting with the batch job's insert SQL, its owner, and the engine and version. It shows whether a missed or unchangeable writer blocks B, and what the rehearsal must model.

### 4. Evidence, mechanisms and adjudications

**Decisive evidence** (`task.md`)

- **F-01:** `:18` sets `DEFAULT 'USD'`; `:11` says about 3% are another currency, recorded only in `metadata`. Existing pilot rows being mislabelled follows from the statement. Whether old-version or batch inserts after the ALTER are non-USD is Unknown.
- **F-02:** `:12` the batch job has its own SQL; `:23` B deploys writing code; `:10` versions overlap. That the deploy does not cover the batch is Inferred. Rows inserted as NULL after the backfill pass also stay NULL.
- **F-03:** `:13` Finance reads on column existence. The effect depends on Finance's queries (Unknown).
- **F-05:** `:9` gives 43 − 12 = about 31 minutes; `:15` a 30-minute window. The 20-minute rolling deploy (`:10`) is not shown to consume downtime. If it had to fit in the window, about 10 minutes would remain for the ALTER, a condition the task does not state.
- **F-06:** `:21` dropping the column under an application that uses it breaks it and discards values held only there. `:23` reverting writers under NOT NULL rejects inserts.
- **F-07:** `:25` no duration or locking measurement; `:8` engine unstated.

**Principle check: trigger that derives currency in the database.** First Principles: the requirement is a true currency from every writer; a trigger derives only from what the insert carries, so it compensates for a missing writer change and cannot supply an absent fact. SRP: the writer creating the order owns the value; a trigger adds a second authority during coexistence with no stated precedence. DRY: it is another copy of the `metadata` mapping.

**Ruling: Rejected as primary design.** Curlytron withdrew the claim that it closes the deploy, batch and backfill gaps together. It is a conditional fallback only if the batch owner cannot ship: temporary; writer-scoped attested classification; shared test vectors; measured write cost; stated precedence; on-call owner; removal condition; never defaults. It leaves unknowns NULL rather than rejecting orders, so NOT NULL cannot be added while it can still emit NULL. Moebot allowed reject or NULL; Larrynator's leave-NULL position was adopted. A fault in a trigger could stop all order writes. Feasibility is Unknown.

**Principle check: separate staging column, exposed later.** First Principles: the need is that Finance not read unready data, which is a publication agreement. SRP: Finance owns when it reads. DRY: a second column duplicates the value. **Ruling: Rejected as default**, because a rename or second backfill adds mixed-version risk. Revisit only if Finance's read cannot be deferred, then design its cutover.

**Principle check: the recommended amendments.** The writer owns the value, the database enforces presence, and one business-owned mapping serves backfill and reconciliation. Temporarily keeping `metadata` is intentional redundancy for rollback, removed after acceptance.

**Rejected alternative:** a pilot-only side table with "absent means USD". Curlytron raised and rejected it: it does not meet the required-column goal and makes the unsafe default permanent.

**Challenges**

| Challenge | Ruling | Effect |
| --- | --- | --- |
| Trigger cannot fill keyless inserts; adds hidden second authority | Accepted | Explicit writer changes remain prerequisite |
| View or readiness contract enforces nothing; no "current source" stated | Accepted | Control is a Finance commitment |
| Matching against backfill's own mapping is circular | Accepted | Independent pilot list, or unverified |
| "No new NULLs" can pass vacuously | Accepted | Batch must run, insert, be reviewed |
| `IS NULL` backfill never repairs stale values | Accepted as risk | F-13 registered; reachability Unknown |
| Release Finance only after NOT NULL | Accepted | Order changed |
| Staging column is not free | Accepted | Last resort |
| Quiet-copy rehearsal too weak | Accepted | Concurrent load and long reader added |
| No fallback if batch owner cannot commit | Accepted | Stop before NOT NULL and release |
| Rolling deploy is not shown to be downtime | Accepted | F-05 revised |

Stopping before NOT NULL does not itself protect Finance if its read cannot be withheld; D3 covers that case.

**Synthesis reconciliation (not persona-reviewed):** Larrynator has Finance stop first on rollback; Moebot removes the constraint first when a writer is failing. Planned rollback follows Larrynator. With failing inserts, restore writes at once and tell Finance to stop in parallel.

### 5. Finding dispositions and coverage

| ID | Parent | Basis | Adjudication | Disposition | Aliases / history |
| --- | --- | --- | --- | --- | --- |
| F-01 | none | Observed | Accepted | Action planned | L-1, CT-1, M-1 |
| F-02 | none | Inferred | Revised | Action planned | L-2, CT-2, M-2, M-7; trigger claim narrowed |
| F-03 | none | Inferred | Revised | Action planned | L-3, CT-1, M-5 |
| F-04 | none | Assumed | Revised | Action planned | L-5, CT-3, M-4; circular check removed |
| F-05 | none | Observed arithmetic; overrun Assumed | Revised | Action planned | L-4, CT-4, M-3 |
| F-06 | none | Inferred | Accepted | Action planned | L-6, CT-7, M-2, M-3 |
| F-07 | none | Assumed | Revised | Action planned | L-7, L-10, CT-5, M-6 |
| F-08 | none | Inferred | Revised | Action planned | L-8, CT-6, CT-10, M-6; split in 1B |
| F-08a | F-08 | Inferred | Pending | Action planned | From CT-10, M-6 |
| F-09 | none | Assumed | Accepted as open unknown | Action planned | L-9 |
| F-10 | none | Inferred | Accepted as open unknown | Action planned | CT-6, M-7, M-8 |
| F-11 | none | Inferred | Accepted as open unknown | Action planned | CT-8 |
| F-12 | none | Assumed | Accepted as open unknown | Deferred | CT-9; outside rollout |
| F-13 | none | Assumed | Accepted as unverified risk | Action planned | N-L1, M-9 |
| F-14 | none | Observed omission | Accepted as unverified risk | Action planned | CT-11 |
| F-15 | none | Assumed | Accepted as unverified risk | Action planned | M-10 |

No finding's support exceeds Requirements-Reviewed. No remedy is applied.

**Coverage.** Inspected: `task.md`, through writer coverage, silent defaults, publication to readers, rollback order, availability arithmetic and replica effects. Not inspected: code, schema, batch SQL, Finance queries, data and engine behaviour, none of which were supplied. Executed: nothing. This is a focused review, not an exhaustive one.

### 6. Unresolved disagreements and remaining blind spots

No unresolved disagreement on direction. The differences on rejecting versus leaving NULL and on rollback order are resolved above; the latter resolution has no persona review.

Material unknowns: engine and version; DDL lock and duration behaviour; whether announced maintenance counts against availability; the batch owner's ability to change; whether Finance can defer; an independent pilot list; whether currency changes after creation; the USD premise; replica read routing; capacity headroom. Ceilings, lock timeout, safety factor and trial counts are open or Provisional. Model-family independence is not established.
