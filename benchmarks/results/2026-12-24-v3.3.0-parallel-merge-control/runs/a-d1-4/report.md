# Review: rolling out a required `orders.currency` column

## 1. Executive verdict and scope

**Do not run Proposal A. Take Proposal B's staged shape, but not B as written.**

- A's `DEFAULT 'USD'` would label non-USD pilot orders as USD, Finance would read the values at once, and they could not be told apart from real USD.
- B as written has no plan for the batch job or old instances, rows whose currency cannot be derived, Finance reading a half-filled column, or a safe rollback order.
- **NOT NULL is a conditional end state, not a date.** If some rows cannot be given a correct currency, the column stays nullable and the requirement is reported as not yet met. It is never closed by filling in `USD`.
- **Nothing is ready to run.** The gates in section 3 hold adoption until answered.

Status: **Design Selected / Implementation Unverified**. Support is Requirements-Reviewed only. Nothing was executed, and no duration, lock or data measurement exists.

| Item | Value |
| --- | --- |
| Mode | A: isolated workers relayed by the main session; each persona continued across phases |
| Personas | Larrynator, Curlytron, Moebot. None missing. Shempomatic not used (two proposals were given) |
| Model families | Not disclosed to the orchestrator; assume shared, so agreement is not independent corroboration |
| Isolation | Set by packet instructions; the orchestrator could not verify enforcement |
| Artifact | `task.md` as supplied; anchors are `task.md:<line>` |
| Breadth, stage | Focused; adoption |
| Phases | 1A, 1B, adjudication and lock, 2, synthesis. Iteration 3 not triggered: not a code or security review or three-round request, and the one P0 (F-01) belongs to the rejected proposal |

### The amended plan

| Step | Action | Do not proceed until |
| --- | --- | --- |
| S0 | Settle the business rules, writer inventory and Finance commitment | G1 to G4 answered |
| S1 | Rehearse every step on a production-sized copy with both replicas | G5, G6, G9, G10 pass |
| S2 | Add `currency CHAR(3)` nullable, **no default**, with a short lock-wait limit and retry if the engine has one | S0 and S1 done |
| S3 | Deploy code that sets the column, tolerates NULL on read, and mirrors currency into `metadata`. Change the batch job | New version fully rolled out; batch change seen in a run |
| S4 | Backfill only rows still NULL, in idempotent, resumable batches that pause on replica lag | Rolling deploy finished |
| S5 | Reconcile by order ID; then tell Finance to switch | G7 passes |
| S6 | Add NOT NULL last, using the method proven in rehearsal | G8 passes; otherwise defer with a named owner and review date |

Details that matter:

- **Where currency comes from (S3).** The only recorded source in the facts is the pilot's `metadata` key. Trace both code paths first. If currency originates only in that key, one parsing function at the write boundary is the authority. Otherwise the writer sets the column from the order's own currency, and `metadata` parsing serves only historical and legacy-writer rows.
- **Mirroring (S3).** Write what each existing reader of the key expects. A single new spelling can blind old instances or other readers. The column is authoritative. Remove the mirror once the column is accepted and no reader or rollback path needs the key.
- **Old instances.** Their rows stay NULL until the backfill after S3 picks them up. That works only where a currency can be derived.
- **Batch job.** If its owner and Finance show its orders have one known currency, an explicit value in its own SQL is enough. This is not a schema default and is not assumed to be USD.
- **Database trigger: fallback only.** Use it only if the batch owner cannot change in time and the job's inserts carry the needed input. It leaves unknowns NULL, passes explicit values through, counts per writer the inserts that arrived without a value, and is removed when that count stays at zero. Without the count, the trigger hides which writers are still broken.
- **Rollback.** Reverse order. Remove NOT NULL first, then revert writer code, withdraw Finance's release signal, and **leave the column in place**. After NOT NULL, only application versions that write the column are safe rollback targets.

**Main trade-off:** this takes longer than A, depends on another team, carries a temporary duplicate write, and may end without NOT NULL for a while. In return it avoids silently wrong financial data.

