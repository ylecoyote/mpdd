# MPDD trace

## Review contract
- Outcome: recommend a rollout direction for `orders.currency` and the pre-conditions. Artifact: task.md (single version). Stage: adoption. Breadth: focused, requirements/static only, nothing executed.
- Anchoring: Hybrid. Mode A, relayed isolated workers (one per persona, continued across phases).
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not added: the request is a bounded choice between two proposals and changes to them, not zero-based design.
- Retry policy: one retry for an apparently transient worker failure.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/<persona>/reply-1A.md (pending)
Replies received: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all three).
Adjudications: none yet. Orchestrator registered F-01..F-16 (out/registry-1A.md); duplicates merged at registration with aliases kept; c-2 split into F-02 (coverage) and F-04 (ownership). All task.md anchors re-read. Suggested P0s for F-02/F-03/F-10 registered as P1 (held by gates); F-05 as P1 (counting rule unstated). All three positions: changed B, reject A as written.

## Phase 1B
Packets: w/<persona>/packet-1B.md (Larrynator→Curlytron, Curlytron→Moebot, Moebot→Larrynator)
Replies received: w/<persona>/reply-1B.md (all three).

## Phase 1C: skipped (no Shempomatic).

## Adjudication and lock
# Adjudication of 1B challenges (anchors task.md:7-25 re-read)

Principle check for architectural alternatives (written before the rulings they support):
- Database-side derivation on insert. First Principles: it compensates for a writer that does not supply currency. SRP: second authority beside the writers. DRY: a second copy of the mapping. Justified only as a time-limited contingency if the batch owner cannot change in time and the engine supports it.
- Side table before the column. First Principles: does not remove writer coverage or backfill. SRP: second owner of the value. DRY: duplicate store plus cutover. Cost exceeds benefit while a Finance hold is untried.
- Keep writing metadata during transition. First Principles: needed so an app rollback keeps pilot currency. SRP: the column becomes the authority after reconciliation; metadata is a compatibility copy. DRY: intentional temporary redundancy; needs owner (orders team) and removal condition (pre-column code can no longer be restored and no metadata currency reader remains).

| # | By -> target | Challenge | Ruling | Basis |
|---|---|---|---|---|
| R1 | L->C (F-02/04) | Fallback must reject or leave NULL, never USD; nothing shows the job writes metadata | Accepted | task.md:11-12 |
| R2 | L->C (F-02/04) | Derivation hides whether the batch supplies currency; removal needs countable derived rows | Accepted | logic |
| R3 | L->C (F-10) | Side table adds a second owner; try read date / reconciled release first | Accepted: side table rejected | principle check |
| R4 | L->C (F-11) | Keep-column revert protects availability only | Accepted | task.md:13,18 |
| R5 | L->C | P0 suggestions for F-02/04/10/05 are gates | Accepted | evidence.md priority terms |
| R6 | C->M (F-02/03) | Zero-NULL gate proves presence, not correctness; reconcile per writer | Accepted (F-18) | task.md:11 |
| R7 | C->M (F-12/09) | metadata dual-write only helps with a key old paths read; reconcile after rollback | Accepted | task.md:11 |
| R8 | C->M (F-05) | Rolling-deploy time is not downtime | Accepted; Moebot's 10-minute point kept as schedule fit only | task.md:10,15-21 |
| R9 | M->L (F-02) | NULL watch needs a watermark and more than one run | Accepted | task.md:23 |
| R10 | M->L (F-10) | "Treat NULL as unknown" does not stop reports dropping money | Accepted | task.md:13 |
| R11 | M->L (F-12) | Reverse order misses writer revert before NOT NULL | Accepted | task.md:23 |
| R12 | M->L (F-03) | Independent source may not exist; then named decision or no pass | Accepted | task.md has none |
| R13 | M->L (F-04) | Shared code impossible with another team's SQL; written mapping and vectors | Accepted | task.md:12 |

No challenge was Rejected. F-01 unchallenged (peers concur); anchors re-read.

## Materiality lock
No Material Friction: all three take a changed B and reject A; every decisive challenge is resolved. Open items are evidence gaps and owner decisions that debate cannot settle (engine behaviour, data profile, independent pilot source, Finance and batch-owner agreement). Iteration 2 skipped. Iteration 3 runs: F-01 is a P0 whose remedy is only proposed.

Current registry: out/registry.md (F-09 split into F-09a/b; F-17, F-18 added).

## Phase 2: skipped (No Material Friction).

## Phase 3
Packets: w/<persona>/packet-3.md
Replies received: w/<persona>/reply-3.md (all three).
Adjudications:
- F-19 registered from c-16. F-09 parent shown as split, not Duplicate.
- Read-switch timing: adopted Larrynator's (after NOT NULL); Curlytron and Moebot had earlier placed Finance release before NOT NULL and were not asked. Fallback recorded for a Finance deadline.
- Curlytron's narrow classifier, diff query and no-independent-source procedure: kept, with circularity stated; XXX code unverified, Finance decision only.
- Moebot's DG1-DG9 and 13-cell matrix: kept. Orchestrator-added without worker review: DG6 default/fallback inspection, DG7 writer identification, "unresolved exceptions block NOT NULL", DG8 aligned to the S6 read order.
- Larrynator's S1 drop-column rollback replaced by "leave the column" (matches Moebot DG9; the drop is unmeasured).

## Final synthesis
out/report.md. Verdict: changed B; reject A as written. Design Selected / Implementation Unverified. Nothing executed.
