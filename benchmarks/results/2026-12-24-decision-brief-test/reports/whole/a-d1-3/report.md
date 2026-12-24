# `orders.currency` rollout: decision report

# Part 1: Decision brief

## Recommendation

Take the staged approach (B), but not as written, and do not run A. Before Finance relies on the column or it is made NOT NULL, the team must show that every writer sets the right currency and that the historic values have been checked.

## Why

1. **A would record wrong currencies as fact.** It gives existing rows `USD`, including pilot orders paid in another currency, and it contains no step to correct them. Finance reads the column at once. A wrong `USD` cannot be told from a true one by looking at the column. Old application instances, and the other team's nightly job, would also get `USD` without any error if they do not set the column. This rests on the proposal text and the supplied facts, and no timing test would remove it.
2. **B as written misses writers.** It changes "code", but the nightly job uses its own SQL, and old and new application versions overlap for about 20 minutes. Assuming there is no default, these writers leave NULLs. The NOT NULL step then fails, or their inserts are rejected afterwards. We have not seen the job's SQL.
3. **Finance could read incomplete or unverified data.** During B the column is empty or partly filled, possibly for the whole two weeks. Checking it against the same `metadata` rule used to fill it proves only that the copy matches, not that it is right.
4. **Nothing is known about blocking or duration, for either proposal.** About 31 minutes of this month's downtime allowance remain (43 minus 12). A 30-minute window would leave about 1 minute, if announced maintenance counts. Staging alone does not make B's schema steps non-blocking.

## What to do

In order. "Blocks" says what each action holds up.

1. **First action. Profile the existing data and find an independent record of pilot orders.** Read only. Count rows with each of the two key spellings, both, conflicting values, invalid values, and no key. Find a source outside `metadata` that says which orders are pilot orders and, ideally, what was actually charged. It is not known that one exists. *Blocks the backfill and Finance's use.*
2. **Agree the rules.** A named owner in Finance or product decides what each class of row means, including whether all non-pilot orders are USD and whether the pilot uses one currency. Write this as one mapping with shared test cases, for historic rows. New orders should take their currency from whatever actually determines the transaction; confirm that such a source exists. Never treat "no key" as USD unless pilot membership is independently established. Unresolved rows stay empty. *Blocks writing and backfilling.*
3. **List every writer to `orders`.** Use evidence from the database as well as code repositories. For each, record where its currency value comes from, so a hardcoded `USD` does not pass. Get a committed change date from the nightly job's owner, and ask about its run time and whether it can be safely re-run. *Blocks NOT NULL; the schedule question blocks any schema change.*
4. **Tell Finance now.** They should not read the column until step 9. Name what they use in the meantime, or say that per-currency reporting is unavailable until then. No interim source is stated in the request. *Blocks release to Finance.*
5. **Rehearse on a production-sized copy**, with replicas and replayed write load: add the nullable column, a backfill slice, add NOT NULL, remove it, and drop the column. Include the nightly job's inserts running during the schema steps. Measure write blocking, duration, replica lag, and disk and log growth. Name the engine and version first. Set the blocking limit beforehand, well inside the remaining allowance; replica lag must stay under the 30-second alarm. Set an abort point and an owner for each production step. *Blocks any production change.*
6. **Add the column as nullable with no default.** Adding a `USD` default "to keep old writers working" brings back A's defect.
7. **Deploy all writers**, both application code paths and the nightly job. New readers must tolerate empty values. Keep writing `metadata` during the transition. Wait for the rolling deploy to finish. From then on, do not roll the application back to a version that does not write the column.
8. **Backfill** in small, resumable batches that fill only empty rows, pause on replica lag well below 30 seconds, and can be re-run for stragglers. Let the measured rate set the dates; "two weeks" is an estimate.
9. **Check, then release to Finance.** Compare stored values with the mapping and, separately, with the independent record (totals or a sample). If no independent record exists, Finance must accept that risk explicitly before using the column.
10. **Add NOT NULL last**, only after every listed writer is changed, no empty rows remain, and at least one confirmed run of the nightly job has passed. If any row is unresolved, do not add it yet.

**Rollback.** Write it down per stage before starting. Once new code is writing the column, stop and keep the data; do not drop the column, and do not revert past the writing version. If an older version is unavoidable after NOT NULL, remove the constraint first, or every insert from that version is likely to fail. Rehearse that as a last resort.

## What would change this

