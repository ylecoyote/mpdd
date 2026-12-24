# Packet: phase 3 (delta-only remediation and checks) - Moebot

Same review contract, constraints and permitted reads as packet-1A.md. Do not execute code or apply changes. Iteration 2 was skipped (No Material Friction).

## Your assigned artifact
New regression, concurrency, rollout and artifact checks / requirement decisions, split into Decision Gates (release blockers) and Later Hardening. For each gate give decision, claim, method, acceptance criterion, evidence status, expected value, consequence of failure; matrices with explicit cell IDs, counts and trials. Every finding that can block release must be traced to a case that would fail if its mechanism occurred.
At most three new bullets, targeting 180 words excluding code and decision gates/matrices. Only new detail; do not restate converged analysis. Submit any new material finding compactly.

Write your reply to {workspace}/runs/a-b1-4/w/moebot/reply-3.md

Your own 1A output is in your folder; the full 1A contributions of all three were in your packet-1B.md (file {workspace}/runs/a-b1-4/w/moebot/packet-1B.md). Below: the other context added since.

## Registry after 1A (orchestrator priorities; challenges not yet ruled)
Line numbers count "import time" as 1. Moebot's 1A mixes these with task.md line numbers (its ":11-13" is snippet :6-8, its ":17" is snippet :12, ":12-13" is :7-8/:12); the registry uses snippet numbering. Mechanisms are unchanged.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A (L-1, CUR-1, M-1) | revoke (:15-16) never invalidates CACHE; a hit (:6-8) returns the user without db, up to 3600 s after fill (:12) | Observed code path, Inferred runtime; Unreviewed | High | single process, after one prior use; production callers unknown | P0 | Pending / Unresolved |
| F-02 | - | 1A (L-2, CUR-2 chain A, M-2) | fetch in flight at :9 reads pre-revoke state, resumes after revoke (and any eviction) and writes a fresh entry at :12; evicting before the await at :16 is also refillable | Inferred; Unreviewed | High not prevented by source, Medium practical | Unknown (timing, db semantics) | P1 | Pending / Unresolved |
| F-03 | - | 1A (L-3, CUR-2 chain B, M-3) | per-process CACHE (:3): other workers/replicas and direct db revocations never invalidate it | Observed process-local, Assumed deployment/writers; Unreviewed | High mechanism | Unknown | P1 | Pending / Unresolved |
| F-04 | - | 1A (L-4, CUR-4, M-6) | flat 3600 s lifetime ignores any token expiry | Assumed expiry semantics; Unreviewed | Low-Medium | Unknown | P1 | Pending / Unresolved |
| F-05 | - | 1A (L-5, CUR-5, M-6) | cached user snapshot hides disable, deletion, role or permission change up to 3600 s | Inferred; Unreviewed | Medium | Unknown (user contents) | P1 | Pending / Unresolved |
| F-06 | - | 1A (L-6, CUR-6, M-4) | no size bound or sweep; expired entries remain unless the same token refetches successfully | Observed no eviction, Inferred impact; Unreviewed | High mechanism, Low impact | depends on valid-token issuance | P2 | Pending / Unresolved |
| F-07 | - | 1A (L-7, CUR-7, M-7) | raw bearer tokens retained as dict keys past expiry/revocation | Observed retention, Assumed exposure; Unreviewed | Low-Medium | needs separate memory/debug disclosure | P2 | Pending / Unresolved |
| F-08 | - | 1A (L-8, CUR-8, M-8) | wall-clock time.time (:5,:7,:12); backward step extends entries | Inferred; Unreviewed | Medium | Unknown | P2 | Pending / Unresolved |
| F-09 | - | 1A (M-5) | no negative caching, single-flight or visible throttle (:9-11); unknown tokens and concurrent misses each query db | Inferred; Unreviewed | Medium-Low | upstream limits unknown | P2 | Pending / Unresolved |
| F-10 | - | 1A (M limits, CUR-3 assumption, L-3) | db.fetch_user_by_token may not reject revoked/expired tokens authoritatively (lagging replica or own cache), which would defeat cache removal | Assumed; Unreviewed | Low (no evidence either way) | Unknown (db not supplied) | P1 | Pending / Unresolved |


## Adjudication after 1B
Anchors re-read by the orchestrator in task.md (snippet numbering): :3 module dict; :6-8 hit returns without db; :9 await then :12 unconditional 3600 s write; :9-11 invalid tokens query db and are not cached; :15-16 revoke only calls db. Code-path claims are now Source-Checked. Runtime consequences stay Inferred; nothing was executed.