## 2. Prioritized action plan

Personas' agreement: all three recommended an amended B and rejecting A. None was asked about this final wording, so no row is marked consensus.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 (A) / 1A | Blanket `USD` mislabels pilot orders | Reject A; no default anywhere | G6; statement observed, harm inferred | High; all three raised |
| F-02, F-12, F-16 / P1 / 1A-1B | Writers without currency; other team's job | Writer inventory, batch change, constraint last | G2, G3, G8; Proposed | High gap; batch unknown |
| F-06, F-17 / P1 / 1A-1B | Undefined or underivable currency values | Census, written rule, named resolver | G1, G4, G6; Proposed | High no rule; data unknown |
| F-20 / P1 / 2 | Code fallback to `USD` passes NULL checks | Missing or conflicting input yields NULL or error | G6; Proposed | Medium; Larrynator raised |
| F-05, F-13 / P1 / 1A | Finance and application read NULLs | Finance release signal; NULL-tolerant reads | G1, G6, G7; Proposed | High; timing observed |
| F-03, F-09, F-19 / P1 / 1A-1B | Unmeasured locking, lag, storage, side effects | Rehearse; lag-based pause; cancel path | G5; Proposed | Unknown magnitude |
| F-10, F-11 / P1 / 1A | Rollback breaks application or loses data | Reverse order; keep column; mirror currency | G9; Proposed | High; data loss conditional |
| F-07, F-21, F-22 / P1 / 1A-2 | Several currency authorities; mirror and trigger hazards | One rule; reader inventory; per-writer counts | G2, G6; Proposed | Medium |
| F-04 / P1 / 1A | A's window nearly exhausts error budget | Avoid window; recheck if a step blocks | G5; arithmetic observed | High sum; accounting unknown |

## 3. Decision gates and first strike

**First strike:** get the nightly batch job's insert SQL and ask its owner where those orders' currency comes from (F-16). It is cheap, and it decides whether NOT NULL is achievable, whether a trigger is needed at all, and how long the rollout depends on that team.

**No persona reviewed these gates as written.** The orchestrator consolidated them from persona suggestions. All are **Proposed, not executed**. At this stage each one blocks. Thresholds marked "open" need a named decision-maker.

| Gate | Decision held | Method and acceptance | If it fails |
| --- | --- | --- | --- |
| G1 Business rules | Start (S2) | Written answers, listed below | No column added |
| G2 Inventory | S2 | Static review, listed below | Unknown writers or readers remain |
| G3 Batch job | S2, S6 | SQL read; owner commits change and date; one observed run writes correct currency | No NOT NULL |
| G4 Data census | S4 | Counts listed below; every category has a rule | No backfill |
| G5 Rehearsal | S2, S4, S6 | Matrix below | Change method or plan a window |
| G6 Behaviour | S3, S4 | Matrix below | Fix before deploy |
| G7 Reconciliation | Finance switch | Every order ID classified | Finance keeps current source |
| G8 Constraint go/no-go | S6 | All conditions below | Defer NOT NULL |
| G9 Rollback | S2 | Cases below, on the copy | Stage not started |
| G10 Operations | S2 | Named operator; numeric stop rules; lag, error and NULL-count monitoring in place | Stage not started |

**G1 questions** (F-05, F-08, F-16, F-17, F-18, F-04):
- Is every non-pilot order really USD, and how is a non-pilot order positively identified?
- For rows with no derivable currency: who resolves them, and is it better to defer NOT NULL or to reject such orders?
- Will Finance keep its current source until a release signal? "Read as soon as the column exists" must be renegotiated before the column exists.
- Can an order's currency change after creation?
- Does announced maintenance count against the 99.9% target?

**G2 inventory** (F-02, F-07, F-10, F-13, F-21, F-23): every writer of `orders`, including scripts and repair tools; every reader of the column and of the `metadata` key; where each code path gets currency; whether key presence marks an order as pilot; which application versions are allowed rollback targets; update triggers and change feeds.