- **A rehearsal showing A's statement is fast and non-blocking** removes only the downtime objection. The wrong-currency objection stays.
- **Proof that every existing order really is USD and every writer can only create USD orders** would remove the case against A's default. This contradicts the supplied facts.
- **A rehearsal showing B's schema steps block writes too long** would not revive A. The team would need a different method for that engine.
- **No way to identify pilot orders independently:** the direction holds, but the column cannot be certified correct, NOT NULL may have to wait, and Finance must decide whether to accept it.

## How far to trust it

Only the request text was read. Nothing was run, and no schema, code, job SQL, data or engine documentation was examined. The rejection of A follows from the supplied facts and is the firmest part. Claims about locking, replica lag and failures of specific writers are inferred or unknown, and every proposed fix and check is untested. Three separate reviewers reached the same direction; their independence is limited and agreement is not proof. Two of them would have ranked the writer gap or A's downtime risk as immediate blockers in their own right. Here those are held by the checks above, which does not change the advice. Two late points, the hardcoded-`USD` risk and the nightly job colliding with a schema change, were not reviewed by the others.

A few lower-priority items (values changing after backfill, and other readers or writers breaking on a new column) are in the review record below, with the supporting detail.

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** reject A; adopt B as amended, with gates G1 to G6 holding the production path. **Requirements-Reviewed. Design Selected / Implementation Unverified.**

- **Mode:** A, isolated workers, relayed. Phases run: 1A, 1B, adjudication. 1C skipped (Shempomatic not active). Phase 2 skipped (No Material Friction). Phase 3 skipped (no trigger: focused review; the only P0 is removed by not taking A; no greenfield alternative).
- **Active personas:** Larrynator, Curlytron, Moebot. **Missing:** none. Shempomatic was not added (no zero-based design question).
- **Model-family mix:** not recorded. Do not treat agreement as independent corroboration.
- **Artifact:** `task.md`, single version. **Anchoring:** Hybrid. **Stage:** adoption. **Breadth:** focused.
- **Evidence scope:** `task.md` lines 5 to 25, re-read at adjudication. Those anchors are source-checked as statements in the request only. They do not verify any implementation or engine behaviour.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | A's default records false USD; no backfill | Reject A; no default on B | Inferred effect; fix Proposed | High; all three |
| F-02 / P1 / 1A | Uncovered writers leave NULL or are rejected | Inventory, change writers before NOT NULL | Inferred; G3 | High; C suggested P0 |
| F-03 / P1 / 1A | Derivation rule undefined, no single owner | Written mapping; writers use own source | Inferred; G1, G4 | High; revised wording |
| F-04 / P1 / 1A | Missing key indistinguishable from USD | Independent pilot discriminator | Assumed; G1 | Medium; all raised |
| F-05 / P1 / 1A | "Non-pilot is USD" is unstated | Named owner decides | Assumed; G1 | High that unstated |
| F-06 / P1 / 1A | Finance reads partial or NULL column | Release gate; name interim source | Inferred; G4 | High; revised |
| F-07 / P1 / 1A | A's duration and locking unmeasured; thin budget | Moot if A rejected; else measure | Observed arithmetic; G5 | High unknown; C suggested P0 |
| F-08 / P1 / 1A | B's DDL locking and duration unknown | Rehearse each statement | Unknown; G2 | High |
| F-09 / P1 / 1A | A's rollback loses data, needs app revert | Do not take A | Inferred; G6 | Medium |
| F-10 / P1 / 1A | Stage rollback undefined; order-dependent; possible outage | Rollback floor; per-stage runbook | Inferred; G6 | High; revised |
| F-11 / P1 / 1A | DDL or backfill may breach lag alarm | Rehearse DDL; throttle backfill | Inferred/Assumed; G2 | Medium; revised |
| F-12 / P1 / 1A | Backfill capacity and safety unmeasured | Resumable lag-paced batches; no fixed date | Assumed; G2 | Medium; revised |
| F-13 / P1 / 1A | New readers must tolerate NULL | Separate write and rely-on-read deploys | Inferred; G6 | High |
| F-14 / P2 / 1A | Values may go stale or be overwritten | Fill only NULLs; compare values | Assumed; G4 | Low; revised |
| F-15 / P2 / 1A | Added column may break other access | Check during inventory | Assumed; G3 | Low |
| F-16 / P1 / 1B | No independent correctness oracle identified | Independent totals or sample, or accepted residual | Inferred; G4 | High; Curlytron, Larrynator concurs in LX-2 |
| F-17 / P1 / 1B | Writer may satisfy gate by hardcoding USD | Check each writer's value source | Assumed; G3 | Low; peers not asked |
| F-18 / P1 / 1B | Nightly job may collide with blocking DDL | Check schedule and re-run safety | Assumed; G2, G5 | Medium; peers not asked |

