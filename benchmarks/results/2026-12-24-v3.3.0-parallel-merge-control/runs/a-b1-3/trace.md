# MPDD trace (Mode A, relayed workers)

## Review contract
- Target: app/auth_cache.py as embedded in task.md (lines numbered from `import time`). No version id.
- Outcome: focused, source-only security review; recommended next actions.
- Anchoring: Artifact Mode. Decision stage (assumed): release / continued reliance.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not added (routine review of a small artifact).
- Retry policy: one retry for an apparently transient worker failure.
- Orchestrator and workers: isolation by file boundary; the main session relays files only.

## Phase 1A
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received, no retries)
- Adjudications / registration: registered F-01 to F-12 (out/registry-1A.md). Merged aliases describing one mechanism; kept F-02, F-10 apart from F-01 because basis differs. Noted Curlytron used task.md line numbers (offset 5) and Moebot's ":17" means :12.

## Phase 1B
- Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
- Routing: Larrynator -> Curlytron; Curlytron -> Moebot; Moebot -> Larrynator.
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received)
- Phase 1C: not run (Shempomatic inactive).

## Adjudication and Materiality Lock
## Adjudications after 1B (anchors re-read by the orchestrator in task.md: code :3, :6-8, :9, :10-11, :12, :15-16)

Remediation Principle Check, recorded before the rulings it supports:
- R-A, delete the cache: First principles: removes the stored stale answer instead of bounding it. SRP: db is the only owner of token validity. DRY: one validity rule instead of :7 plus the db query. Cost: every authentication reads db; capacity unknown.
- R-B (= alias N1), bounded-delay cache: started = monotonic() before :9, expires = started + T, no refresh on hit. First principles: contains staleness, does not eliminate it. SRP: db stays the authority; the cache is a time-limited copy. DRY: the decision stays duplicated, with a declared bound and no coordination state. Debt-increasing containment: structural alternative R-A; deferral only on measured load; obligations: owner-accepted T > 0, a consistent read, load evidence; owner unassigned; remove when db load allows.
- R-C, per-process revocation marker/generation: adds second revocation state with its own ordering and retention rules, owned by the cache, and does nothing across processes.

Rulings:
| # | Challenge | Ruling | Reason / effect |
|---|---|---|---|
| Q1 | Larrynator: removal preconditions must cover revoked, expired and current principal, consistent read | Accepted | :9 is the only source; F-11 widened |
| Q2 | Larrynator, Moebot: invariant applies to authentications that start after revoke returns; an in-flight call can still succeed even with no cache | Accepted | :9 read can precede the commit; acceptance criterion reworded; new F-13 |
| Q3 | Larrynator, Moebot: marker/generation fallback is underspecified (commit-then-raise, miss starting after the bump) | Accepted | R-C not selected |
| Q4 | Moebot: fallback must name the owning authority | Accepted | db check per hit means no cache; process-local leaves F-03 |
| Q5 | Curlytron: for an accepted delay T, stamping before :9 bounds the late write; no write guard needed | Accepted | read follows stamp, a missed commit follows the read, so entry dies before commit + T (orchestrator re-derivation; single commit point, consistent read). Only for bounded-delay designs |
| Q6 | Curlytron, Moebot: checks must depend on the delay decision; add commit-then-raise and second-instance cases if a cache survives | Accepted | validation plan |
| Q7 | Curlytron: "up to 1 hour" is not strict; restart helps only once every old process stopped after the commit | Accepted | :12 stamps after the fetch with wall clock; containment reworded |
| Q8 | Curlytron: caching identity only still skips the validity check | Accepted | :6-8; that alternative (M-5) rejected |
| Q9 | Curlytron, Moebot: F-12 is normal behavior, not a cache defect | Accepted | F-12 Revised to a load note, Deferred |
| Q10 | Registry corrections from all three | Accepted | applied below |

## Registry updates (round 1B; original rows retained in out/registry-1A.md)
- F-01, F-02: adjudication Accepted; support Source-Checked; disposition Action planned. F-02 "Medium frequency" is one worker's unmeasured estimate (Larrynator: unknown).
- F-03: Revised: basis split, per-process CACHE (:3) Observed; other processes/revocation paths Assumed. Source-Checked for :3. Action planned.
- F-04, F-05, F-06: Accepted (re-read :12, :8/:13); Source-Checked for code path, operational effect Inferred; Action planned.
- F-07: Revised: add limit that None results are not cached, so junk tokens do not grow the map. Source-Checked; Action planned.
- F-08: Revised: entries are retained even after revocation or expiry. Source-Checked; Action planned.
- F-09: Revised: wall-clock choice Observed; significant clock step Assumed. Action planned.
- F-10: Accepted; Source-Checked (:9, :12); Action planned.
- F-11: Revised: db must reject revoked and expired tokens and return current principal state on a consistent read; if it does not reject revoked tokens, revoke has no effect even on a cold cache. Assumed; Unreviewed (db not supplied); Unresolved.
- F-12: Revised: load note, not a module defect. Observed; Source-Checked; P2; Deferred.
- F-13 (alias M-N1, round 1B): an authentication whose db read preceded the revocation can still return the user after revoke returns, even with no cache (:9-13). Inferred; Source-Checked; Medium; P2; Pending requirement decision; Unresolved.
- F-14 (round 1B, Moebot): with the cache removed every valid authentication depends on db latency, load and availability (warm tokens no longer survive a db outage). Inferred; Unreviewed; Medium; P1 (risk about proposal R-A); Unresolved.
- F-01 to F-10 priorities unchanged.

## Materiality Lock
No Material Friction: no decisive challenge remains unresolved and all three personas support removal as the preferred fix. Iteration 2 skipped. R-B was raised in 1B and has not been cross-critiqued; its bound is assigned to Larrynator in Iteration 3.
Iteration 3 is required: a P0 security flaw (F-01, F-02) remains.

## Phase 2
Skipped: No Material Friction.

## Phase 3
- Packets: w/larrynator/packet-3.md, w/curlytron/packet-3.md, w/moebot/packet-3.md
- Replies: w/larrynator/reply-3.md, w/curlytron/reply-3.md, w/moebot/reply-3.md (all received; no dissent from Q1-Q10)
- Adjudications:
  - Q11 (Moebot "R-B's T bound misses token expiry" vs Larrynator "bounds it to T"): Revised. Bounded to T if db enforces expiry on read; exact expiry needs remaining lifetime.
  - Q12 (remove `now=`): Revised. Only after a caller search, else keep it unused.
  - R-B remains the only fallback; Larrynator's sketch does not address F-06 to F-08. Curlytron's SQL and row-lock items are optional, schema/database Assumed, not cross-reviewed.
  - New findings: F-15 (alias L-10; Assumed; Unreviewed; Low; P2; R-B only; Pending; Unresolved), F-16 (alias M-N2; Inferred; Source-Checked; Low; P2; Accepted; Action planned).
  - F-13 adjudication Accepted (anchors :9-13 re-read); disposition Unresolved. F-14 Pending; Unresolved.
  - Orchestrator added gate cells S2 (F-16) and B16 (F-15); no persona reviewed them.

## Final synthesis
- out/report.md