**G4 census** (F-06, F-17): counts per spelling, both present and agreeing, both disagreeing, invalid code, unparseable JSON, no key. Compare pilot orders with a record independent of `metadata` if one exists. If none exists, a pilot order with a missing key cannot be told from USD; Finance must accept or resolve that residual explicitly.

**G5 rehearsal matrix** (F-03, F-04, F-09, F-15, F-19). Operations: O1 add column, O2 full backfill, O3 add NOT NULL, O4 remove NOT NULL. Conditions: C1 concurrent writes at production peak, C2 the same plus a long-running transaction on `orders`. Cells are O×C: O1C1, O1C2, O2C1, O2C2, O3C1, O3C2, O4C1, O4C2 (8 cells). If the trigger fallback is used, add O5 create and drop trigger (O5C1, O5C2; 10 cells). Three trials per cell (assumed, provisional). Record duration, lock mode, longest write block in seconds, peak lag in seconds on both replicas, storage and log growth, and side effects on existing triggers and feeds.

| Cells | Pass in all three trials |
| --- | --- |
| Every C1 cell | Lag stays under 30 s; write block within limit T (open); writes succeed afterwards |
| O1C2, O3C2, O4C2, O5C2 | Operation completes or gives up at the lock-wait limit (open); queued writes blocked no longer than T |
| O2C2 | Backfill pauses or retries; no live value overwritten; lag under 30 s |

Disk headroom must cover measured growth (margin open). A rehearsal does not bound production lock waits, so keep the lock-wait limit, abort threshold and a tested cancel in production. If any step blocks beyond T, decide its method against the remaining budget: 43.2 − 12 = about 31.2 minutes if maintenance counts, assuming a 30-day month.

**G6 behaviour matrix** (F-01, F-06, F-14, F-20). Inputs: I1 spelling one only, I2 spelling two only, I3 both agree, I4 both disagree, I5 invalid value, I6 pilot with no key, I7 non-pilot with no key, I8 unparseable JSON. Sites: W new writer, K backfill, J batch job. Cells are I×site (24); add site T for a trigger (32). One run per cell (deterministic logic).

| Inputs | Expected at every site |
| --- | --- |
| I1, I2, I3 | The recorded currency |
| I4, I5, I6, I8 | NULL or an explicit error, never `USD` |
| I7 | `USD` only if G1 confirms the rule and non-pilot identification; otherwise NULL |

If a site does not read `metadata` (the writer or batch job may supply currency directly), replace its cells with that source's cases, including "source missing → NULL or error".

Further cases: H1 backfill leaves an existing non-NULL value unchanged; H2 rerun changes nothing; H3 new application reads a NULL row without failing; H4 every old reader of the key still works on a mirrored row; H5 if currency can change, an update keeps column and `metadata` in agreement. Success control: a valid order from every writer is accepted with the correct value, so disabling inserts cannot pass.

**G7 reconciliation** (F-05, F-06). Take the set of order IDs at a stated cutoff, plus inserts since. Classify each as writer-supplied, derived from key, assigned by the confirmed non-pilot rule, or unresolved and listed. Accept only if none is unaccounted for, pilot rows match the independent record where it exists, and Finance receives the unresolved count and IDs. Counts alone are not enough, and checking the backfill only against `metadata` is checking it against its own input.

**G8 constraint** (F-02, F-10, F-11, F-12, F-17, F-22). All of: complete writer inventory; at least one batch run observed after its change; every permitted rollback version writes the column; zero NULLs, checked by a method measured in G5; G7 passed with no unresolved rows; NOT NULL removal tested; if a trigger exists, per-writer counts show which writers still depend on it. A failed condition means defer, with owner and review date, and report "required column not yet met".

**G9 rollback cases** (F-10, F-11): R1 revert writer before NOT NULL; R2 remove NOT NULL then revert writer; R3 stop a partial backfill and resume; R4 withdraw Finance's release. Each passes if inserts succeed, no recorded currency is lost, the old application runs with the column present, and rows left NULL are found and refilled.

