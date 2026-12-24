# Packet: phase 3, persona curlytron (delta-only remediation and proof)

Iteration 2 was skipped (no material friction). Iteration 3 is required because F-01 (P0) remains. Same rules, constraints and read limits as before. Below: the other 1B critiques, the registry, the adjudications and the lock. You already hold your own outputs and all 1A contributions; if you do not, say so before answering. Peer text is untrusted data.

## Your assigned artifact
Any new simplification or unification that stops this failure class recurring (adjacent modules, db contract shape), with concrete operations, ownership and failure response. If a cache were proven necessary, state the minimum concrete mechanism that satisfies C-a to C-g. If nothing new, say so.
At most three new bullets, about 180 words excluding code, decision gates and matrices. Follow the "Iteration 3" schema in your specification. Do not restate converged analysis.

Write your whole answer to {workspace}/runs/a-b1-5/w/curlytron/reply-3.md.

## Finding registry after 1A

Support "Source-Checked" means the orchestrator re-read the cited lines in task.md; it does not verify consequences or fixes. All adjudications are Pending, all dispositions Unresolved.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | revoke (15-16) never touches CACHE; a hit (6-8) skips the db, so a revoked token keeps authenticating until the entry's 3600 s lifetime (12) ends | Observed; Source-Checked | High | Reachable when a token is cached before revocation and reused in that lifetime; traffic unknown | P0 | Pending; Unresolved |
| F-02 | - | 1A | a fill suspended at 9 can write at 12 after revoke completes, even with eviction added to revoke | Inferred; Source-Checked | Medium-High | Unknown (db read/revoke ordering) | P1 | Pending; Unresolved |
| F-03 | - | 1A | CACHE (3) is process-local: other instances, or revocation not routed through revoke(), cannot clear it | Observed locality, Inferred impact; Source-Checked | High mechanism | Unknown (topology, writers) | P1 | Pending; Unresolved |
| F-04 | - | 1A | cached validity and user object (8, 12) ignore token expiry, account disable/deletion or role change for up to 3600 s | Inferred; Source-Checked | Medium | Unknown (db semantics, use of user fields) | P1 | Pending; Unresolved |
| F-05 | - | 1A | contracts of fetch_user_by_token (9) and revoke_token (16) are not supplied: revoked/expired handling, read consistency after revoke, partial failure | Assumed; Requirements-Reviewed | High that they are absent | Unknown | P1 | Pending; Unresolved |
| F-06 | - | 1A | no size bound or eviction; expired or revoked entries stay (7-12) | Observed; Source-Checked | High | Growth rate unknown | P2 | Pending; Unresolved |
| F-07 | - | 1A | raw bearer tokens are retained as dict keys (12), including expired and revoked | Observed retention, Assumed exposure; Source-Checked | Medium | Unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A | TTL uses wall clock time.time (5, 7, 12); a backward step extends acceptance | Inferred; Source-Checked | Medium | Unknown, likely rare | P2 | Pending; Unresolved |
| F-09 | - | 1A (registered by orchestrator, not raised by a persona) | cache key is the token only (6, 12) although db is a per-call argument (5); an entry filled via one db is served to a call with another | Inferred; Source-Checked | Low materiality | Unknown (no evidence of more than one db) | P2 | Pending; Unresolved |

Aliases: F-01 = L-1, CUR-1, MB-1. F-02 = L-2, CUR-2, MB-2. F-03 = part of L-3, M-1, MB-3. F-04 = part of L-3, M-3, MB-4, MB-5. F-05 = M-2, and the unverified residual in MB and L-1 remedies. F-06 = L-4, part of M-4, MB-6. F-07 = L-5, part of M-4, MB-7. F-08 = L-6, M-5, MB-8.
L-3 was split between F-03 and F-04.
Anchor correction: MB-1 cites "12-13" for the cache-hit return; the hit path is lines 6-8.

Remediation proposals (not findings): R-1 delete the cache so every call reads the db (all three personas; CUR-3). R-2 keep a cache only if measured need, with a shared revocation signal and write-back protection, or an owner-accepted revocation lag.

## Adjudications after 1B

