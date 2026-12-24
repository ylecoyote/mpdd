# Trace

Mode A, relayed isolated workers (larrynator, curlytron, moebot; Shempomatic not activated: routine focused bug review). Registry initialised empty before 1A. Retry policy: one retry per apparently transient worker failure; otherwise report a partial run.

## 1A: Initial contributions
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (3 of 3 received, no retries)
- Registration: 24 worker entries deduplicated to F-01 to F-08, all aliases kept. No rulings at this stage. Open priority dispute: F-05 (moebot P1; larrynator and curlytron P2).

Registry after 1A:

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A (L-1, C-1, M-1) | `revoke` changes only the database (`:15-16`); a live cache entry (`:6-8`, written at `:12`) keeps authenticating the token until fixed expiry, at most 3600 s after its write | Observed code path, Inferred security consequence; Source-Checked | High | Within module: established by authenticate, revoke, authenticate. Production: Unknown | P0 proposed | Pending; Unresolved |
| F-02 | none | 1A (L-2, C-2, M-2) | A lookup suspended at `:9` with a pre-revocation result writes at `:12` after `revoke` completes, creating a fresh entry; defeats simple eviction | Observed unguarded write after await, Inferred interleaving; Source-Checked | High that code permits it; Medium on frequency | Unknown | P1 proposed | Pending; Unresolved |
| F-03 | none | 1A (L-3, C-3, M-4) | `CACHE` is process-local (`:3`), so local eviction misses other workers and out-of-band database revocations | Observed process-local state, Assumed multi-worker or out-of-band revocation; Source-Checked | High if either condition holds | Unknown | P1 proposed | Pending; Unresolved |
| F-04 | none | 1A (L-5, C-4, M-5) | Cached user and fixed TTL (`:8`, `:12`) hide token expiry, account disablement or role change | Observed snapshot and TTL, Assumed that such state exists; Source-Checked | Medium | Unknown | P1 proposed | Pending; Unresolved |
| F-05 | none | 1A (L-6, C-5, M-3) | Expired entries are never deleted and no size bound exists; memory grows with distinct valid tokens (invalid tokens are not cached) | Observed retention, Inferred exhaustion; Source-Checked | High on growth, Low on exhaustion | Unknown | Disputed: P1 (moebot), P2 (larrynator, curlytron) | Pending; Unresolved |
| F-06 | none | 1A (L-7, C-6, M-6) | Raw bearer tokens are dictionary keys, retained after expiry; a memory or diagnostic dump could expose usable credentials | Observed raw keys, Inferred/Assumed exposure path; Source-Checked | Medium | Unknown | P2 proposed | Pending; Unresolved |
| F-07 | none | 1A (L-4, C-7, M-8) | Wall-clock expiry (`:5`, `:7`, `:12`); a backward step extends acceptance | Observed clock choice, Inferred effect; Source-Checked | High on mechanism | Unknown | P2 proposed | Pending; Unresolved |
| F-08 | none | 1A (L-8, C-8, M-7) | Same user object returned on every hit (`:8`, `:12-13`); caller mutation leaks into later requests | Observed aliasing, Assumed mutability and mutation; Source-Checked | High on aliasing, Low on impact | Unknown | P2 proposed | Pending; Unresolved |

## 1B: Core informed critique
- Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (3 of 3 received, no retries)
- New finding: C-B1 registered as F-09.

## 1C: Skipped
Shempomatic is not active.

## Adjudication and Materiality Lock

Proposal assessment, written before the rulings:
- **Cache removal.** Required property: no authentication that begins after a completed revocation succeeds. The apparent owner of token validity is the database; `CACHE` is a second copy of that decision which `revoke` does not maintain. Removal eliminates the copy, adds no coordination, and leaves one owner. Its cost is one lookup per authentication and full dependence on database availability, both unmeasured.
- **Retained cache with a generation guard.** It can contain F-02 in one event loop, but keeps the duplicate and adds coordination state. It does not cover F-03, F-04 or F-09, or a revocation that commits after a failed or cancelled call.
- **Shared store.** It addresses distribution only. It still needs ordered fills, invalidation from every revocation path, and a failure response.

| Ruling | Challenge | Decision and reason |
| --- | --- | --- |
| A1 | Select cache removal over a repaired cache | Accepted. Removal takes out the mechanism behind F-01 to F-08 in this module, and the amplification in F-09; no supplied evidence shows the cache is needed. F-04 also depends on what the lookup enforces, and removal does not cure lag in the lookup itself. |
| A2 | Lookup semantics must be an explicit release gate (moebot to larrynator) | Accepted. If the real lookup accepts revoked tokens or reads stale data, removal alone does not make revocation work. |
| A3 | Does database capacity gate the fix? larrynator and moebot want a check before rollout; curlytron says it must not keep the bypass in place | Revised. Capacity shapes how the fix is rolled out. An unknown or poor capacity result does not make the current code releasable; the options are then added capacity or a cache design that passes the retained-cache conditions. |
| A4 | F-05 priority P1 or P2 | P2. moebot withdrew P1 because exhaustion is unproven. High token turnover in long-lived processes would reopen it. |
| A5 | larrynator's F-02 bound of "slightly more than 3600 s" | Revised by its author to 3600 s + d, where d is the unbounded delay from completed revocation to the cache write. |
| A6 | `finally` in the guard covers all error paths | Rejected. A commit can land after cleanup. An ambiguous revocation must be reported as incomplete and retried until confirmed, repeating cleanup each time. Whether the client permits this is Unknown. |
| A7 | The generation guard is a sufficient fallback | Revised. Sufficient only in one event loop, with all revocations through this function, confirmed revocation, and a lookup that sees completed revocations (F-09). |
| A8 | A shared store resolves F-03 (curlytron, 1A) | Revised. It also needs F-02 ordering, invalidation from every revocation path, and fallback to the database or denial when invalidation state is unknown. |
| A9 | Closing F-01 on deployment (moebot) | Accepted. The fix is effective only when every process running the old code has exited. |
| A10 | `time.monotonic` fully fixes F-07 (all, 1A) | Revised. It applies only if the cache stays, callers passing `now` must be checked, and moebot's point about system suspend is an unverified recollection. |

