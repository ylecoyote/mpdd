# Packet 2: second-order analysis of the locked issue (larrynator)

Same review contract. Read only w/larrynator/, skill/, task.md under {workspace}/runs/a-d1-4/. Execute nothing.
Your earlier context: your 1A and 1B replies are in w/larrynator/; all 1A contributions and the 1A registry are in w/larrynator/packet-1B.md. Below are the adjudications, lock, and all 1B critiques. If any earlier context is missing, say so.

## Your task
Critique Moebot on L1. Determine whether Moebot's operational fears are bounded or genuinely fatal.
- One or two focused bullets on L1. Look for second-order interactions introduced by the proposed fixes.
- Submit any new material finding compactly with alias and evidence basis.
- Say whether you disagree with any ruling or registry revision below.

Write your reply to w/larrynator/reply-2.md.

## Adjudication after 1B (anchors re-read by orchestrator: task.md:7-13, 15, 18, 21, 23, 25)

Principle assessments (written before the rulings they support):
- P-1 database-side derivation. First Principles: requirement is no row stored without its correct currency; an insert-point rule contains omission but cannot create information no writer recorded. SRP: moves value ownership temporarily into the database and silently changes another team's writes; needs a named owner, and explicit writer values must pass through. DRY: one authority only if application and backfill derivation do not stay as separate copies; engine support unknown.
- P-2 shadow column. FP: the requirement is only that Finance not trust incomplete data. SRP: that belongs to the report release, not schema naming. DRY: two names for one fact and a second cut-over.
- P-3 mirror to metadata. FP: keeps a recovery source; recovers, does not prevent. SRP: one write path sets both, column authoritative. DRY: deliberate temporary redundancy with a removal condition.

Rulings:
| challenge | ruling | basis |
|---|---|---|
| P-1 cannot help where the insert carries no currency; a USD fallback recreates F-01 | Accepted | task.md:11-12 |
| P-1 as default | Rejected as default; Revised to conditional, transitional fallback (batch owner cannot change in time AND batch SQL carries the needed input; unknowns stay NULL; removal condition) | assessment above |
| Deriving live values from metadata makes the free-form field permanent truth | Accepted: new writer sets the column from the order's currency; metadata parsing serves only historical and legacy-writer rows | task.md:11 |
| P-2 | Rejected (withdrawn by Curlytron) | task.md:10, 12 |
| P-3 is not a full rollback | Revised: adopt as a time-limited recovery copy; constraint still comes off first on writer revert; batch rows not covered unless the job writes both | task.md:13, 21, 23 |
| "Upgrade all writers" puts the schedule behind another team | Accepted as a dependency; P-1 does not remove it unless the batch input exists | task.md:12 |
| Quarantine then NOT NULL cannot complete | Accepted: registered F-17 | task.md:11 |
| Zero NULLs for one nightly run shows presence, not correctness or rare writers | Accepted: gate also needs writer inventory and reconciliation | task.md:12 |
| Pilot orders may not be identifiable without metadata | Revised: whether another pilot marker or independent record exists is unknown, not impossible | task.md:11 |
| Reconciling against metadata checks backfill against its own input | Accepted | task.md:11 |
| One rehearsal does not bound production lock waits; need lock-wait limit, abort threshold, cancel path | Accepted (availability of the setting Assumed) | task.md:8, 25 |
| Finance gate has no mechanism; view helps only if Finance changes its read | Accepted: needs a named Finance commitment before the column is added | task.md:13 |
| Shared function cannot reach old instances or other team's SQL | Accepted | task.md:10, 12 |
| "No new sync mechanism" too clean; constraint exit not proven feasible | Accepted | - |

Registry revisions (1B):
- F-01: narrowed; m13 split to F-01a (batch job may carry non-USD orders: Assumed / Low / Unknown, P1). F-01 adjudication Revised.
- F-02: reachability -> old-instance NULL path Likely, batch path Unknown. Retains Larrynator's order as proposed remediation: all writers confirmed, backfill, zero-NULL check across a nightly run, constraint (plus reconciliation).
- F-03: restores m9: DDL waiting on a long transaction can queue later writes (Assumed).
- F-06: rules undefined is High confidence; existence of bad data Medium.
- F-10: "destroys captured currencies" only if new code stops writing currency to metadata; breaking the new app on drop stands.
- F-12: ownership side of F-02 (linked, not merged).

