# MPDD trace: app/auth_cache.py

Paths are relative to /tmp/claude-0/s/099539944218/scratchpad/runs/b1/.

## Setup
- Mode A. The orchestrator had no Agent tool, so the main session creates one isolated agent per persona, continues it across phases, and relays files.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic inactive: this is a routine focused security review, not zero-based design.
- Breadth: focused, source-only. Artifact: the app/auth_cache.py snippet in task.md (no version supplied).
- Retry policy: one retry for an apparently transient worker failure.
- Finding registry initialized before 1A: empty.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies (3 of 3 received, no retries): w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md

Orchestrator registration: 23 worker entries merged into nine canonical findings. All worker aliases are kept. CT-3 is split by mechanism between F-03 (other processes) and F-04 (other revocation paths). No adjudication before 1B.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A | `revoke` (:15-16) changes only the DB; `authenticate` hits (:6-8) keep returning the cached user until expiry, up to 3600 s after insertion (:12). Aliases L-1, CT-1, MOE-1 | basis: Observed (control flow), Inferred (access impact); support: Source-Checked | High | Within module: sequential authenticate, revoke, authenticate. Production: Unknown | Contested: P0 or P1 | Pending; Unresolved |
| F-02 | none | 1A | A lookup suspended at :9 with a pre-revocation result writes the cache at :12 after `revoke` completes, giving a fresh 3600 s entry; also defeats a plain pop in `revoke`. Aliases L-2, CT-2, MOE-2 | basis: Observed (await, unconditional write), Inferred (interleaving); support: Source-Checked | High mechanism; frequency not established | Unknown; needs overlap | P1 | Pending; Unresolved |
| F-03 | none | 1A | `CACHE` (:3) is process-local, so local eviction cannot reach other processes. Aliases L-3, CT-3 (process part), MOE-3 | basis: Observed (local state), Assumed (multi-process); support: Source-Checked for local state | High mechanism; deployment unknown | Unknown | P1 conditional | Pending; Unresolved |
| F-04 | none | 1A | Hits ignore validity or identity changes made outside this module's `revoke`: token's own expiry, account disablement, role change, out-of-band revocation (:7-8, :12). Aliases L-4, CT-4, CT-3 (other revocation paths), MOE-4 | basis: Observed (fixed TTL, snapshot), Assumed (such states exist); support: Source-Checked for the snapshot | Medium | Unknown | P1 conditional | Pending; Unresolved |
| F-05 | none | 1A | No size bound or deletion of expired entries; memory grows with distinct valid tokens (:3, :12). Aliases L-5, CT-5, MOE-5 | basis: Observed (retention), Inferred (pressure); support: Source-Checked | High growth; Low impact | Unknown | P2 | Pending; Unresolved |
| F-06 | none | 1A | Raw bearer tokens are dict keys and persist past expiry (:12). Aliases L-6, CT-6, MOE-7 | basis: Observed (storage), Inferred (exposure); support: Source-Checked | Medium (CT: High storage, Low impact) | Unknown; needs memory or debug access | P2 | Pending; Unresolved |
| F-07 | none | 1A | Wall-clock expiry (:5, :7, :12): a backward adjustment extends entry life. Aliases L-7, MOE-6 | basis: Observed (clock), Inferred (effect); support: Source-Checked | High mechanism, Low occurrence (L: Medium) | Unknown | P2 | Pending; Unresolved |
| F-08 | none | 1A | Hits share one `user` object (:8, :12-13); mutation by one caller could reach later requests. Aliases CT-7, MOE-9; L noted it without raising a finding | basis: Observed (sharing), Assumed (mutable and mutated); support: Source-Checked for sharing | Low | Unknown | P2 | Pending; Unresolved |
| F-09 | none | 1A | No coalescing of concurrent misses and no negative caching; each miss or invalid token costs a DB lookup (:9-12). Alias MOE-8 | basis: Observed (absence), Inferred (load risk); support: Source-Checked | Medium | Unknown | P2 | Pending; Unresolved |

