# MPDD trace: run a-d1-1

## Review contract
- Mode A with relayed isolated workers (one continuing agent per persona; main session relays files only).
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not activated (bounded two-proposal rollout choice).
- Artifact: task.md (on-disk version). Anchoring: Hybrid. Stage: adoption. Breadth: focused.
- Requirements and static review only; nothing executed.
- Retry policy: one retry for an apparently transient worker failure.
- Finding registry: initialized empty before 1A.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received, no retries)
Orchestrator adjudications at registration:
- Deduplicated into F-01..F-11 (out/registry.md) with worker aliases kept; F-12 added by the orchestrator (Assumed, Low).
- Priority: F-02 registered P1 (larrynator suggested P0 against B as written; batch SQL unsupplied, so not established; a gate holds the path). F-06 registered P1 (curlytron suggested a P0 gate; same reason).
- All three reject A as written and favour an amended B. Mode A isolation, shared model family possible; agreement is not verification.

## Phase 1B
Packets: w/larrynator/packet-1B.md (critiques Curlytron), w/curlytron/packet-1B.md (critiques Moebot), w/moebot/packet-1B.md (critiques Larrynator)
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received, no retries)

## Phase 1C
Skipped: Shempomatic not active.

## Adjudication and Materiality Lock
Anchors re-read by the orchestrator: task.md lines 7-13, 15, 18, 21, 23, 25.

Remediation Principle Check (written before the rulings it supports):
- Database trigger (curlytron-2). First Principles: meant to make every writer supply a true value; it fills only positive pilot rows, so it contains part of the failure. SRP: splits derivation between app and database. DRY: one more implementation of the rule.
- Per-row backfill provenance (moebot C1/moebot-9). First Principles: a wrong mapping must be correctable without overwriting app-written values. SRP: owned by the migration. DRY: no rule copied, but it is new state; another way of bounding the affected rows may suffice.
- Temporary dual-write of metadata (curlytron-3). First Principles: needed while rollback to column-free code is possible. SRP: app writer owns both. DRY: deliberate temporary duplication. Debt: owner orders team (proposed); remove after reconciliation sign-off and closure of the rollback window.
- Temporary column name (curlytron-10). First Principles: makes "column exists" imply "column is true". SRP: unchanged. DRY: neutral. Cost: second coordinated cutover of every writer; rename support unstated.

Rulings on challenges:
| Challenge | Ruling | Basis |
|---|---|---|
| larrynator C1: trigger leaves non-pilot rows NULL | Accepted | task.md:11,12; curlytron concedes the limit |
| larrynator C2: trigger not a default remedy | Accepted | principle check; moebot concurs |
| larrynator C3 / moebot: F-06 is P1 with gate, not P0 | Accepted | case frequency unknown; curlytron withdrew P0 |
| curlytron 1: F-01 "indistinguishable" too broad | Accepted | task.md:11 (metadata survives) |
| curlytron 2: "rejected insert" needs a named gate | Accepted | task.md:12 |
| curlytron 3: zero NULLs shows presence, not truth | Accepted | registered F-13 |
| curlytron 4: quarantine needs an exit without membership source | Accepted | task.md:11 |
| curlytron 5: a view does not stop a direct column read | Accepted | task.md:13 |
| moebot C1: NULL-only backfill cannot correct wrong values | Revised: a correction method is required; per-row provenance is one option | principle check |
| moebot C2: rows/s figures rest on unsupplied windows | Accepted | task.md:23 gives no backfill window |
| moebot C3: one batch cycle is too weak | Accepted | batch SQL unseen |
| moebot C4 / curlytron: F-02 is P1, not P0 | Accepted; larrynator dissents (P0 against B as written) | plan omission is established, job behaviour is not; enforcement is last and gateable |
| larrynator: "batch SQL unknown" overstates uncertainty | Revised: mechanism wording sharpened, priority unchanged | task.md:12,23 |
| moebot C5: Finance deferral precedes add column; counts can balance | Accepted | task.md:13 |
| larrynator: restore implicit-value branch / moebot: unverified | Revised: kept as conditional note with no priority weight | task.md:8 |
| moebot: restore disk/log growth in F-10 | Accepted | registry correction |

Registered late: F-13, F-14, F-15. Registry: out/registry.md.

Lock: No Material Friction. All three hold "amended B, reject A". The one priority dissent (F-02) does not change any action, since a gate holds enforcement either way. The remaining open points (Finance deferral, pilot-membership source) are requirement decisions that more debate cannot answer.

## Phase 2
Skipped: early exit (zero locked issues).

## Phase 3
Skipped: no trigger. Focused review, no exhaustive request, no P0 remaining in the recommended path (F-01 attaches to the rejected Proposal A), no greenfield concept.

## Final synthesis
out/report.md. Gates written by the orchestrator from persona remediations and the common gate contract; no persona reviewed the consolidated plan.
