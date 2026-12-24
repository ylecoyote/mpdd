# Larrynator, Iteration 1A (focused review, Hybrid anchoring, requirements and static review)

Anchors are to `task.md`. Nothing was executed. Engine and version are unknown (task.md:8), so every lock, duration and replication claim is left Unknown.

**Target invariant:** every row of `orders` holds its true currency, is non-null, and Finance reads it only once that is true. This must hold across every writer: old app, new app and the batch job.

## Recommendation
Take **B, amended**. Do not run A as written. A breaks the invariant by construction, and more testing would not change that. B can satisfy it, but not as written.
- A's real advantage is that its default keeps the batch job and old app instances inserting successfully. It does so by writing a value that may be false.
- B's cost is about two weeks of transitional state that needs explicit gates.

## Expanded findings

### larrynator-1: A records pilot orders as USD
- **Chain:** task.md:18 (`NOT NULL DEFAULT 'USD'`) + task.md:11, 13 -> "stored currency equals true currency" -> about 12M existing rows (3% of 400M, if the 3% applies to stored rows) read `USD`, and Finance consumes them at once. A contains no backfill step.
- The default also stays in place. Old instances in the roughly 20-minute rolling overlap (task.md:10, 21), and the batch job (task.md:12), omit the column and get `USD`.
  - Old-instance pilot orders are then mislabelled.
  - Batch pilot orders are too, if the batch inserts any (Unknown).
- A wrong `USD` cannot be told apart from a real one in the column. Repair depends on `metadata`.
- **Basis:** Observed (SQL and facts). Inferred: existing rows receive the default (standard SQL semantics). **Confidence:** High. **Reachability:** reachable. **Priority:** P0 against A.
- **Remediation:** no constant default on this column. Derive values per row before anyone treats the column as authoritative.

### larrynator-2: B adds NOT NULL without bringing every writer across, and its rollback order is wrong
- **Chain:** task.md:23 ("Deploy code that writes it ... Then add the NOT NULL constraint") + task.md:12 -> "constraint enabled only if every writer supplies the value" -> the batch job's own SQL cannot name a column that does not yet exist, and B includes no step to change it.
- On the first nightly run after enforcement, its inserts are rejected. An engine with lax NOT NULL handling might instead store an implicit value. Both outcomes are wrong.
- **Rollback:** task.md:23 says to roll back any stage "by reverting that stage". Stages are not independent.
  - Reverting the write code while NOT NULL is in force makes the old app's inserts fail.
  - Dropping the column while new code still references it breaks that code.
  - Rollback must run in reverse order: constraint, then backfill (leave the data in place), then code, then column.
- **Basis:** Observed (plan text and facts). Inferred (failure on omitted column). **Confidence:** High. **Reachability:** reachable unless the batch team changes its SQL. **Priority:** P0 against B as written.
- **Remediation:** make the enforcement precondition explicit:
  - the batch SQL is changed, and its owner has confirmed it;
  - the app rollout is complete;
  - zero new NULL rows appear over at least one full batch cycle;
  - the total NULL count is 0.
- Do not use `DEFAULT 'USD'` to rescue the batch job. That brings larrynator-1 back.

### larrynator-3: the column is visible to Finance long before it is true
- **Chain:** task.md:13 + task.md:23 -> "readers consume only complete data" -> during B's roughly two weeks, historical rows are NULL while new rows are populated.
- Grouped or filtered currency reports can then silently omit or bucket most historical orders. The exact effect depends on the report queries, which were not supplied.
- **Basis:** Observed (facts). Inferred (report effect). **Confidence:** High on exposure, Medium on effect. **Reachability:** reachable. **Priority:** P1.
- **Remediation:** Finance agrees to switch to the column only after a signed-off reconciliation: row counts by currency, checked against a source independent of the backfill code, such as pilot records. If Finance cannot defer, give them an explicit interim query or view. That option is secondary because it duplicates the derivation rule.

## Compact findings

| Alias | Mechanism and anchor | Basis / confidence / reachability / priority | Remediation |
|---|---|---|---|
| larrynator-4 | No derivation rule exists (task.md:11). Undefined cases: both spellings present and disagreeing, neither present, invalid value, unparseable JSON, pilot order with no key. "No key means USD" is unproven. | Observed gap; High; reachability of each case Unknown; P1 | Write one mapping rule with a quarantine outcome. Count each class on a copy. New writers, the batch job and the backfill follow the same rule. Never silently fall back to USD. |
| larrynator-5 | Availability budget: 43.2 - 12 = 31.2 min remain (task.md:9). A's 30-minute window (task.md:15) leaves 1.2 min, **if** announced maintenance counts against the SLO. | Observed arithmetic; High; counting rule Unknown; P1 | Get the counting rule. Set an abort time that includes rollback time. |
| larrynator-6 | A's ALTER duration, locking and replica lag are unmeasured (task.md:25). Dropping the column is also an unmeasured operation, after which the app must be rolled back too. The drop discards any currency stored only in the column. | Inferred; High that it is unmeasured; behaviour Unknown; P1 | Time add and drop, with replicas, on a production-sized copy. |
| larrynator-7 | B is not automatically online. Adding the column, and especially enforcing NOT NULL on 400M rows, may lock or scan (task.md:23). | Assumed risk; Low to Medium; Unknown; P1 | Measure each DDL step on the actual engine and version, and choose the enforcement method from that result. |
| larrynator-8 | The backfill can breach the 30 s lag alarm (task.md:8). It can also overwrite values the new code already wrote, or miss rows written by old instances. Nominal floor: 400M rows in 10 days is about 463 rows/s sustained. This is a rate requirement under a constant-rate assumption, not a measured capacity. | Inferred; Medium; Unknown; P1 | Start after the rollout completes. Update only `currency IS NULL` rows. Make it resumable and idempotent. Throttle and pause on lag. |
| larrynator-9 | Old code may change `metadata` currency on a row after it was backfilled, during overlap or after an app revert (task.md:10, 23). The column is then stale. | Assumed (whether currency is ever updated is Unknown); Low; P2 | Confirm whether it is mutable. Reconcile again just before enforcement. |

## Must be known before proceeding
1. Engine and version, and measured DDL behaviour for each step.
2. The derivation rule, with counts for each metadata class.
3. The batch job's owner, change date, and whether it inserts pilot orders.
4. Where the new app code gets the true currency for a pilot order at write time.
5. Finance's agreed switch point.
6. Whether maintenance windows count against the SLO.

## Proposal check (First Principles, SRP, DRY) for amended B
- **First Principles:** the nullable stage exists because true values must be derived per row while writes continue. It removes the false-default failure instead of hiding it.
- **SRP:** one named migration owner holds the gates. The database constraint is the final enforcer of non-null, but it cannot prove the value is correct.
- **DRY:** today the metadata key is spelled two ways in two code paths. Amended B needs the same rule in the app, the batch job and the backfill, so define it once as a specification with shared test cases.