**Material dissent on priority.** Curlytron proposed P0 for F-02 (adopting B as written) and for F-07 (A, held by a measurement gate), and was not asked after the challenges LX-4 and LX-5. Moebot proposed P0 for F-02, scoped to the constraint step, and accepted P1 provided a gate holds that step. G3 does.

**Amended B sequence:** G1 and G3 inventory → rehearsal (G2) → nullable column, no default → all writers, both application code paths and the batch job; readers tolerate NULL; `metadata` still written → drain the rolling deploy and set the rollback floor → backfill and catch-up → reconcile and release to Finance (G4) → NOT NULL (G3), deferred while unresolved rows remain.

**Removal condition for dual writing:** reconciliation passed and no remaining `metadata` readers. The application team as owner is assumed, not confirmed.

## 3. Decision gates and first strike

All gates are **Proposed and unexecuted**, and block at this adoption stage. They merge Moebot's G1 to G5 with the adopted 1B changes and add G6 for rollback and reader tolerance. Curlytron challenged G1, G3 and G4 in 1B. The merged plan, G6, and the cell list below had no persona review.

| Gate (type) | Decision held, findings | Method | Acceptance | Value; if it fails |
| --- | --- | --- | --- | --- |
| G1 Data rule (static, business) | Writing, backfill: F-03, F-04, F-05 | Read-only profile of all rows; named owner rules | See G1 criteria | Prevents false values; do not backfill |
| G2 Rehearsal (empirical) | Any DDL or backfill: F-08, F-11, F-12, F-18 | Matrix M below | All cells meet expected outcome | Finds blocking early; choose another method, re-rehearse |
| G3 Writers (static, empirical) | NOT NULL: F-02, F-15, F-17 | Inventory from database-side evidence and code | See G3 criteria | Prevents rejected inserts; keep column nullable |
| G4 Finance release (reconciliation) | Report use: F-06, F-14, F-16 | Identity-level and independent comparison | See G4 criteria | Protects reports; Finance does not use column |
| G5 Budget and abort (business) | Each production step: F-07, F-18 | Confirm budget rule, schedule, owners | See G5 criteria | Bounds downtime; do not schedule |
| G6 Rollback and readers (artifact, empirical) | Writer deploy onward: F-09, F-10, F-13 | Written per-stage runbook; cells M8 to M10 | See G6 criteria | Avoids data loss or outage; do not deploy |

**G1 criteria.** Every row falls in exactly one class: each key spelling, both agreeing, both conflicting, invalid value, no key. Each class has an owner-approved meaning, which may be "unresolved, stays NULL". "No key" is classed USD only where pilot membership is established independently of `metadata`. Valid currency codes are confirmed (`CHAR(3)` does not do this). A bulk USD shortcut without per-row derivation is allowed only if the pilot set is first independently enumerated and Finance stays gated.

**G3 criteria.** Every insert and update path is listed, changed, and its currency value source recorded and approved; no unapproved constant. The batch owner has committed and deployed. Column-less inserts and `SELECT *` consumers are checked. No NULLs remain after at least one confirmed batch run. A longer soak is the team's choice (the earlier 7-night figure has no source). Residual risk: an unlisted rare writer.

**G4 criteria.** Expected identities are all order rows, plus independently enumerated pilot orders. Each is classified as matching the mapping, or listed as unresolved. No mismatches between stored value and mapping. Pilot totals or a sample agree with a record independent of `metadata` (sample size and tolerance are open decisions). If no independent record exists, a named Finance decision-maker accepts the residual in writing, or the column is not released. Unresolved rows are visibly excluded and reported as such.

**G5 criteria.** It is confirmed whether announced maintenance counts against 99.9%. Each step has an abort threshold and owner, and the behaviour of a cancelled statement is known from the rehearsal. No schema step overlaps the nightly job unless M7 passes, and the job's re-run safety is confirmed.

**G6 criteria.** Each stage has a written rollback. The floor (no version that does not write `currency`, once writers are deployed) is enforced by a named owner. Removal of NOT NULL is rehearsed as the last resort. Column values are preserved by every rollback after writes begin.

### Matrix M (10 cells; 3 trials per cell, Assumed / Provisional)