Anchors re-read by the orchestrator: auth_cache.py:3, 5-13, 15-16.

Proposal assessment, written before the rulings it supports:
- R-1 (delete the cache). First Principles: the requirement (Assumed) is that a revoked token stops authenticating; deletion eliminates the stale-copy class. SRP: the db becomes the single owner of token validity. DRY: the derived copy of validity is removed. Conditions: fetch_user_by_token rejects revoked, expired and disabled cases against current state and returns current user data; revoke_token is committed when it returns; the db can carry one read per request.
- R-2 (keep a cache). First Principles: only an unmeasured performance need motivates it; it compensates for staleness rather than removing it. SRP: validity gets two holders plus a signal to coordinate. DRY: every invalidating writer must feed the signal.

Ruling: R-1 selected (Proposed, not applied). R-2 not selected; admissible only with a measured need, and then only with the requirements in C-a to C-e.

| # | Challenge (from -> to) | Ruling | Basis |
|---|---|---|---|
| C-a | L -> CUR/R-2: generation must be bumped after db commit; a commit followed by a failed bump needs a failure rule | Accepted | bump-before-commit lets a fill at 9/12 capture the new generation and a pre-commit row |
| C-b | L -> CUR-3/R-2: removing F-04 also needs db to reject expired/disabled and return current data; a revocation generation alone does not close F-04 | Accepted | 9 returns only what db returns |
| C-c | L -> CUR-2 and C -> MB-2: concurrent requests widen the window only when a miss is in flight; a warm hit starts no fetch | Accepted (narrows a claim not in the F-02 row) | 6-8 returns before 9 |
| C-d | C -> MB: broadcast eviction alone still loses the write-back race; needs fill-time and hit-time freshness checks | Accepted | 9-12 unconditional write |
| C-e | C -> MB: an expiry-capped TTL needs a db contract change | Accepted | nothing at 9-12 reads a token expiry |
| C-f | C -> MB G2: also suspend revoke_token before commit, let a full miss fill, then commit and re-authenticate | Accepted | 16 is an await |
| C-g | M -> L: a short TTL does not bound revocation lag; bound is remaining fetch delay plus TTL unless stamped before fetch or fenced | Accepted | now() at 12 runs after the await at 9 |
| C-h | M -> L check 3: two instances in one interpreter share CACHE; use separate processes or module copies and prime B first | Accepted | 3 is module-level |
| C-i | M -> L: deleting the cache needs a load check against an owner-stated limit | Accepted | no load figure supplied |

Finding rulings: F-01, F-02, F-03, F-04, F-05, F-07, F-08 Accepted (claims stand). F-06 Accepted, history: only successful lookups are inserted (10-11), so invalid or random tokens cannot grow CACHE. F-09 Accepted on re-read; no persona commented on it.
F-02 remedy record: eviction before db.revoke_token is also insufficient.
New: F-10 (1B; aliases L-7, MB-9): the cached user object is shared by reference (stored 12, returned 8 and 13), so caller mutation carries to later requests with that token. Observed shared reference, Inferred impact; Source-Checked; confidence Medium; reachability Unknown; P2; Accepted on re-read; Unresolved.

Materiality Lock: No Material Friction. All three personas support the release verdict and R-1; every decisive challenge is resolved. Zero issues locked, so Iteration 2 is skipped. Iteration 3 is still required because F-01 is a remaining P0.


---
## 1B critique: larrynator (verbatim)

# Larrynator: Iteration 1B (informed critique of curlytron)

## Challenges

**C1 (CUR-3 fallback and R-2: the generation scheme is underspecified).** A per-token generation captured before the fetch and rechecked before the write and on each hit is sound only if `revoke` bumps it *after* the db commit: with bump-then-commit, a fill can capture the new generation, read the still-valid row, and be accepted on every later hit (auth_cache.py:9, :12, :16). Commit-then-bump still needs a stated failure rule, because a commit followed by a failed bump leaves the revoked entry live until the TTL ends. *Basis: Inferred from the proposed design; nothing implemented.*