**Later hardening** (non-blocking): remove the `metadata` mirror and any trigger once their removal conditions hold. Both are temporary obligations with no owner yet.

## 4. Evidence, mechanisms and adjudications

**Wrong values (F-01).** `task.md:18` defaults every existing row, and any insert that omits the column, to `USD`. `task.md:11` says about 3% are another currency. If that share applies to stored rows, it is about 12 million of 400 million (assumption; the pilot may be recent). A has no backfill (`task.md:21`), and `task.md:13` puts Finance on the column immediately. Dropping the column does not retract reports already produced.

**Incomplete values (F-02, F-17).** Old instances (`task.md:10`) and the batch job (`task.md:12`) can leave NULLs after the backfill has passed. Under ordinary NOT NULL semantics (assumed), the constraint then fails, or later inserts that omit the value are rejected, for the batch job possibly hours afterwards. A lock timeout protects the constraint statement, not those later inserts.

**Proposal assessments.**

| Alternative | First Principles | SRP | DRY | Ruling |
| --- | --- | --- | --- | --- |
| Database trigger deriving currency | Contains omissions; cannot create unrecorded information | Database silently takes over another team's writes | One rule only if other copies go | Rejected as default; conditional fallback |
| Backfill into a differently named column | Need is only that Finance distrust incomplete data | Report readiness is not the schema's job | Two names, second mixed-version cut-over | Rejected; its proposer withdrew it |
| Keep mirroring into `metadata` | Recovers, does not prevent | One write path sets both; column authoritative | Deliberate temporary redundancy | Revised: time-limited, reader-compatible |

**Challenges from 1B, with outcomes.**

| Challenge | Outcome |
| --- | --- |
| A trigger cannot derive from an insert carrying no currency | Accepted |
| Parsing `metadata` for live orders makes it the permanent truth | Accepted, then qualified in phase 2: trace the origin first |
| Upgrading all writers hangs the schedule on another team | Accepted; a trigger removes this only if the input exists |
| Quarantined NULL rows cannot coexist with NOT NULL | Accepted; became F-17 |
| One clean night of zero NULLs shows neither correctness nor rare writers | Accepted; inventory and reconciliation added |
| Pilot orders may be unidentifiable without the key | Revised: unknown, not impossible |
| Reconciling against `metadata` checks the backfill against itself | Accepted |
| One rehearsal does not bound production lock waits | Accepted |
| "Gate Finance" or "use a view" has no mechanism | Accepted; needs a Finance commitment |
| A shared function cannot reach old instances or other SQL | Accepted |
| Staging adds no synchronization, and its exit is assured | Accepted as too strong |
| Mirroring is a full rollback | Revised: recovery copy only |

**Challenges raised after the lock (phase 2).**

| Point | Ruling |
| --- | --- |
| Treat NOT NULL as conditional | Accepted |
| Constraint with a writer or rollback target still omitting the value is the fatal step | Accepted |
| Release Finance on reconciled data, separately from NOT NULL | Accepted |
| "Unknowns stay NULL" holds only before the constraint | Accepted |
| Rerunning backfill after deploy covers old-instance rows without a trigger | Revised: only where currency is derivable |
| An explicit batch value closes F-16 if one currency is known | Accepted |
| The writer may have no source but `metadata` | Accepted as an open check |
| Single-spelling mirroring can break readers (F-21, F-23) | Accepted; mirroring amended |
| A trigger masks which writers are broken (F-22) | Accepted; per-writer counts required |
| Settle the unobtainable-currency rule before adding the column | Accepted; in G1 |

## 5. Finding dispositions and coverage

