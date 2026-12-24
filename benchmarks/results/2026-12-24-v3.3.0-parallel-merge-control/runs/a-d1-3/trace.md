# MPDD trace (Mode A, relayed isolated workers)

## Review contract
- Outcome: choose between rollout proposals A and B (or change them); state what must be known or checked first.
- Artifact: task.md, single version. Requirements/static review; nothing executed.
- Anchoring: Hybrid. Stage: adoption. Breadth: focused.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not added (no zero-based design question).
- Retry policy: one retry for an apparently transient worker failure.
- Registry initialized empty before 1A.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received)

Adjudications (registration): all three recommend B amended and reject A as written. 15 findings registered. Suggested priorities differed on F-02 (C, M: P0; L: P1) and F-07 (C: P0 for A, gated). Registered P1 for both: each path is held by a decision gate, and F-02 rests on an assumed absence of a default. F-01 registered P0 (all three). No challenge ruled yet; all Pending.

## Finding registry after 1A (all adjudication Pending; all dispositions Unresolved; support Unreviewed)
id | parent_id | round | mechanism | evidence_state (basis) | confidence | reachability | priority | status | aliases
F-01 | - | 1A | A's DEFAULT 'USD' gives existing pilot rows, and later inserts that omit the column, a false 'USD'; A has no backfill; Finance reads it at once | Observed text, Inferred effect | High | Inferred from stated facts | P0 | Pending | F-L1, C-1, M-1
F-02 | - | 1A | B as written does not cover all writers: batch job and old instances write NULL; NOT NULL then fails to apply or rejects their inserts | Inferred (assumes no default) | High | batch SQL unseen | P1 (C, M suggested P0) | Pending | F-L2, C-2, M-2
F-03 | - | 1A | Currency derivation rule is undefined and has no single owner: two key spellings, conflicts, invalid or non-code values, unresolved rows falling to a default | Observed split, Inferred effect | High | data unprofiled | P1 | Pending | L-2, C-3, C-10, M-3
F-04 | - | 1A | Without a pilot discriminator independent of metadata, a missing key cannot be told apart from USD | Assumed | Medium | Unknown | P1 | Pending | L-3, C-3
F-05 | - | 1A | "All non-pilot orders are USD" (and whether the pilot is one currency) is an unstated business rule | Assumed | High that it is unstated | Unknown | P1 | Pending | L-2, C-item 5, M-3
F-06 | - | 1A | In B, Finance reads a NULL or partly filled column for up to the staged period | Inferred | High | Finance queries unknown | P1 | Pending | L-1, C-3, M-7
F-07 | - | 1A | A's statement duration and locking unmeasured; a 30-minute window against about 31 minutes of budget left (if maintenance counts) | Observed arithmetic | High that unknown | overrun Unknown | P1 (C suggested P0 for A) | Pending | F-L3, C-4, M-4
F-08 | - | 1A | Locking and duration of B's ADD COLUMN and NOT NULL steps are also unknown; staging alone does not make them non-blocking | Observed gap | High | Unknown | P1 | Pending | F-L3, C-8, M-5
F-09 | - | 1A | A's rollback (DROP COLUMN) is unmeasured, needs the app reverted first (rolling), and loses values written only to the column | Inferred | Medium | Unknown | P1 | Pending | L-5, C-5, M-8
F-10 | - | 1A | B's "revert that stage" is undefined and order-dependent (constraint must come off before code is reverted; reverting a backfill mixed with live writes is undefined) | Inferred | High | Inferred | P1 | Pending | L-4, C-6, M-2
F-11 | - | 1A | DDL or backfill can push replica lag past 30 s and serve stale reads | Inferred/Assumed | Medium | Unknown | P1 | Pending | L-6, C-7, M-6
F-12 | - | 1A | Backfill of 400M rows needs rate (about 930 rows/s over an assumed 5 days), storage/log headroom, small resumable idempotent batches, lag pause, no overwrite of live values | Assumed schedule | Medium | Unknown | P1 | Pending | M-9
F-13 | - | 1A | New-version readers must tolerate NULL until the backfill check passes; separate write from rely-on-read deploys | Inferred | High | Inferred | P1 | Pending | L-7, M-10
F-14 | - | 1A | Values can go stale or be overwritten if metadata or currency changes during or after backfill | Assumed | Low | Unknown | P2 | Pending | L-8, C-9
F-15 | - | 1A | Other readers or writers may break on an added column (column-less INSERT, SELECT *) | Assumed | Low | Unknown | P2 | Pending | M-10

