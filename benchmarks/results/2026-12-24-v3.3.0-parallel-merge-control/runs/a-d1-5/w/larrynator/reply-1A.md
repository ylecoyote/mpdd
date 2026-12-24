# Larrynator: Phase 1A (independent analysis)

Basis: Requirements-Reviewed, static only. Nothing executed. Priorities are suggestions.

## Invariant and principle check (both proposals)

- Invariant: (I1) every row's `currency` equals the order's actual currency; (I2) NOT NULL is enforced only once every writer supplies a value; (I3) no consumer treats the column as authoritative before I1 holds.
- First Principles: a database default cannot know an order's currency, so a `'USD'` default turns "unknown" into a false fact.
- SRP: the writer creating the order owns the value. The database only enforces that it is present.
- DRY: the metadata interpretation (two key spellings, task.md:11) should be one shared mapping used by backfill, dual-write and reconciliation, not re-coded in each.

## Direction

**Take B, amended. Do not run A as written.** B as written is also unsafe to run: it misses a writer (task.md:12) and exposes an incomplete column to Finance (task.md:13). The tradeoff is about two weeks or more, coordination with two other teams, and a longer mixed state.

Amended order:
1. Inventory every writer and reader of `orders`. Census the metadata keys and values. Name the engine and version. Rehearse on a production-sized copy.
2. Agree with Finance that they read nothing from `currency` until step 6.
3. Add the column nullable with **no default**, using a form shown on that engine not to block writes beyond a stated bound, with a lock timeout.
4. Deploy all writers, including the batch job. Continue until no new NULL rows appear after the rollout and at least one full nightly batch.
5. Backfill only `WHERE currency IS NULL`, idempotent, throttled on replica lag well below 30 s. Unresolved or conflicting rows are listed, never defaulted.
6. Reconcile per order ID, then release the column to Finance.
7. Add NOT NULL by a method measured as acceptable on the copy.

## Expanded findings

**L-1 (P0, confidence High). A records pilot orders as USD.**
- Anchor (Observed): task.md:18 `DEFAULT 'USD'`; task.md:11 about 3% of orders are not USD and only `metadata` says so; task.md:13 Finance reads at once.
- Violation: I1 and I3. A has no step that reads `metadata`.
- Failure state: about 3% of orders (about 12 million if the share applies to all 400M rows, Assumed) read as a valid `USD`. A NULL check cannot detect them. The default also keeps applying afterwards: old app instances during the rollout (task.md:10) and the batch job (task.md:12, unless it is changed) keep writing `USD` for orders that may not be.
- Change: no default; backfill from evidence.

**L-2 (P0, confidence High on the gap, Medium on the consequence). B's NOT NULL step does not account for all writers.**
- Anchor: task.md:12 another team's batch job inserts with its own SQL; task.md:23 "Deploy code that writes it" covers the application only (Inferred); task.md:10 old and new versions overlap.
- Violation: I2.
- Failure state: the batch job keeps inserting NULL. Either adding NOT NULL fails, or it succeeds (for example, if it lands between batch runs) and the next nightly run's inserts are rejected. Rows inserted as NULL after the backfill pass also remain unfilled. Whether the job writes pilot-currency orders is Unknown.
- Change: the batch owner's change is a named prerequisite; the constraint is gated on measured zero new NULLs across a full batch cycle.

**L-3 (P0, confidence Medium). Finance reads a partial column under B.**
- Anchor (Observed): task.md:13 reads start "as soon as the column exists"; task.md:23 column is nullable and filled over about two weeks.
- Violation: I3.
- Failure state: reports group or sum by a column that is mostly NULL for days. Treating NULL as USD reproduces L-1. The effect on reports depends on Finance's queries (Unknown).
- Change: get Finance's commitment to defer reading. If the read is automatic and cannot be deferred, backfill into a differently named column or other staging location and expose `currency` only when complete. Feasibility of that is Unknown.

## Other material findings (compact)

- **L-4 (P0/P1, High on arithmetic). A's window nearly exhausts the error budget.** 43 − 12 = 31 min remaining (task.md:9) against a 30-minute window (task.md:15): about 1 minute of margin. Duration is unmeasured (task.md:25) and the rollback adds more time. Whether announced maintenance counts against the target is not stated. Basis Observed/Inferred.
- **L-5 (P1). Backfill has no decision rule.** Two spellings (task.md:11), and nothing says what a missing key, both keys disagreeing, a malformed value or a non-ISO string means. "No key means USD" is an assumption. `metadata` is the only recorded source, so lost or never-recorded pilot currencies cannot be found from it; an independent pilot order list is needed if one exists (Unknown).
- **L-6 (P1). Neither rollback is sound.** A: dropping the column (task.md:21) while the new app reads or writes it breaks requests, and discards any currency held only there. The drop's locking is unknown. B: "reverting that stage" (task.md:23) is not independent. Reverting writers after NOT NULL makes their inserts fail unless the constraint is dropped first; reverting writers during backfill reopens NULLs. Define reverse-order rollback and keep writing `metadata` until acceptance.
- **L-7 (P1). The NOT NULL step's lock and scan cost is unknown** for a 400M-row table taking continuous writes (task.md:7). "Staged" does not by itself make it non-blocking.
- **L-8 (P1). Replica lag.** Backfill updates every existing row. Over 7 days that averages about 660 rows/s (400e6 / 604800 s; assumes a constant rate with no pauses). Sustainable rate is unmeasured; throttle and stop on lag (task.md:8). A's statement could also delay replication past 30 s (Unknown).
- **L-9 (P1, Low). Adding the column may itself break the batch SQL** (for example an INSERT without a column list) or `SELECT *` consumers. Unknown until the SQL is read.
- **L-10 (P1). Even a nullable add can queue writes** while waiting for a schema lock on some engines (Assumed, engine not stated). It needs a rehearsal and a timeout.

## Decision gates before proceeding

- G1 engine/version plus rehearsal on a copy: duration, blocked-write time and replica lag for add, backfill, constraint and each rollback, against a team-set ceiling (L-4, L-7, L-8, L-10).
- G2 writer/reader inventory including the batch SQL; batch owner committed (L-2, L-9).
- G3 Finance agrees the read start condition (L-3).
- G4 metadata census and written mapping rule, approved by someone who owns currency correctness (L-1, L-5).
- G5 before NOT NULL and Finance release: zero NULLs, zero new NULL inserts over a full batch cycle, per-order-ID match against the mapping, zero unresolved rows.
- G6 rollback order rehearsed (L-6).