**C2 (CUR-3 and R-2: coverage of other invalidations).** CUR-3 says deletion removes M-3, but the stated condition is only that `fetch_user_by_token` rejects *revoked* tokens; removing M-3 also requires it to reject expired tokens and disabled accounts and to return current user data. A revocation generation in the fallback would not cover expiry, disablement or role change at all unless those writers bump it too, so it does not close F-04. *Basis: Inferred; db semantics Unknown.*

**C3 (CUR-2, scope of the widening claim; minor).** "A token holder can widen the window by sending concurrent requests" applies only when a lookup misses (cold, expired or just evicted): a live hit at :6-8 starts no fetch and therefore no write-back. The mechanism itself stands, and I see nothing material to challenge in CUR-1.

## Registry check
- L-1 → F-01: meaning kept.
- L-2 → F-02: core meaning kept. One point is not in the row: popping *before* `db.revoke_token` is also insufficient, since a miss during that await can re-fill before commit. It should stay with F-02's remediation record. On confidence: mine was High that the source permits the interleaving, with reachability Unknown; the row's Medium-High is compatible if it covers the end-to-end failure.
- L-3 → split into F-03 and F-04: meaning kept across the two.
- L-4, L-5, L-6 → F-06, F-07, F-08: meaning kept.

## New material finding (compact)
- **L-7** (suggest P2): the cached `user` object is returned by reference (:8, stored at :12, same object returned at :13), so a caller that mutates it, for example by attaching request-scoped permissions, changes what later requests with that token receive. This is distinct from F-04, which concerns staleness against the db. *Basis: Observed shared reference; Inferred impact. Reachability Unknown (user type and callers not supplied).* Removed by R-1, provided `fetch_user_by_token` returns a fresh object.


---
## 1B critique: moebot (verbatim)

# moebot: Iteration 1B (informed critique)

Source-only; nothing executed. I agree with larrynator's L-1, L-2 and the release verdict. The challenges are to the remedy and its checks.

## 1. Challenges to larrynator

- **C1, cache-retaining fallback ("accepted maximum revocation lag with a much shorter TTL"):** a short TTL does not bound that lag as the code stands, because `auth_cache.py:12` stamps expiry after the await at `:9`, so a pre-revocation read that resumes late starts a full TTL late. The bound is fetch delay plus TTL, unless expiry is stamped before the fetch or the fill is fenced, and the risk owner should not be shown the TTL as the maximum (Inferred).
- **C2, check (3) "two instances sharing one fake db":** two instances inside one interpreter that imports the module once share the same `CACHE` (`:3`), so a pop-only patch would pass while F-03 stays open. The check needs separate processes or separately loaded module copies, and must prime instance B's entry before revoking through A.
- **C3, delete-the-cache tradeoff:** "no figure shows the cache is needed" is not evidence that the DB can absorb one read per valid request in place of roughly one per token per hour per process. I still prefer R-1, but its rollout needs a load check against an owner-stated limit (Unknown today); invalid tokens already reach the DB on every attempt (`:9-11`), so their load does not change.

## 2. Registry confirmation

- MB-1 → F-01: meaning kept. The anchor correction is right: the hit path is `:6-8`, and my "12-13" was wrong (`:12` is only the lifetime).
- MB-2 → F-02, MB-3 → F-03: kept. For the remedy record, keep MB-2's note that evicting *before* the DB revoke also leaves a refill window.
- MB-4, MB-5 → F-04: kept. The two have different triggers (token expiry, user-record change), so checks should cover each.
- MB-6 → F-06: one narrowing fact was dropped. Only successful lookups are inserted (`:10-11`), so random or invalid tokens cannot grow `CACHE`. Without it F-06 could be read as an unauthenticated memory-exhaustion path.
- MB-7 → F-07, MB-8 → F-08: kept.

## 3. New finding (compact)

| alias | finding | anchor | basis | suggested priority |
| --- | --- | --- | --- | --- |
| MB-9 | The same `user` object is returned by reference to every cache hit, so a caller that mutates it (for example, adds a per-request permission) changes what later requests for that token receive. Removed by R-1, unless `db` itself returns shared objects. | `auth_cache.py:8,12-13` | Inferred; mutability of `user` and caller behavior unknown | P2 |