**Lock: No Material Friction.** No open issue would benefit from another exchange. Remaining unknowns need facts from the owner or the real database, not debate, so Iteration 2 is skipped. Iteration 3 is required because F-01 is an unremediated P0 security flaw.

Registry after adjudication:

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A (L-1, C-1, M-1) | `revoke` changes only the database (`:15-16`); a live cache entry (`:6-8`, written at `:12`) keeps authenticating the token until fixed expiry, at most 3600 s after its write | Observed code path, Inferred security consequence; Source-Checked | High | Within module: established by authenticate, revoke, authenticate. Production: Unknown | P0 | Accepted; Action planned |
| F-02 | none | 1A (L-2, C-2, M-2) | A lookup suspended at `:9` with a pre-revocation result writes at `:12` after `revoke` completes, creating a fresh entry; defeats simple eviction | Observed unguarded write after await, Inferred interleaving; Source-Checked | High that code permits it; Medium on frequency | Unknown | P1 | Accepted, bound revised; Action planned |
| F-03 | none | 1A (L-3, C-3, M-4) | `CACHE` is process-local (`:3`), so local eviction misses other workers and out-of-band database revocations | Observed process-local state, Assumed multi-worker or out-of-band revocation; Source-Checked | High if either condition holds | Unknown | P1 | Accepted; Action planned |
| F-04 | none | 1A (L-5, C-4, M-5) | Cached user and fixed TTL (`:8`, `:12`) hide token expiry, account disablement or role change | Observed snapshot and TTL, Assumed that such state exists; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | none | 1A (L-6, C-5, M-3) | Expired entries are never deleted and no size bound exists; memory grows with distinct valid tokens (invalid tokens are not cached) | Observed retention, Inferred exhaustion; Source-Checked | High on growth, Low on exhaustion | Unknown | P2 (moebot P1 in 1A, withdrawn in 1B) | Accepted, priority revised; Action planned |
| F-06 | none | 1A (L-7, C-6, M-6) | Raw bearer tokens are dictionary keys, retained after expiry; a memory or diagnostic dump could expose usable credentials | Observed raw keys, Inferred/Assumed exposure path; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |
| F-07 | none | 1A (L-4, C-7, M-8) | Wall-clock expiry (`:5`, `:7`, `:12`); a backward step extends acceptance | Observed clock choice, Inferred effect; Source-Checked | High on mechanism | Unknown | P2 | Accepted; Action planned |
| F-08 | none | 1A (L-8, C-8, M-7) | Same user object returned on every hit (`:8`, `:12-13`); caller mutation leaks into later requests | Observed aliasing, Assumed mutability and mutation; Source-Checked | High on aliasing, Low on impact | Unknown | P2 | Accepted; Action planned |
| F-09 | F-02 | 1B (C-B1; same mechanism raised by moebot as a limit on the F-02 guard) | After `revoke` completes, a miss reads a lagging source at `:9` and `:12` stores the stale user for 3600 s; brief lag becomes up to an hour, and a generation guard does not stop it | Observed unconditional write, Assumed non-current reads; Source-Checked | High if reads can lag; Low that it applies | Unknown | P1 | Accepted; Action planned |

## 2: Skipped
No Material Friction; see the lock above.

## 3: Concrete remediation
- Packets: w/larrynator/packet-3.md, w/curlytron/packet-3.md, w/moebot/packet-3.md
- Replies: w/larrynator/reply-3.md, w/curlytron/reply-3.md, w/moebot/reply-3.md (3 of 3 received, no retries)
- New findings: none. All three support the final mechanism, priority and remediation for F-01 to F-09.
- A11, larrynator's patch: Accepted as Proposed. It implements A1 and keeps `now` as an ignored argument because callers are unknown.
- A12, curlytron's versioned profile cache. Assessment: validity stays with the database and stale fills cannot grant access, but it needs a status read per request and atomic versions, with no demonstrated need. Ruling: Revised to the preferred shape for any future cache, not selected now. larrynator and moebot were not asked about it.
- A13, curlytron's containment and closure steps: Accepted; merged with moebot's G6 and matrix D.
- A14, moebot's gates and matrices: Accepted, with two clarifications in the report: R4 needs fake state shared across processes, and G1 can change expected results only where recorded.

## Final synthesis
- Report: out/report.md. All nine IDs carried forward with dispositions; registry unchanged since adjudication.