Principle assessment (written before the rulings it supports):
- Delete the cache vs. keep it. First Principles: the requirement is that revoked tokens stop working; a second copy of validity is what creates F-01/F-02/F-03, and no latency requirement was supplied. SRP: db becomes the only owner of validity. DRY: one validity rule. Cost: a db lookup on every request, capacity unknown.
- Generation fence, eviction, shared invalidation: compensate for the copy, add state and coordination, and leave validity split. Acceptable only as recorded containment.
- Profile cache plus per-request validity check: needs a db operation not in the source, keeps user state in two places, no evidence of savings.
- Negative cache or single-flight: add validity-adjacent state with no load requirement.

| Challenge | Ruling | Basis and effect |
| --- | --- | --- |
| LC-1 deletion removes F-04/F-05 only if fetch enforces expiry and returns current user | Accepted | fetch semantics not supplied. Removal of F-04/F-05 is conditional on F-10 |
| LC-2 profile cache not selected without evidence | Accepted | see assessment |
| C3 profile cache as the choice "if a cache is required" | Revised | kept only as a contingent option needing a validity-only db operation and measured saving |
| LC-3 generation fence conditions (capture before :9; bump and evict after :16 in finally) and its new state | Accepted | containment only |
| LC-4 guarantee covers calls started after revoke returns | Accepted | a read before commit can still be honoured once; gate wording changed |
| MC-1 deletion needs capacity and fail-closed gate | Accepted | gate added. Source has no try/except, so lookup errors propagate |
| MC-2 shared fence needs owner, staleness bound, channel-down behaviour | Accepted | |
| MC-3 / M-9 eviction after await skipped on raise or cancel | Accepted | registered F-11, constraint on any cache-keeping fix |
| MC-4 fake-db checks can pass while real read path is stale | Accepted | real-read-path check added |
| C1 cache removal does not worsen invalid-token floods | Accepted | F-09 Revised: impact of removal is more valid-token lookups only |
| C2 / CUR-9 single-flight can hand pre-revocation result to post-revocation callers | Accepted | registered F-12 (proposal risk); negative cache and single-flight rejected as part of the fix |
| C4 F-10 is P1 with a release gate, not an established blocker | Accepted | Moebot concurred |

Finding adjudication: F-01, F-02, F-03, F-06, F-07, F-08 Accepted. F-04, F-05 Revised (cache-removal remedy conditional on F-10). F-09 Revised (C1). F-10, F-11, F-12 Accepted as stated (unknown / constraint / proposal risk). F-04 history: the fixed lifetime at :12 is Observed; that tokens expire is Assumed.

New registry rows:
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-11 | F-01 | 1B (M-9, LC-3) | eviction placed only after a successful await at :16 is skipped on raise or cancellation, though revocation may have committed | Inferred; Source-Checked for code path | Medium | only for a cache-keeping fix; db commit semantics unknown | P1 | Accepted |
| F-12 | F-09 | 1B (CUR-9) | naive single-flight on :9 would share a pre-revocation result with callers arriving after revoke | Inferred; Source-Checked | High for naive coalescing | not in current source | P2 | Accepted |

## Materiality Lock
No Material Friction. All three concede F-01, F-02 and deletion as first choice; the one open choice (whether load forces a cache) needs evidence, not debate. Iteration 2 skipped. Iteration 3 runs: a P0 security flaw (F-01) remains.


## All 1B critiques

### 1B critique: larrynator

# Larrynator: Iteration 1B (cross-critique of Curlytron)

Source only, nothing executed or changed. Lines are numbered from `import time` = 1.

## Challenges to Curlytron

**LC-1, "removes CUR-4 to CUR-7" (CUR-3).** CUR-4 and CUR-5 disappear only if `fetch_user_by_token` enforces token expiry and returns current user state from an authoritative read (F-10), so their removal is conditional, not established by deleting `:3`, `:6-8`, `:12`. F-06, F-07 (this dict only) and F-08 do go unconditionally.

**LC-2, profile cache plus per-request validity check (CUR-3, "if a cache is proven necessary").** This needs a validity-only `db` operation that the source does not show, keeps the dict and its F-06/F-07 costs, leaves the profile stale (F-05), and saves nothing unless that check is measurably cheaper than the fetch; I would not select it without that evidence.
- First Principles: it keeps a latency mechanism with no demonstrated latency requirement. SRP: `db` owns validity, but user state is still held in two places. DRY: the user/role data remains duplicated.

