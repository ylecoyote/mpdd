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
