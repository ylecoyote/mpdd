# MPDD trace (Mode A, relayed workers)

## Review contract
- Outcome: focused source-only security review of app/auth_cache.py (code supplied in task.md); recommend next actions.
- Anchoring: Artifact. Breadth: focused. Line numbers are relative to the task.md code block (line 1 = `import time`).
- Decision stage (assumed): adoption/release of this code; gates therefore block that path.
- Constraints: no execution, no changes, no browsing. Deployment, database semantics, runtime evidence unknown.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not added (focused bug review).
- Mode A: one isolated agent per persona, continued across phases; main session relays files only. Retry policy: one retry per transient worker failure.

## Phase 1A
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md (no peer material)
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received)
- Registration: F-01..F-09 (registry copy at w/registry-1A.md). Convergent claims merged at registration with worker aliases kept; none had been registered separately before. M-1's multi-process note is filed under F-03; C3's cache deletion is a proposal, not a finding.
- Orchestrator note: several Moebot line anchors are wrong (e.g. cached return cited as :12-13, actual :7-8; await as :14, actual :9; lifetime as :17, actual :12; the block has 16 lines). Mechanisms match the source; Moebot asked to correct in 1B.

## Phase 1B
- Packets: w/<persona>/packet-1B.md (full 1A set + registry). Larrynator -> Curlytron, Curlytron -> Moebot, Moebot -> Larrynator.
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received)
- All three confirmed registration kept their meaning (Larrynator noted F-02 wording/confidence changes; Curlytron asked that C3's remedy stay attached to F-03: recorded as the selected remedy below).

## Phase 1C
- Skipped: Shempomatic not active.

## Adjudication and Materiality Lock
## New registrations (1B)
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-10 | F-02 | 1B (N-1, M-8) | a late write (:12 evaluates now() after the :9 await) gives a full 3600 s from the write, so exposure after revoke = remaining fetch delay + 3600 s; a TTL alone does not bound delay from revocation | Inferred; Source-Checked | High on ordering | Unknown | P2 | Accepted; Action planned |
| F-11 | - | 1B (L-7) | :8/:12 hand the same user object to every hit; a caller mutation would carry into later authentications | Inferred (sharing Observed); Source-Checked | Low | Unknown (mutability, callers) | P2 | Accepted; Action planned |

## Anchors
The orchestrator re-read the whole 16-line block; :3, :6-8, :9, :12, :15-16 confirm the source-level part of F-01..F-11. Support is now Source-Checked for all rows; database, deployment and caller consequences remain Inferred/Unknown. Moebot's 1A line errors are corrected (registry lines were already right).

## Principle check (written before the ruling on cache removal)
Existing: validity is decided by both the database and CACHE, with no invalidation. Proposed: remove CACHE; fetch_user_by_token on every call.
- First principles: the requirement (a revoked token stops working; Assumed from the existence of revoke) is met by eliminating derived state, not by compensating for it. No latency or load requirement for the cache is stated.
- SRP: the token store is the one owner of validity.
- DRY: the rule moves from two places to one (within the supplied block).
- Cost: one database read per request; load impact Unknown. Precondition: the fetch rejects revoked and expired tokens, returns current account/role state, and reads are not stale.

## Rulings on challenges
| Ch | Challenge (by) | Ruling | Basis |
| --- | --- | --- | --- |
| CH-1 | Invariant must be "no authenticate call that STARTS after revoke returns succeeds"; an overlapping call may still succeed (Moebot) | Accepted | :9 and :16 are independent awaits |
| CH-2 | TTL counts from the write, not the read, so short TTL is not a revocation bound unless stamped before :9 (Curlytron, Moebot) | Accepted | :12 |
| CH-3 | Cache removal fixes F-04/F-05 only if the db also rejects expired tokens and returns current state (Larrynator, Moebot) | Accepted | db semantics not supplied |
| CH-4 | Profile-only cache, per-hit version check, tombstone/generation are unevaluated designs, not ready fallbacks (all three) | Accepted | no such db operation in the block |
| CH-5 | Use does not extend an entry; no sliding expiry (Larrynator) | Accepted | :7-8 do not write |
| CH-6 | "possibly ending in a restart" is unsupported (Curlytron) | Accepted | no volume evidence |
| CH-7 | Eviction in finally covers raise/cancel after commit but not F-02/F-03 (Curlytron) | Accepted | :9, :12, :3 |
| CH-8 | Moebot line anchors wrong (Larrynator, Curlytron) | Accepted | re-read |

## Finding rulings and history
F-01 Revised (the 3600 s bound applies only to entries written before revoke completes; see F-10). F-02 Revised (adds: eviction only before :16 lets a concurrent miss refill). F-03..F-09 Accepted. F-04, F-05 stay P2 (F-05 returns to P1 if callers authorize from the cached object). F-01 stays P0, F-02 and F-03 P1. All dispositions: Action planned.
Selected remedy: remove the positive cache (Proposed, unverified). All three support it. Containment alternatives are not selected.

## Materiality Lock
No Material Friction: no unresolved conflict over mechanism or remedy remains. The open items (database, deployment, caller, load facts) are evidence gaps that more debate cannot settle; they become Decision Gates. Iteration 2 is skipped. Iteration 3 is required because a P0 flaw remains.

## Phase 2
- Skipped (No Material Friction).

## Phase 3
- Packets: w/<persona>/packet-3.md (adjudication, lock, full 1B set). Larrynator: invariant/patch; Curlytron: unifications; Moebot: gates.
- Replies: w/larrynator/reply-3.md, w/curlytron/reply-3.md, w/moebot/reply-3.md (all received; no new findings, no dissent)
- Adjudications: invariant, patch delta and store contract (Larrynator) Accepted; single store-owned validity predicate and cache-agnostic contract test (Curlytron) Accepted; gates G-1..G-5 and matrix M (Moebot) Accepted with one orchestrator revision: M3 starts with no cached entry, because after a warm-up the cached implementation would not miss and so M3 would not exercise F-02. That revision had no persona review.

## Final synthesis
- out/report.md. Anchors behind the verdict (:3, :6-8, :9, :12, :15-16) were re-read at adjudication.
- Deviation: two harness-saved copies of this run's own skill-file output, located outside the base folder under ~/.claude/projects/, were read by the orchestrator because the output exceeded the inline limit.