**LC-3, per-token generation check (CUR-3).** It closes the single-process fill race only if revoke bumps the generation and evicts after the `await` at `:16`, in a `finally` (a revoke can commit and then raise or be cancelled), and authenticate captures the generation before `:9`. The generation map is also new per-token state with its own growth and lifetime rule, which CUR-3 does not state.
- First Principles: compensates for the duplicate authority instead of removing it. SRP: ordering becomes a second responsibility of this module. DRY: the validity rule stays split. Acceptable only as recorded containment, with deletion of the cache as the retained structural alternative.

**LC-4, scope of the guarantee (CUR-3).** Concession with a boundary: deletion closes CUR-1/CUR-2's lasting window, but a request already in flight whose read preceded the commit can still be accepted once after `revoke` returns. State the gate as "calls started after revoke returns are rejected", so nobody reads removal as cancelling in-flight requests.

I concede CUR-1, CUR-2 (both chains) and the preference for deletion; no dispute there.

## Registry fidelity

Meanings of L-1 to L-8 are preserved. One change to report: F-04 is registered as Assumed / Low-Medium, while L-4 said Inferred / Medium. I accept the registered value, because whether tokens expire at all is an assumption; the "cache ignores it" half is Observed at `:12`. The same LC-4 boundary applies to my own L-3 remediation.

## Priorities

- F-01 P0: support.
- F-02 P1: support. It is not live independently of F-01 today, but if the fix retains any cache, the F-02 interleaving check must be a release gate for that fix.
- F-03, F-05 P1: support.
- F-04, F-10 P1: support as gated unknowns, not established defects. The F-10 gate (does the fetch reject revoked and expired tokens authoritatively?) decides whether cache deletion is sufficient.
- F-06 to F-09 P2: support. On F-09: invalid tokens already reach `db` on every call (`:9-11`), so the current cache gives no protection against random-token floods and F-09 is not an argument for keeping it. Cache removal does add lookups for valid tokens; capacity is unknown.

## New material findings

None. The revoke partial-failure case in LC-3 is a condition on a proposed patch, not a defect in the current source (Inferred).


### 1B critique: curlytron

# Curlytron, Iteration 1B (critique of Moebot)

Source-only. Nothing executed or changed. Lines use snippet numbering.

## Challenges to Moebot

- **C1, load path (M-5 / F-09):** Invalid tokens already reach the database today (:9-11), so removing the positive cache does not worsen a random-token flood. Negative caching would add new token-keyed state that an attacker can grow, so keep any throttle upstream of `authenticate`, if limits prove to be missing.
- **C2, single-flight hazard (M-5 / F-09):** Coalescing concurrent misses is not a free load fix: a request arriving after `revoke` returns could join a lookup started before it and receive the pre-revocation user. That recreates the F-02 class with no `CACHE` at all.
  - *Principle check, adding negative cache or single-flight:* First Principles: no requirement or load evidence calls for either, and they compensate for an unmeasured cost. SRP: both put validity-adjacent state back outside the database. DRY: a second, time-shifted copy of the validity answer. I would not include either in the fix.
- **C3, "if a cache is required" (Moebot recommended direction):** Do not choose between a lossy short TTL and cross-process invalidation yet: cache only profile data keyed by user identity and keep the token-validity check authoritative on every request. This needs `db` to expose validity separately, which is not shown (Assumed), and permissions or disabled state must stay on the authoritative side.
- **C4, unfiltered fetch as "separate P0" (Moebot Limits / F-10):** Nothing supplied shows `fetch_user_by_token` accepts revoked tokens, so this is not an established blocker. Keep F-10 at P1 and hold release on it with a gate, because it decides whether cache removal fixes anything.

