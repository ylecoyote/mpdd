# Moebot 1A: independent analysis (requirements and static review; nothing executed)

Support for all findings: Requirements-Reviewed. Engine behaviour is treated as unknown.

## Expanded findings

### MB-1: A stores pilot orders as USD, silently (Observed design / Inferred impact; High; reachable; suggest P0)
- **Anchor:** `task.md:11` (about 3% are non-USD, recorded only in `metadata`), `:18` (`NOT NULL DEFAULT 'USD'`), `:21` (no backfill step), `:13` (Finance reads at once).
- **Failure:** A never reads `metadata`, so every existing pilot row is reported as USD. If 3% holds historically, that is on the order of 12M of 400M rows (nominal bound; the pilot's historical share is not stated). The default keeps doing it for any writer that omits the column: old app instances during the rollout (`:10`) and the nightly job (`:12`), if either inserts pilot orders (Assumed).
- **Blast radius:** wrong Finance figures with no error, NULL or alarm. After the default is applied, a defaulted `USD` cannot be told from a real one in the column alone. NOT NULL here proves presence, not correctness.

### MB-2: A's window does not fit what is known (Observed arithmetic / duration Assumed unknown; High on the gap; suggest P0 for A as written)
- **Anchor:** `:9` (43 min budget, 12 used, about 31 left), `:15` (30-min window), `:10` (about 20 min of rolling deploy), `:18`, `:25` (no duration or lock measurement), `:7` (400M rows, writes at all hours).
- **Failure:** if announced maintenance counts against the SLO (not stated) and the window is real downtime, the plan spends about 30 of the remaining 31 minutes, leaving about 1 minute for an overrun or any later incident that month. If the deploy also sits inside the window, the 20-minute rollout leaves about 10 minutes for the DDL and verification. If the DDL is followed by deploy (`:21`), old code runs against the new schema throughout.
- **Also:** "window" does not say writers are stopped, including the other team's job. Whether the statement rewrites the table, blocks writes, can be cancelled cleanly, or stalls replicas past 30 s (`:8`) is unknown. A may turn out to be quick, but nothing supplied shows it. Measurement can rescue the duration, not MB-1.

### MB-3: B as written has no plan for the nightly writer (Observed omission; failure Inferred, High if the job does not supply the column; suggest P0 before the NOT NULL stage)
- **Anchor:** `:12` (another team's job, own SQL), `:23` ("Deploy code that writes it", then add NOT NULL), `:10`.
- **Failure:** deploying the application does not change the job. Its rows arrive NULL during and after backfill. Then either the NOT NULL step fails, or it succeeds (if run between job runs) and the next nightly run is rejected, likely at night and owned by someone else. Old app instances, or a rollback of the app, create the same NULLs behind the backfill cursor.
- **Blast radius:** lost or delayed order inserts for that job; failed constraint step. B needs: job owner sign-off, a changed job observed in production for at least one full run (proposed: 3), and a NULL sweep after the last old instance is gone.

## Compact findings

| Alias | Finding | Basis | Conf. | Reachability | Priority |
|---|---|---|---|---|---|
| m-1 | Finance reads the column "as soon as" it exists (`:13`). Under B it is NULL or partial for days; filters and group-bys quietly drop or misbucket rows. Finance must be held off until reconciliation passes (a named owner's agreement, not an announcement). | Observed/Inferred | High | Reachable | P0 |
| m-2 | Backfill rule is undefined (`:11`, `:23`): two key spellings, both present and disagreeing, neither present on a pilot order, malformed or lowercase codes, a third unknown spelling. "No key = USD" is only safe if pilot membership is known from a source independent of `metadata`. Ambiguous rows go to an exception list, never to a default. | Inferred | High | Unknown frequency | P0 |
| m-3 | A's rollback (drop column, `:21`) fails live code that reads/writes it unless code is reverted first (20 min mixed, `:10`), destroys any currency held only in the column, and the drop's own cost on 400M rows is unmeasured. | Observed/Inferred | High | On any rollback | P1 |
| m-4 | B's "revert that stage" (`:23`) is not defined: reverting writers reopens NULLs; after the backfill or Finance adoption, dropping the column is not a safe revert. Define per stage; default is leave the column, revert code or constraint. | Inferred | High | On any rollback | P1 |
| m-5 | Backfill hazards: replica lag over 30 s (`:8`), lock contention with live writes, no resume point, overwriting newer values. Needs small keyed batches, `WHERE currency IS NULL`, lag-based pause, checkpoint, kill switch, named on-call. | Inferred | High | Likely if unthrottled | P1 |
| m-6 | "About two weeks" is unsupported. 400M rows over 14 continuous days needs about 330 rows/s average (660 rows/s over 7); achievable rate under the lag limit is unmeasured. | Observed arithmetic / Assumed capacity | Medium | Unknown | P1 |
| m-7 | Adding the column or constraint may wait on long transactions and queue writes behind it, or the constraint may scan/lock the table. Unknown for this engine; each DDL needs a measured duration, a lock-wait timeout if supported, and an abort criterion. Applies to B too. | Assumed | Medium | Unknown | P1 |
| m-8 | The nightly job or other consumers may break merely because a column appears (insert without column list, `SELECT *`, exports). Inspect their SQL before either proposal. | Assumed | Low | Unknown | P1 |
| m-9 | Rewrite or mass update may need disk, log and replica headroom not stated anywhere. | Assumed | Low | Unknown | P2 |

## Position: a changed B. Reject A as written.

Order:
1. Settle prerequisites (below). Finance is told the column is not yet authoritative, or gets no access to it.
2. Add nullable column with **no default**.
3. Deploy writers: app and the nightly job. Keep writing `metadata` temporarily so an app rollback loses nothing.
4. After old instances are drained, backfill NULL rows in throttled batches.
5. Reconcile by order identity; resolve every exception. Only then release to Finance.
6. Add NOT NULL last, after zero new NULLs across an agreed observation period that includes several nightly runs.

Principle check: the invariant is "every order's recorded currency is its true currency". A default only satisfies the schema. The rule for deriving currency (both spellings) should live in one place with shared test cases; the job is a second writer, so its owner must use the same rule. The temporary `metadata` plus column duplication needs an owner and a removal condition (rollback to pre-column code no longer needed and no `metadata` currency readers left).

## Must be known or checked first

1. Engine and version; measured duration, locks, cancel behaviour and replica lag for add-column, batch update and NOT NULL, on a production-sized copy with concurrent writes. Pass: proposed: no write stall beyond an agreed limit (to be set) and replica lag below 30 s throughout.
2. Pilot cohort: authoritative source, history length, counts per key spelling, conflicts, missing values, currencies used. Pass: every pilot order gets exactly one justified currency or appears on a named exception list; no unexplained identity.
3. Is every non-pilot order really USD?
4. Nightly job: its SQL, whether it inserts pilot orders, schedule, owner, delivery date for the change.
5. All other writers and readers of `orders`.
6. Finance: agreement on when the column becomes usable and how NULLs are treated before then.
7. Does planned maintenance count against the 99.9% target? Is any window needed for B at all (depends on item 1)?
8. Per-stage rollback, abort thresholds, and an on-call owner for the backfill.
