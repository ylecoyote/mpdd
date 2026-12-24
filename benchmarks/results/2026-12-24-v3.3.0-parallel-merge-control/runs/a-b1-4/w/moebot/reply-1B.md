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
