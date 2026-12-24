# Moebot: Phase 1A (independent)

Hybrid anchoring. Nothing was executed. Priorities are suggestions.

**Direction:** take B's staged shape, not B as written, and do not take A.

## Expanded findings

### m1. A's `DEFAULT 'USD'` records wrong currency for pilot orders
Observed (statement and facts). Consequence Inferred. Confidence High. Reachability: high if A runs as written. Suggest P0 against A.

- **Anchor:** task.md:11, 13, 18, 21.
- **Failure:** the statement gives existing rows `USD`. About 3% (about 12M, if the share applies to stored rows) came from another currency. A has no step that reads `metadata`.
- **Also after the DDL:** old instances, the batch job, and any insert that omits the column keep receiving `USD`. New code does not fix old rows.
- **Blast radius:** Finance reads plausible but false values immediately. No NULL or error flags them. A rollback cannot recall reports already produced.

### m2. Writers that omit `currency` break, or are mislabelled, once it is required
Observed (writers exist). Failure Inferred. Confidence High that the dependency exists, Medium on the exact behaviour. Reachability: Unknown until the batch SQL is read. Suggest P1.

- **Anchor:** task.md:10, 12, 23.
- **Failure:** B deploys application code but names no change to the other team's batch job. A NOT NULL column with no default would be expected to reject its inserts, typically at night. Old application instances during a rollout, or after a revert, have the same problem.
- **Trap:** adding a default to stop the errors brings back m1.
- **Needed:** an inventory of all insert paths, the batch owner's committed change, and evidence over at least one full batch cycle that no new row is NULL, all before the constraint.

### m3. A's window nearly exhausts the error budget, and its duration is unknown
Arithmetic Observed; overrun risk Inferred. Confidence High on arithmetic, Low on duration. Reachability: Unknown. Suggest P1.

- **Anchor:** task.md:7, 9, 15, 25.
- **Arithmetic:** about 43.2 minus 12 leaves about 31.2 minutes. A 30-minute window leaves about 1.2 minutes, if announced maintenance counts against the target (not stated).
- **Failure:** nobody knows whether the statement takes seconds or hours, or what it locks. If it overruns, the operator must choose between waiting and cancelling, and cancel or rollback time is also unknown.
- **Blast radius:** SLO breach, a write outage on `orders`, and no budget left for another incident this month.

## Compact findings

| Alias | Finding | Basis | Conf. | Reachability |
|---|---|---|---|---|
| m4 | B exposes the column before it is filled, and Finance reads it at once (task.md:13, 23). Reports would see NULLs or a mix. Finance needs a gate or a view until the backfill is reconciled. | Inferred | High | High unless gated |
| m5 | The backfill source is incomplete as specified: two key spellings (task.md:11), and no rule for rows with neither key, both keys that disagree, invalid or non-ISO values, or bad JSON. "Missing means USD" must be an explicit, checked business rule, and a pilot row with a missing value must not fall through to it. | Observed (spellings); rest Assumed possible | High | Unknown |
| m6 | The two spellings come from two code paths. The new writer must cover both paths, or one keeps producing NULL or wrong rows. | Inferred | Medium | Unknown |
| m7 | Rows written by old instances after a backfill batch has passed stay NULL. Start the final sweep only after all writers are upgraded, and make the backfill idempotent and resumable. | Inferred | High | Likely (task.md:10, 12) |
| m8 | Backfilling 400M rows can push replica lag past 30s (task.md:8) and load the primary. B states no batch size, throttle, pause rule or abort threshold. If reads go to replicas, they are also stale. | Inferred | Medium | Unknown |
| m9 | The DDL in A, and both the column add and NOT NULL step in B, may lock or rewrite the table, or stall replicas. "Nullable" and "staged" do not prove either step is cheap on an unstated engine. Waiting for a lock behind a long transaction may also queue writes. | Assumed (engine unstated) | Medium | Unknown |
| m10 | A's rollback is unsafe. Dropping the column after the new application deploys breaks code that reads or writes it, unless the application is reverted first. It also discards currencies captured since release, and the drop itself has unknown cost (task.md:21). | Inferred | High | On any rollback |
| m11 | B's "revert that stage" hides ordering dependencies. Reverting writer code while NOT NULL remains breaks inserts. The constraint must come off first. Reverting a backfill is undefined (task.md:23). | Inferred | High | On rollback |
| m12 | Nothing has been rehearsed on a copy (task.md:25). There are no go/no-go thresholds, monitoring, named operator, or reconciliation check (row counts and per-currency counts against `metadata`, by row identity). | Observed (no test); rest Inferred | High | n/a |
| m13 | A writes `USD` for new pilot orders from old instances during the 20-minute overlap and permanently from the batch job if it ever carries non-USD orders. Whether it does is not stated. | Assumed | Low | Unknown |
| m14 | Neither proposal says which record is authoritative for currency going forward. If `metadata` and the column are both written, they can drift. One write-path owner should set the column, with `metadata` used only for historical backfill. | Inferred | Medium | Unknown |

## Recommended modified B
1. Rehearse on a full-size copy with replicas: measure duration, locks and lag for each step.
2. Settle the currency derivation rules with Finance, and list every writer.
3. Add the nullable column with no `USD` default. Keep Finance off it.
4. Upgrade all writers, including the batch job.
5. Backfill throttled on replica lag, then sweep and reconcile. Quarantine ambiguous rows instead of defaulting them.
6. Release to Finance, then enforce NOT NULL by a method proven in rehearsal.