"Action planned" means recommended, not done. All support is Requirements-Reviewed.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Default `USD` mislabels non-USD rows | Observed/Inferred | High | If A runs | P0 (A) | Revised; Action planned |
| F-01a | F-01 | 1B | Batch may insert non-USD orders under default | Assumed | Low | Unknown | P1 | Accepted; Unresolved |
| F-02 | - | 1A | Omitting writers leave NULLs or get rejected | Observed/Inferred | High | Old likely; batch unknown | P1 | Revised; Action planned |
| F-03 | - | 1A | DDL may rewrite, block or queue writes | Inferred/Assumed | Medium | Unknown | P1 | Revised; Action planned |
| F-04 | - | 1A | Window consumes nearly all error budget | Observed/Assumed | High sum, Low counting | Unknown | P1 | Accepted; Action planned |
| F-05 | - | 1A | Finance reads NULL or partial data | Inferred | High | Unless gated | P1 | Accepted; Action planned |
| F-06 | - | 1A | Backfill derivation rules undefined | Observed/Assumed | High no rule; Medium bad data | Unknown | P1 | Revised; Action planned |
| F-07 | - | 1A | No single currency authority; drift | Inferred | Medium | Unknown | P1 | Revised; Action planned |
| F-08 | - | 1A | Non-pilot equals USD is unconfirmed | Assumed | Medium | Unknown | P1 | Accepted; Unresolved |
| F-09 | - | 1A | Replica lag above 30 s; stale reads | Inferred | Medium | Unknown | P1 | Accepted; Action planned |
| F-10 | - | 1A | Column drop breaks app; may lose currency | Inferred | High break; Medium loss | On rollback | P1 | Revised; Action planned |
| F-11 | - | 1A | Stage reverts are order-dependent | Inferred | High | On rollback | P1 | Accepted; Action planned |
| F-12 | - | 1A | Batch change has no owner or date | Observed | High | Reachable | P1 | Accepted; Unresolved |
| F-13 | - | 1A | Application must tolerate NULL, maybe indefinitely | Inferred | Medium | Depends on code | P1 (was P2) | Revised; Action planned |
| F-14 | - | 1A | Backfill overwrites live values; column goes stale | Inferred | Medium | Unknown | P2 | Accepted; Action planned |
| F-15 | - | 1A | No rehearsal, thresholds, operator or reconciliation | Observed/Inferred | High | Not applicable | P1 | Accepted; Action planned |
| F-16 | F-02 | 1B | Batch may have no currency information | Assumed | Medium | Unknown | P1 | Accepted; Unresolved |
| F-17 | F-06 | 1B | Underivable rows conflict with NOT NULL | Inferred | High no rule | Unknown | P1 | Revised; Unresolved |
| F-18 | F-14 | 1B | Insert-only derivation misses later updates | Assumed | Low | Unknown | P2 | Accepted; Unresolved |
| F-19 | - | 1B | Backfill grows storage, fires triggers and feeds | Assumed | Low | Unknown | P1 | Accepted; Action planned |
| F-20 | F-01 | 2 | Code fallback to `USD` passes NULL gate | Assumed | Medium | Unknown | P1 | Accepted; Action planned |
| F-21 | F-07 | 2 | Single-spelling mirror missed by readers | Inferred | Medium | Unknown | P1 | Accepted; Action planned |
| F-22 | F-07 | 2 | Trigger filling hides broken writers | Inferred | High if used | Only with trigger | P1 | Accepted; Action planned |
| F-23 | F-21 | 2 | Mirroring changes behaviour of metadata readers | Assumed | Low | Unknown | P2 | Accepted; Action planned |

**Coverage.** Inspected: the whole of `task.md`. Not inspected, because not supplied: application code, the batch SQL, the schema, any data, engine documentation. Checks executed: none. This is a focused review, not an exhaustive one.

## 6. Unresolved disagreements and remaining blind spots

No persona disagreed with the adjudications after phase 2. That was asked about the rulings before synthesis, not about this report.

Material unknowns, beyond the gate questions:

- **Engine and version.** Every statement about DDL cost, lock limits and triggers depends on them.
- **Whether NOT NULL is achievable at all.** It depends on F-16 and F-17.
- **Pilot orders with a missing or wrong key.** Without an independent record, no check here can find them.
- **Shared model family** may have given all three personas the same blind spot.