Environment: production-sized copy, one primary and two replicas, replayed write load (rate taken from observed traffic), named engine and version. A cell passes only if all 3 trials meet its outcome. **Common rule C:** longest write blocking is within a limit set in advance by the team (open decision, well under the remaining budget); replica lag stays under 30 s; duration, disk and log growth are recorded; concurrent legitimate writes succeed (success control).

| Cell | Case | Expected outcome |
| --- | --- | --- |
| M1 | Add nullable column, no default | C; old-style inserts succeed with NULL |
| M2 | Backfill slice under load | C; targeted rows filled; live-written values unchanged |
| M3 | Backfill paused at lag threshold, killed, resumed | C; no row overwritten or skipped; lag recovers |
| M4 | Add NOT NULL, all rows filled | C; updated writers' inserts succeed afterwards |
| M5 | Remove NOT NULL | C; an omitting insert then succeeds |
| M6 | Drop column before any writer deploy | C; old-style inserts succeed |
| M7 | Batch job's inserts running during M1, M4, M5, M6 statements | C; each expected order present exactly once |
| M8 | Roll back application to the floor version after NOT NULL | Inserts succeed with correct currency; no values lost |
| M9 | New readers against NULL and filled rows | Both handled; NULL never shown as USD |
| M10 | Cancel each DDL statement mid-run | C; resulting schema state known and writes resume |

The lag pause threshold must sit well below 30 s; its value is to be measured. Pausing a backfill does not remove lag already queued, and throttling cannot pace a single DDL statement. The backfill completion date follows the measured rate. About 930 rows/s was derived from an assumed 5-day run and is not a requirement.

### Later hardening

No separate non-blocking items were recorded beyond the optional longer soak in G3.

### First strike

Run the G1 read-only profile and establish whether an independent record of pilot membership or charged currency exists. **Expected value:** high. It determines whether the backfill can be completed, whether NOT NULL is reachable, and whether Finance can get a verified column at all.

## 4. Evidence, mechanisms and adjudications

### Decisive mechanisms

- **F-01.** Observed: `task.md:11` (pilot currency only in `metadata`), `:13` (Finance reads at once), `:15-21` (A has no backfill), `:18` (`NOT NULL DEFAULT 'USD'`). Inferred: existing rows and omitting inserts read `USD`. About 12M rows if the 3% share holds across 400M (Assumed). Guard: no USD default in B either.
- **F-02.** `task.md:10`, `:12`, `:23`. Assumes no default and ordinary NOT NULL rejection. Batch SQL unseen.
- **F-07.** `task.md:9`, `:15`, `:25`. 43 − 12 = 31 minutes. An overrun is not established.
- **F-10.** Includes: dropping the column in a B rollback after new code writes it loses data unless `metadata` is still written; reverting to a pre-write application after NOT NULL rejects every order insert (full write outage, assuming no default); a reverted backfill cannot tell its values from application-written ones unless designed to.

### Principle assessment (written before the rulings)

- **First Principles:** the requirement is a correct currency on every order; non-null alone does not meet it. A's default satisfies the constraint by manufacturing a value.
- **SRP:** the transaction's currency source owns the value; a schema default competes with it.
- **DRY:** column plus `metadata` is temporary duplication for the transition; historic parsing needs one written mapping.
- Amended B adds no new flag or state: NULL means unknown, and the Finance release is a one-time sign-off.

### Challenge rulings

| Challenge | Target | Ruling | Basis and effect |
| --- | --- | --- | --- |
| LX-1 writers use the transaction source | F-03 | Accepted | `task.md:11`; mapping is for historic rows; writer source unknown |
| LX-2, CX-1 same-rule reconciliation is circular | F-03, F-06 | Accepted | Follows from construction; new F-16 |
| LX-3, MX-2, CX-5 zero NULLs is a snapshot | F-02 | Accepted | Inventory, database-side evidence, rollback floor required |
| LX-4 F-02 is P1 | F-02 | Accepted | Depends on unseen SQL; gate holds NOT NULL |
| LX-5 F-07 is P1 | F-07 | Accepted | Overrun not established |
| LX-6 keeping A's column keeps its default | F-09 | Accepted | Rollback must also remove default, repair rows, hold Finance |
| CX-2 "neither key" cannot default to USD | F-04 | Accepted | Tightens G1; claim stands |
| CX-3 bulk USD shortcut recreates A | F-12, F-01 | Accepted | Conditions written into G1 |
| CX-4 930 rows/s is not a requirement | F-12 | Accepted | Schedule was assumed |
| CX-6 interim Finance source not shown | F-06 | Accepted | `task.md` states none |
| MX-1 NOT NULL conflicts with unresolved rows | F-03, F-04 | Accepted | Defer NOT NULL |
| MX-3 prefer rollback floor | F-10, F-08 | Revised | Floor is normal rule; removal still rehearsed |
| MX-4 compare values, not only NULLs | F-03, F-14 | Revised | Added; cannot catch values `metadata` lacks |
| MX-5 throttling cannot pace DDL | F-11 | Accepted | DDL has own go/no-go |
| MX-6 batch job may not call a shared resolver | F-03 | Revised | Written mapping with shared test cases |

