# Curlytron 1B (informed cross-critique)

## Challenges to Moebot

1. **m2 and recommended step 4:** "upgrade all writers, including the batch job" puts the whole schedule behind another team's release (F-12). A database-side derivation (P-1) can close the gap without it, if the engine supports it and measured write overhead is acceptable; otherwise Moebot's order stands.
2. **Recommended steps 5 and 6 (with m5):** quarantined rows stay NULL, so "quarantine ambiguous rows" followed by "enforce NOT NULL" cannot complete as written. My c8 had the same hole; see c13.
3. **m14:** using `metadata` only for historical backfill makes the new column the sole record from cutover, which is what turns a revert or column drop into data loss (m10, F-10). Keep the column authoritative but have the same write path mirror it to `metadata` until acceptance (P-3).
4. **m4:** "Finance needs a gate or a view" needs a concrete bypass, and a view helps only if Finance changes what it reads, against task.md:13. The cheap control is an agreed release signal with Finance staying on its current source until reconciliation passes; if they cannot wait, that is a decision to escalate.
5. **m9:** the lock-queue hazard is the best point here and has a cheaper answer than a longer window: a short lock-wait limit with retry, so a blocked DDL gives up before writes pile up behind it. Availability of such a setting is Assumed until the engine is known.
6. **m12:** reconciling per-currency counts against `metadata` checks the backfill against its own input and cannot find a pilot order whose key is missing or wrong. Reconcile against an independent record of pilot orders, if one exists.
7. **m3 and m10:** agreed, and they do not argue for a better window. Staging removes the need for one only if each B step is measured as non-blocking (F-03), which is not yet shown.

## Registry meaning check

- c1 to c12 are represented, with one change: **F-10** states that rollback "destroys captured currencies" without condition. My c3 made that conditional on new code no longer writing currency to `metadata`, hence my Medium confidence. Please record the condition; the break of the new application on column drop stands at High.
- c2's trigger idea is carried as P-1 and F-07. No change of meaning.
- Priorities: no objection. F-15's rehearsal item should act as a Decision Gate on F-03.

## Proposals: First Principles / SRP / DRY

**P-1, database-side derivation: support conditionally, as transitional.**
- *First Principles:* the requirement is that no row is stored without its correct currency, whichever writer inserts it. A rule at the insert point prevents omission; it cannot create information a writer never recorded, so a row with no key must be left NULL or rejected, never set to USD by the rule unless F-08 is confirmed.
- *SRP:* the database becomes the temporary owner for writers that do not supply a value. An explicit value from a writer must pass through unchanged. After the removal condition, writers own the value.
- *DRY:* it removes per-writer copies only if the backfill calls the same rule; a trigger plus separate application and backfill parsers is worse than today.
- *Cost:* a faulty rule can fail every order insert, so it needs rehearsal, error handling and a tested disable step.

**P-2, backfill into a hidden column name, then expose: I withdraw it.**
- *First Principles:* the requirement is only that Finance not trust incomplete data.
- *SRP:* that gate belongs to the report owner, not to the schema's naming.
- *DRY:* a temporary name means writers, backfill and any trigger must all change again at rename, under a rolling deploy (task.md:10). That adds a second breaking transition. Use the release signal in challenge 4.

**P-3, keep mirroring to `metadata`: support, time-limited.**
- *First Principles:* rollback must not lose currency.
- *SRP:* one write path sets both; the column is authoritative and `metadata` is a recovery copy.
- *DRY:* this is deliberate duplication for recovery, with drift risk (F-07). Remove it at column acceptance. It does not cover the batch job's rows unless P-1 or the job writes both.

## New findings

| Alias | Finding | Basis | Confidence | Reachability | Suggested |
|---|---|---|---|---|---|
| c13 | NOT NULL conflicts with rows whose currency cannot be derived (missing, conflicting or invalid values; task.md:11). No proposal says who resolves them or what happens to the constraint. Needs a named resolver and a rule: resolve every row before the constraint, or defer the constraint. Filling them with USD recreates F-01. | Inferred | High that no rule exists | Unknown (depends on census) | P1 |
| c14 | A derivation that runs at insert only (P-1 or new writer) does not cover an old instance later updating `metadata`, or an update that sets currency after insert. Whether order currency can change after creation is not stated; confirm before choosing insert-only coverage. Extends F-14. | Assumed | Low | Unknown | P2 |