New findings:
| id | parent_id | round | mechanism | basis / support | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-16 | F-02 | 1B | Batch job may have no currency information for its orders, so neither code change nor trigger is mechanical (n1) | Assumed / Unreviewed | Medium | Unknown | P1 | Pending |
| F-17 | F-06 | 1B | NOT NULL conflicts with rows whose currency cannot be derived; no resolver or rule for the constraint (c13) | Inferred / Source-Checked | High no rule exists | Unknown | P1 | Pending |
| F-18 | F-14 | 1B | Insert-only derivation misses later updates to metadata or currency; whether currency can change is not stated (c14) | Assumed / Unreviewed | Low | Unknown | P2 | Pending |
| F-19 | - | 1B | Backfill may grow logs/storage/backups and fire update triggers, timestamps, change feeds (m15) | Assumed / Unreviewed | Low | Unknown | P1 | Pending |

## Materiality and Iteration Lock
One locked issue, L1: how does every order end up with a correct, non-defaulted currency by the time NOT NULL is enforced, and what happens if it cannot? (F-02, F-06, F-12, F-16, F-17; P-1; interaction with Finance release F-05 and rollback F-11.)
Not locked: DDL cost (F-03, F-04, F-09) is a measurement gap that debate cannot close; it goes to Decision Gates.
Direction so far (all three): do not run A; take an amended B.


---
# Complete 1B critique: larrynator

# Larrynator, phase 1B

## Critiques of Curlytron
- **c2 / P-1, unstated invariant:** a rule that derives from `metadata` assumes every insert carries currency evidence there; the facts place only pilot currency there (task.md:11) and say nothing about the batch job's content (task.md:12). Where the key is absent the trigger must leave NULL, which closes nothing, or assume `'USD'`, which recreates F-01.
- **c2 "one component", formal validity:** a trigger beside live application code and a backfill is not one authority unless all three share one implementation, which a database rule and application code may not be able to do (engine unstated). It also needs defined precedence on insert and update, or it can overwrite an explicit writer value.
- **c2 unification, live writes:** deriving live values from `metadata` makes the free-form field the permanent source of truth. The new writer should set the column from the order's currency at creation; `metadata` parsing should serve only historical and legacy-writer rows.
- **c9 / P-2, hidden state:** writers that populate a differently named column must later be moved to `orders.currency`, adding a second cut-over with its own mixed-version period and batch-job change (task.md:10, :12).
- **c3 / P-3, formal validity:** "rollback = stop reading the column" holds only for application reads and only if every order taken meanwhile also has currency recoverable from `metadata`. Finance still reads the column (task.md:13), and the batch job's rows may carry neither.

## Proposals
| id | position | First Principles | SRP | DRY |
|---|---|---|---|---|
| P-1 trigger | Do not adopt by default; keep as a fallback only if the batch owner cannot change in time and the batch SQL shows the needed input exists | Contains omitted writes; does not create missing information | Splits value ownership between writer and database | Likely a second or third copy of the derivation rule |
| P-2 shadow name | Oppose. Prefer a Finance gate on a reconciliation result | The invariant is "Finance does not consume incomplete data", which a gate states directly | Moves a consumer-readiness concern into the schema | No rule duplication, but two column identities for one fact |
| P-3 keep writing metadata | Support, conditionally | Keeps a recovery source while the column is unproven; recovers, does not prevent | One writer function must set both from one value; column is authoritative | Intentional temporary redundancy; needs a removal condition (column accepted, no reader or rollback path depends on the key) and a mismatch check |

The P-2 opposition assumes Finance will accept a gate. task.md:13 states they read the column as soon as it exists, so that agreement has to be obtained (F-05).

## Registry check (my aliases)
- l1 to F-01, l2 to F-02, l3 to F-03/F-04, l4 to F-05, l5 to F-06, l7 to F-08, l8 to F-09, l9 to F-10, l10 to F-11, l11 to F-12: meaning kept.
- l2 also carried a required order (all writers confirmed, then backfill, then zero NULLs through a nightly run, then constraint). F-02 says only that B names none; please retain the order as its proposed remediation.
- l6 to F-07: broadened with drift (m14), which I accept. My principle note should travel with it: the authority is the writer's explicit value, not a database default.
- Priorities: no changes proposed. F-03 and F-08 should each have a Decision Gate that holds adoption while unanswered.

## New material finding
- **n1** (Assumed; confidence Medium; reachability Unknown; suggest P1): the batch job may have no currency information for the orders it inserts, in the column or in `metadata`. Then neither a code change nor a trigger is mechanical; its owner and Finance must first state the rule for those rows. Check: read the batch SQL and its source data.


---
# Complete 1B critique: curlytron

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


---
# Complete 1B critique: moebot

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
