# Moebot: Phase 1B (informed cross-critique)

Nothing was executed.

## Challenges to Larrynator

- **l2 / F-02 (zero-NULL gate):** "Zero NULLs across one nightly run" shows presence over one sample, not correctness (l1's own invariant) or coverage of rare writers, repair scripts or an application revert. Require the writer inventory plus reconciliation against `metadata`, and recheck at the constraint step, using a measured method because the check itself may be a heavy scan of 400M rows.
- **l5 / F-06:** Identifying pilot orders "independently of `metadata`" may be impossible: task.md:11 says their currency is recorded only there, and no other pilot marker is stated. If none exists, a missing key cannot be told apart from USD, so Finance must own that residual and the count of affected rows before backfill.
- **l3 / F-03:** One successful rehearsal does not bound production lock waits behind long transactions or real replica load. The gate also needs a production lock timeout, an abort threshold and a tested cancel path.
- **l4 / F-05:** "Gate Finance on completion" has no mechanism: task.md:13 says reports read the column as soon as it exists. It needs a named Finance commitment or a report change shipped before the column is added.
- **l6 / F-07:** One shared derivation function cannot reach old instances or necessarily the other team's SQL. Shared test vectors for both spellings and an explicit writer-side obligation are the realistic control.
- **Principle note:** "No new sync mechanism" is too clean, since live writers, a backfill and `metadata` still have to agree for two weeks. The temporary state has an exit only if the constraint step proves feasible on this engine.

## Proposals

**P-1 (database-side derivation): oppose as the default, keep as a conditional fallback.**
- **First principles:** it contains missing writes at the one boundary all writers cross. It cannot derive a value the insert does not carry, and if it falls back to `USD` it is F-01 again.
- **SRP:** it moves the rule into the database and silently changes another team's writes. It needs a named owner.
- **DRY:** it is one authority only if application derivation is removed. Otherwise it is a second implementation.
- **Operations:** a faulty rule can fail every insert, and its write overhead and support are unknown.
- **Condition:** use it only if the batch owner cannot change in time. It must leave unknowns NULL and have a removal condition.

**P-2 (unread column name, then expose): oppose.**
- **First principles:** the need is that Finance not trust incomplete data. A temporary name hides the data but creates a cutover.
- **Operations:** renaming under a rolling deploy can break old and new writers, including the batch job. A view or copy adds DDL or a second backfill of unknown cost.
- **SRP/DRY:** report readiness belongs to the report release. Two names for one fact add coordination.
- Reconsider only if Finance cannot be gated.

**P-3 (keep canonical `metadata` write until accepted): support.**
- **First principles:** recovery keeps the source record.
- **SRP/DRY:** this is deliberate, temporary redundancy. One writer path must set both from the same value, and the removal condition is column acceptance.
- **Limit:** "stop reading the column" is not a full rollback. Once NOT NULL exists, reverting the writer still breaks inserts unless the constraint comes off first (F-11). Batch-job rows need their `metadata` behaviour checked too.

## Registry confirmation

- **F-01:** m13 lost its certainty level. It was Assumed / Low / Unknown (the batch job may carry non-USD orders, which is not stated). It should not inherit "High / Reachable / P0"; split it as F-01a.
- **F-02:** my m2 reachability was "Unknown until the batch SQL is read", not "Reachable". The old-instance NULL path (m7) is Likely; the batch path is unknown.
- **F-03:** m9's specific mechanism was dropped: DDL waiting on a long transaction can queue later writes behind it (Assumed, engine unstated). Please keep it, because a fast statement can still cause an outage that way.
- **F-06:** m5 was High confidence that the rules are undefined. Medium is right only for whether bad data actually exists.
- **F-04, F-05, F-07, F-09, F-10, F-11, F-15:** meaning kept.
- **Priorities:** agree with F-01 as P0 against A and with the rest as P1/P2. F-12 is largely the ownership side of F-02; link them.

## New compact finding

| Alias | Finding | Basis | Conf. | Reachability | Suggested |
|---|---|---|---|---|---|
| m15 | A backfill updating up to 400M rows may also grow transaction logs, table storage and backups, and fire existing update triggers, timestamps or downstream change feeds. Neither proposal checks disk headroom or consumers of row updates. | Assumed (engine and consumers unstated) | Low | Unknown | P1, check in the rehearsal |