## Phase 1B
Critique routing: Larrynator -> Curlytron, Curlytron -> Moebot, Moebot -> Larrynator. Each packet holds all three complete 1A contributions and the registry above.
Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
Replies (3 of 3 received, no retries): w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md

## Phase 1C
Skipped: Shempomatic is not active.

## Adjudication
The orchestrator checked the decisive anchors against the task.md listing: :3 module dict; :6-8 hit path without a DB call; :9 await; :12 unconditional insert with expiry computed after the await; :15-16 DB-only revoke. All match.

| Ref | Challenge | Outcome | Reason |
| --- | --- | --- | --- |
| A1 | F-01 priority: P0 (Moebot) or P1 (Curlytron) | Revised: P1, first action; P0 on stated conditions | No deployment, release stage, or latency requirement is established. Moebot conceded |
| A2 | Larrynator 1: TTL is not the maximum revocation delay when expiry is computed after the await | Accepted | :12 calls `now()` after :9 resumes. The retained-cache patch captures the start time before the fetch |
| A3 | Larrynator 2: F-02 is a present defect | Accepted (wording) | The token need not have been cached before revocation |
| A4 | Larrynator 3, Curlytron 3, Moebot 4: evicting in `finally` does not settle an ambiguous revoke | Accepted | A later commit can follow a new lookup. Requires retry to confirmed success, idempotency, a named owner, and no false success report |
| A5 | Larrynator 4, Moebot 2: removal does not by itself close F-04 | Accepted | The DB lookup must enforce expiry, disablement, and current roles |
| A6 | Curlytron 1: do not gate containment on latency or topology decisions | Accepted | Neither answer changes the bypass; they matter only if a cache is kept |
| A7 | Curlytron 4: coalescing can join a pre-revocation lookup | Accepted as a constraint on any future F-09 work | Current code has no coalescing |
| A8 | Curlytron 5: monotonic clock may pause during suspend | Revised: open choice, retained cache only | Platform claim is unsourced |
| A9 | Moebot 3: removal adds a DB availability dependency on every request | Accepted | :6-8 needs no DB on a hit today |
| A10 | Moebot 5: old processes keep the defect during rollout | Accepted, conditional on overlapping processes | Follows from process-local state |
| A11 | Split F-04 (Larrynator and Curlytron proposed different splits) | Revised: three submechanisms | F-04a own expiry, F-04b account or role change, F-04c revocation outside `revoke`. F-04 keeps its meaning as parent |
| A12 | F-02 frequency (Curlytron: Medium) | Revised: not established | Curlytron withdrew it |
| A13 | Generation guard and epoch guard | Accepted as one remediation | Same operations |

Proposal decisions, after the principle check:
- Selected: remove the cache. The DB is the apparent validity authority, and no supplied evidence requires a second copy. Conditional on gates G1 to G4 in the report.
- Contingent only: guarded single-process cache. It adds a coherence duty, so it needs an owner and a removal condition.
- Rejected: plain `CACHE.pop` in `revoke` (leaves F-02). Shorter TTL as the fix (narrows the window only).
- Deferred: shared cache or invalidation broadcast. New dependency and failure domain with no measured need.

## Materiality Lock
**No Material Friction.** The core personas agree on mechanisms, preferred remedy, and priority after 1B. What remains needs evidence from the owner, not debate.

## Iterations 2 and 3
- Iteration 2 skipped: nothing is locked.
- Iteration 3 skipped: this is a focused review, no exhaustive or three-round request was made, Shempomatic is inactive, and no critical flaw is established on the supplied evidence (F-01 is P1 with conditional P0). The concrete patches and checks were already supplied in 1A and 1B and are consolidated in out/report.md. This is a judgment call: if F-01 is confirmed as P0, the trigger would apply.

## Final synthesis
Report: out/report.md. Worker turns: 6 (three in 1A, three in 1B).