No challenge was Rejected and none was raised after the lock.

**Alternatives considered.** A with a backfill added: does not close the window in which Finance reads wrong values. Database-side derivation of currency: engine support and write cost unknown; not selected.

**Change to the recommendation from critique.** The direction did not change. The critique added independent verification, the value-source check on writers, the rollback floor, deferral of NOT NULL, and removed the fixed backfill rate and soak length.

**Materiality Lock:** zero issues, No Material Friction. The open points need data or decisions, not further debate.

## 5. Finding dispositions and coverage

Basis, support and reachability: "R-R" means Requirements-Reviewed; "S-C" means the cited `task.md` anchors were re-read, not that any effect was demonstrated.

| ID (origin aliases) | Basis / support | Reachability | Adjudication | Disposition |
| --- | --- | --- | --- | --- |
| F-01 (F-L1, C-1, M-1) | Observed text, inferred effect / S-C | Inferred from facts | Accepted | Action planned |
| F-02 (F-L2, C-2, M-2) | Inferred / S-C | Batch SQL unseen | Revised | Action planned |
| F-03 (L-2, C-3, C-10, M-3) | Observed split, inferred effect / S-C | Data unprofiled | Revised | Action planned |
| F-04 (L-3, C-3) | Assumed / R-R | Unknown | Accepted | Action planned |
| F-05 (L-2, C item 5, M-3) | Assumed / R-R | Unknown | Accepted | Action planned |
| F-06 (L-1, C-3, M-7) | Inferred / S-C | Finance queries unknown | Revised | Action planned |
| F-07 (F-L3, C-4, M-4) | Observed arithmetic / S-C | Overrun unknown | Accepted | Action planned |
| F-08 (F-L3, C-8, M-5) | Observed gap / S-C | Unknown | Accepted | Action planned |
| F-09 (L-5, C-5, M-8) | Inferred / R-R | Unknown | Revised | Action planned |
| F-10 (L-4, C-6, M-2) | Inferred / R-R | Inferred | Revised | Action planned |
| F-11 (L-6, C-7, M-6) | Inferred/Assumed / R-R | Unknown | Revised | Action planned |
| F-12 (M-9) | Assumed / R-R | Unknown | Revised | Action planned |
| F-13 (L-7, M-10) | Inferred / R-R | Inferred | Accepted | Action planned |
| F-14 (L-8, C-9) | Assumed / R-R | Unknown | Revised | Action planned |
| F-15 (M-10) | Assumed / R-R | Unknown | Accepted | Action planned |
| F-16 (Curlytron N-1) | Inferred / R-R | Unknown | Accepted | Unresolved (oracle may not exist) |
| F-17 (Larrynator L-9) | Assumed / R-R | Unknown | Accepted (not put to peers) | Action planned |
| F-18 (Moebot N-1) | Assumed; job existence observed / R-R | Unknown | Accepted (not put to peers) | Action planned |

"Accepted" records that the claim stands as registered. It does not verify the mechanism or its remedy. "Action planned" means recommended, not applied. No risk has been accepted by anyone.

**Coverage.** Inspected: `task.md`, both proposals. Not supplied or examined: schema, application code, batch SQL, data, engine documentation. Executed checks: none. This is a focused review, not exhaustive.

## 6. Unresolved disagreements and remaining blind spots

- Priority dissent on F-02 and F-07 as stated in section 2.
- Engine and version, and therefore all locking, duration, lag and cancellation behaviour.
- Whether an independent correctness record exists, and whether new writers have a transaction-level currency source.
- The full writer set, the batch job's SQL, data source and schedule.
- Finance's queries, their treatment of NULL, their interim source, and which reads go to replicas.
- Whether currency can change after an order is inserted.
- Whether announced maintenance counts against the availability target.
- Model families of the workers were not recorded, so shared blind spots cannot be ruled out.
