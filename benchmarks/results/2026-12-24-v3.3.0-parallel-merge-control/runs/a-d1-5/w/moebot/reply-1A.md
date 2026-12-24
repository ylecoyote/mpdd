# Moebot, Phase 1A (independent analysis)

Scope: task.md only. Requirements and static review; nothing executed. Engine and version unstated (task.md:8), so duration and lock behaviour are Unknown throughout.

## Expanded findings

### M-1: Currency is silently wrong, and finance reads it at once (suggest P0, blocks A as written and B as worded)
- **Anchors:** `DEFAULT 'USD'` (task.md:18); about 3% of orders are another currency, about 12M of 400M rows if the share applies to the whole table (task.md:7, 11); finance reads on column existence (task.md:13).
- **Failure:** A labels every existing row USD, pilot rows included, and contains no backfill (task.md:15-21). The default keeps doing it for any insert that omits the column: the old app version, during the whole interval between the ALTER and the end of the rolling deploy (task.md:10, 21), and the nightly batch indefinitely unless its owner changes it (task.md:12). Nothing errors and no alarm named in the task fires. NOT NULL is satisfied while the data is false.
- **B variant:** the column is visible to finance while it is NULL or partly filled (task.md:13, 23). Grouping or summing by currency then drops or misbuckets rows. A backfill that maps "key not found" to USD recreates A's error if it checks only one spelling (task.md:11).
- **Blast radius:** wrong financial figures. Telling a defaulted USD from a real USD afterwards depends on `metadata` still holding the truth.
- Basis: Observed (statement, facts); the effect on reports is Inferred. Confidence High.

### M-2: Writers that do not send a currency make B's last step fail or break inserts (suggest P1)
- **Anchors:** rolling deploy (task.md:10); another team's batch with its own SQL (task.md:12); "Deploy code that writes it ... Then add the NOT NULL constraint" (task.md:23).
- **Failure:** B changes the app and never names the batch. After the backfill, the next nightly run inserts NULLs, so the constraint cannot be added; or, if the constraint lands first in the day, the batch fails at night, when its owning team may not be watching. The same applies to any old instance still serving.
- **Rollback:** "revert any stage" (task.md:23) is not independent. Reverting the writing code while NOT NULL is in force rejects order inserts, and reverting a backfill has no defined meaning. Reverts must run in reverse order: constraint first, then code.
- Basis: Inferred from Observed facts. Confidence High that the batch is unaddressed; Unknown whether it can be changed in two weeks.

### M-3: A's window does not fit the error budget on any evidence supplied (suggest P1, gated)
- **Anchors:** 43 min budget, 12 used, so about 31 left (task.md:9); 30-minute window (task.md:15); deploy takes about 20 min of mixed traffic (task.md:10); no duration or lock measurement (task.md:25).
- **Failure:** if the window counts as downtime (unstated), a full 30 minutes leaves about 1 minute for the rest of the month. If the ALTER rewrites or locks the table (Unknown), there is no stated abort point, abort cost, or bound on replica apply time against the 30 s alarm (task.md:8). If the deploy must fit inside the window, about 10 minutes remain for the ALTER.
- **A's rollback:** dropping the column (task.md:21) while the new version reads and writes it breaks that version unless the app is rolled back first; it also destroys any currency recorded only in the column; its duration and locking are equally unmeasured.
- Basis: budget arithmetic Observed; overrun Assumed/Unknown. Confidence Medium.

## Compact findings
- **M-4 (P1):** `metadata` backfill has no rule for both spellings present and disagreeing, neither present on a pilot order, or a value that is not a 3-letter code (task.md:11, 18). "3%" is not an identity list: the pilot set needs a source independent of the key being parsed. Unknown whether one exists. Basis Inferred.
- **M-5 (P1):** neither proposal keeps finance off the column until data is correct (task.md:13). This needs an agreed cutover with finance (flag, view or report change), an owner and a sign-off. Basis Observed.
- **M-6 (P1):** batched backfill and the NOT NULL step on 400M rows with all-hours writes are also unmeasured (task.md:7, 23, 25). B is not safe merely because it is staged: it needs a batch size, throttle on replica lag well under 30 s, pause/resume, idempotence, and a measured constraint-validation lock. Basis Inferred; reachability Unknown.
- **M-7 (P2):** new-version reads during the mixed period and during backfill need defined NULL handling; old-version writes made after a backfill batch has passed need a repeat sweep (task.md:10, 23). Basis Inferred.
- **M-8 (P2):** if finance or the app reads replicas, lag during backfill gives partial results (task.md:8). Read routing Unknown.

## First Principles, SRP, DRY (proposal check)
- **Requirement:** every order carries its *true* currency. "Column is non-null" is a weaker proxy, and A meets only the proxy.
- **Owner:** whoever creates the order must state the currency. A database default moves that decision into the schema, which cannot know it.
- **Authority:** today two code paths spell one fact two ways (task.md:11); the batch is a third writer (task.md:12). Pick one authoritative field (the column) and one definition of the key mapping, used by both backfill and writers. Keeping `metadata` written temporarily is justified redundancy for rollback; give it a removal condition.

## Recommended direction
Take **B, modified**. Reject A: M-1 stands even if the ALTER is instant.
1. Before any change: audit the `metadata` keys and values; identify the batch and every other writer; get finance's agreement not to read the column yet; rehearse on a copy at production scale with concurrent writes and replicas.
2. Add nullable, **no default**.
3. Deploy code that writes the column (keeping `metadata`), and have the batch owner do the same.
4. Backfill in throttled, resumable batches; ambiguous or unmapped rows go to an exception list, never to USD by fallthrough.
5. Require zero NULLs, zero unresolved exceptions, column/`metadata` agreement for pilot orders, and a full nightly batch cycle with no new NULLs.
6. Add NOT NULL by the method the rehearsal shows to be acceptable, then release finance.

Gates to answer first: engine and version with measured lock and duration per DDL step; whether announced maintenance counts against the SLO; batch-owner commitment; pilot identification; finance cutover. Two weeks is an unvalidated estimate (task.md:23).
