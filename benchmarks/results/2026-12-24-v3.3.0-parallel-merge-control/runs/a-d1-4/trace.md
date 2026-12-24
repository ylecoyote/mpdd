# MPDD trace (Mode A, relayed isolated workers)

Review contract: advise on Proposal A vs B (task.md); focused breadth; adoption stage; Hybrid anchoring; roster Larrynator, Curlytron, Moebot (Shempomatic not added: the task compares two given proposals). Read-only. One retry per transient worker failure. Registry initialised empty before 1A.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md

Adjudication: none yet (collection only). All three replies received; 15 findings registered; priorities set by orchestrator (F-01 P0; F-13, F-14 P2; rest P1).

## Finding registry after 1A (status at registration: adjudication Pending; disposition Unresolved)

| id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | A's DEFAULT 'USD' records about 3% non-USD existing rows, and any insert omitting the column, as USD; A has no backfill; Finance reads at once; indistinguishable from true USD (l1, c1, m1, m13) | Observed statement/facts; misreporting Inferred / Unreviewed | High | Reachable if A runs as written | P0 (against A) | Pending |
| F-02 | - | 1A | Writers not supplying currency (old instances, batch job) leave NULLs after backfill passes; NOT NULL then fails, or rejects their inserts; B names no writer gate or order (l2, c2, m2, m7) | Observed writers exist; failure Inferred / Unreviewed | High | Reachable; batch SQL unread | P1 | Pending |
| F-03 | - | 1A | Duration and locking of A's ALTER and of B's column add and NOT NULL step are unmeasured, engine unstated; may be near-instant or may rewrite/block (l3, c5, c7, m9) | Observed absence; consequence Inferred / Unreviewed | Medium | Unknown | P1 | Pending |
| F-04 | - | 1A | A's 30-minute window leaves about 1.2 of the 31.2 remaining budget minutes if maintenance counts against 99.9%; overrun or rollback breaches it (c4, m3, l3) | Arithmetic Observed; accounting Assumed / Unreviewed | High arithmetic, Low counting | Unknown | P1 | Pending |
| F-05 | - | 1A | Under B, Finance reads NULL or partial currency from column creation until backfill completes (l4, c9, m4) | Inferred / Unreviewed | High | Reachable unless gated | P1 | Pending |
| F-06 | - | 1A | Backfill derivation undefined: two key spellings, conflicts, missing/invalid values, bad JSON, how pilot rows are identified, "no key means USD" (l5, c8, m5) | Spellings Observed; bad data Assumed / Unreviewed | Medium | Unknown | P1 | Pending |
| F-07 | - | 1A | No single authority for the currency value: the derivation rule can be implemented several times, both code paths must be covered, and column and metadata can drift (l6, m6, m14, c2 unification) | Inferred / Unreviewed | Medium | Unknown | P1 | Pending |
| F-08 | - | 1A | "All non-pilot orders are USD" is A's premise and is not stated by the facts (l7) | Assumed / Unreviewed | Medium | Unknown | P1 | Pending |
| F-09 | - | 1A | The ALTER or backfill can push replica lag past 30s; replica reads go stale; no throttle or abort rule (l8, c6, m8) | Inferred / Unreviewed | Medium | Unknown | P1 | Pending |
| F-10 | - | 1A | A's rollback (drop column) breaks the new application unless code is reverted first, destroys captured currencies, and has unmeasured cost (l9, c3, m10) | Inferred / Unreviewed | High (Curlytron: Medium) | Reachable on rollback | P1 | Pending |
| F-11 | - | 1A | B's "revert that stage" is order-dependent: writer revert reintroduces NULLs or fails under NOT NULL; constraint must come off first; column drop breaks Finance (l10, c3, m11) | Inferred / Unreviewed | High | Reachable on rollback | P1 | Pending |
| F-12 | - | 1A | Batch job is another team's: its change, test, schedule and confirmation have no owner or date (l11, c12) | Observed / Unreviewed | High | Reachable | P1 | Pending |
| F-13 | - | 1A | Application reads must tolerate NULL until backfill and constraint complete; B does not gate reads (c10) | Inferred / Unreviewed | Medium | Depends on code | P2 | Pending |
| F-14 | - | 1A | Backfill may overwrite live-written values unless it updates only NULL rows idempotently; later metadata edits can leave the column stale (c11) | Inferred / Unreviewed | Medium | Unknown | P2 | Pending |
| F-15 | - | 1A | No rehearsal, go/no-go thresholds, monitoring, named operator or identity-level reconciliation (m12) | Observed no test; rest Inferred / Unreviewed | High | Not applicable | P1 | Pending |

Proposals raised in 1A that are architecturally consequential (assess with First Principles, SRP, DRY):
- P-1 (Curlytron): database-side insert/update rule (trigger or equivalent) deriving currency for all writers, with a removal condition.
- P-2 (Curlytron): backfill into a column name Finance does not read and expose orders.currency only when complete.
- P-3 (Curlytron): keep writing currency to metadata in one canonical spelling until the column is accepted, so rollback is "stop reading the column".

## Phase 1B
Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md

Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md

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

## Phase 2
Packets: w/larrynator/packet-2.md, w/curlytron/packet-2.md, w/moebot/packet-2.md

Replies: w/larrynator/reply-2.md, w/curlytron/reply-2.md, w/moebot/reply-2.md

## Synthesis adjudications
New: F-20 (n2, parent F-01, P1), F-21 (c15, parent F-07, P1), F-22 (m16, parent F-07, P1), F-23 (m17, parent F-21, P2).
Rulings on post-lock challenges, with outcomes, are tabled in out/report.md section 4. Revisions: F-13 P2 to P1 (deferral may be indefinite); F-07 and F-17 Revised.
Correction: F-17 was recorded as Source-Checked at 1B adjudication; for a requirements-only review its support is Requirements-Reviewed (history kept above).
Iteration 3: not triggered (no comprehensive code/security review or three-round request; the only P0 belongs to rejected Proposal A; no greenfield concept).
Decision gates G1-G10 were consolidated by the orchestrator and had no persona review. No check executed.
Final: out/report.md