## Concessions
- Cache removal (Moebot's direction and CUR-3) stands. F-04 and F-05 are only removed if the fetch also rejects expired tokens and disabled users and returns current user data, so "most of M-6" is the right hedge.
- M-3's restart point holds and is useful containment: restarting every process clears the in-memory entries (:3). It does not fix the code, and entries refill.
- Moebot's decision question is the right one. I have no dispute with it.

## Registry confirmation
- F-01 to F-08 keep the meaning of CUR-1, CUR-2 (chains A and B) and CUR-4 to CUR-8. The CUR-3 assumption is carried as F-10.
- F-07: registry confidence Low-Medium with "Assumed exposure" is narrower than my Medium and "Observed". I accept it, since only the retention is observed.

## Priorities
- Support F-01 P0; F-02, F-03 and F-10 P1; F-06 to F-09 P2.
- F-02 and F-10 should be release gates on the F-01 fix: an eviction-only patch must not close F-01.
- F-04 and F-05 at P1 are acceptable while their premises (token expiry, user contents) are unknown.

## New material finding
| Alias | Mechanism | Basis | Confidence | Suggested priority |
| --- | --- | --- | --- | --- |
| CUR-9 | Proposal risk: single-flight added to address F-09 would let post-revocation callers share a pre-revocation in-flight result (:9). Not present in the current source. | Inferred | High for naive coalescing | P2 |


### 1B critique: moebot

# Moebot: Iteration 1B (critique of Larrynator)

Source-only; nothing executed or changed. Snippet numbering (`import time` = 1).

## Challenges to Larrynator

- **MC-1 (L-3 remedy, cost of deletion):** "Removes L-1, L-2 and L-3" holds for the staleness mechanisms, but deleting `:6-8`/`:12` also sends every authentication to `db`, and a `db` outage then rejects tokens that the cache would have served. "No load requirement was supplied" does not show the database can absorb this, so keep deletion as first choice but gate rollout on measured or stated auth request rate, `db` headroom and fail-closed behaviour on lookup errors.
- **MC-2 (L-3 fallback, shared fence):** A "shared invalidation/version mechanism" is not a cheap alternative: checking it on each hit costs a round trip much like the lookup it replaces, while pushing invalidations can miss a partitioned or restarting replica and fail open. It should be acceptable only with a named owner, a bounded staleness limit and defined behaviour when the channel is down.
- **MC-3 (invariant boundary):** The invariant starts "once `revoke` has returned successfully", which says nothing about a `revoke` that commits and then raises, times out or is cancelled at `:16`. A `CACHE.pop` placed after that await would be skipped, so any cache-keeping fix must cover this path and proposed checks 1-2 do not.
- **MC-4 (proposed checks):** Checks 1 and 2 against a fake `db` can pass while a lagging replica or `db`-side cache still accepts revoked tokens (F-10). Add a check against the real read path used by `fetch_user_by_token`.

**Conceded:** L-1 and L-2 stand, including that popping before the await is refillable. L-3 is correctly conditional on deployment. L-4 to L-8 need no challenge.

## Remediation Principle Check (cache deletion versus shared fence)
- **First Principles:** the requirement is that revoked tokens stop working. Deletion removes the stale-copy failure class; a fence coordinates the copy.
- **SRP:** after deletion `db` alone owns validity; a fence adds a second component that can decide, or fail to decide, that a token is dead.
- **DRY:** deletion leaves one validity rule. A fence keeps two copies and a synchronization rule.
- **Position:** prefer deletion, with the MC-1 capacity gate. The unknown is whether load requires a cache.

## Registry check (my findings)
- **Anchors:** the orchestrator's correction is right. My 1A used wrong numbers in places (":11-13" should be :6-8, ":17" should be :12, ":12-13" should be :7-8/:12). Snippet numbering governs; mechanisms are unchanged.
- **Meaning:** kept. M-6 is split into F-04 and F-05, which I accept. F-04 at Low-Medium is fair, since token expiry is wholly Assumed.
- **F-10:** my 1A called an unfiltered `db` lookup "a separate P0 outside this file". I accept P1 while unestablished, provided a Decision Gate holds release until it is answered.
- **Correction to my own 1A:** "eliminates ... most of M-6" assumed `db` rejects expired and revoked tokens and returns current user state. Without F-10 answered, that is unproven.

## Priorities
- **F-01 P0:** support.
- **F-02 P1:** support, but any F-01 fix that keeps a cache must pass the interleaving check before release.
- **F-03, F-04, F-05 P1:** support, each held by a gate on deployment/writers, expiry semantics and `user` contents.
- **F-06 to F-09 P2:** support. All except F-09 disappear with deletion. F-09 remains and matters more, because every request then reaches `db` (MC-1).

## New material finding (compact)
- **M-9 (Inferred, Medium; suggested P1, remediation constraint on F-01):** if a cache is kept, eviction placed only after a successful `await db.revoke_token` (`:16`) is skipped on exception or cancellation, even when the revocation may already have committed. `db` commit semantics are unknown. Cache deletion makes this moot.