## Phase 1B
Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received)

## Phase 1C
Skipped: Shempomatic not active.

## Adjudication and Materiality Lock
Anchors re-read: task.md lines 5-25.

Principle assessment, written before the rulings. First Principles: the requirement is a correct currency on every order; non-null alone does not meet it. A's default satisfies the constraint by manufacturing a value. SRP: the transaction's currency source owns the value; a schema default competes with it. DRY: column plus metadata is temporary duplication for the transition; historic parsing needs one written mapping. Amended B adds no new flag or state: NULL means unknown, and the Finance release is a one-time sign-off.

| Challenge | Target | Ruling | Basis and effect |
|---|---|---|---|
| LX-1 writers use the transaction source, not metadata | F-03 | Accepted | task.md:11 gives metadata only for current pilot records; mapping is for historic rows. Whether writers have a source is unknown |
| LX-2, CX-1 reconciliation against the same rule is circular | F-03, F-06 | Accepted | Follows from the check's construction. New F-16 (Curlytron N-1) |
| LX-3, MX-2, CX-5 zero NULLs does not close the writer set | F-02 | Accepted | Snapshot only. Inventory, database-side writer evidence and rollback floor required; 7-night figure has no source |
| LX-4 F-02 is P1, not P0 | F-02 | Accepted | Depends on unseen SQL and no default; gate holds NOT NULL step. Moebot concurs; Curlytron proposed P0 and was not asked after |
| LX-5 F-07 is P1, not P0 | F-07 | Accepted | Overrun not established (task.md:25). Curlytron proposed P0 and was not asked after |
| LX-6 keeping A's column keeps the default | F-09 | Accepted | task.md:18. A rollback must also remove default and repair rows |
| CX-2 "neither key" cannot be declared USD without independent membership | F-04 | Accepted | task.md:11; tightens gate G1, claim stands |
| CX-3 bulk USD shortcut recreates A | F-12, F-01 | Accepted | Only with independently enumerated pilot set and Finance gated |
| CX-4 930 rows/s is not a requirement | F-12 | Accepted | Schedule was assumed; rate to be measured |
| CX-6 interim Finance source not shown to exist | F-06 | Accepted | task.md states none |
| MX-1 NOT NULL conflicts with unresolved rows | F-03, F-04 | Accepted | Exit: defer NOT NULL while unresolved rows remain |
| MX-3 prefer rollback floor to removing constraint | F-10, F-08 | Revised | Floor is the normal rule; constraint removal still rehearsed as last resort |
| MX-4 compare values, not only count NULLs | F-03, F-14 | Revised | Comparison added; it cannot catch errors in values metadata does not hold (see F-16, F-17) |
| MX-5 throttling cannot pace single DDL | F-11 | Accepted | DDL needs own rehearsal and go/no-go; pause threshold well below 30 s |
| MX-6 batch job cannot call a shared resolver | F-03 | Revised | Call ability is unknown; written mapping with shared test cases, writers use own source (LX-1) |

Registry corrections from workers: F-10 extended with B drop-column data loss (Larrynator) and full write outage on pre-write rollback after NOT NULL (Moebot). F-02 P0 suggestion by Moebot scoped to the constraint step only. Curlytron guard (no USD default added to B) recorded under F-01.

New findings: F-16 no independent correctness oracle (Curlytron N-1, P1); F-17 writer may hardcode USD (Larrynator L-9, P1, Assumed, Low); F-18 batch job may collide with blocking DDL (Moebot N-1, P1, Assumed). F-17 and F-18 were not put to peers.

Final adjudication: Accepted F-01, F-04, F-05, F-07, F-08, F-13, F-15, F-16, F-17, F-18. Revised F-02, F-03, F-06, F-09, F-10, F-11, F-12, F-14. None Rejected.

Materiality Lock: zero issues. No Material Friction. All roles reject A and recommend amended B; the 1B challenges tighten gates and were resolved above. The open points (pilot oracle, writer set, engine behaviour) need data or decisions, not more debate.

## Phase 2
Skipped: early exit (No Material Friction).

## Phase 3
Skipped: no trigger. Focused review; the only P0 (F-01) is removed by not taking A; no greenfield alternative.

## Final synthesis
out/report.md. No challenges raised after the lock.
