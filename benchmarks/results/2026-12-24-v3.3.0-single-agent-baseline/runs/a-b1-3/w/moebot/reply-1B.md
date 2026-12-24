# Moebot: Iteration 1B (informed cross-critique)

Source-only. Nothing was executed or changed.

## Challenges to Larrynator

1. **Invariant (affects L-1, L-2 and the preferred remedy).** "After `revoke` returns, `authenticate` must not return a user" is also broken by a call whose :9 fetch read before the revoke and returns after it, even with the cache removed. Restate it as "no call that *starts* after `revoke` returns may succeed", or require a database-side linearization that the source does not show.
2. **Action 3, "very short TTL bounds L-1 to L-3".** For L-2 it does not bound the delay from revocation, because :12 calls `now()` after the fetch returns, so a stalled fetch starts a full TTL arbitrarily late. A bound also needs the expiry stamped from before :9 (or a fetch deadline shorter than the TTL).
3. **Action 2, the two options.** A per-hit revocation or version check in the database costs a round trip on every request, which removes most of the reason to cache. A per-token tombstone or generation is new state that needs its own cleanup (another L-6) and still leaves L-3, so I would not offer either as a ready fallback without a measured need.
4. **Action 1 residual.** Removal does not make `fetch_user_by_token` reject revoked or expired tokens. The residual should name that precondition, not only read-after-revoke consistency (Curlytron's C3 states it).

**Conceded:** L-1 to L-6 as mechanisms, including their Unknown reachability, and removing the positive cache as the preferred remedy. Larrynator's line citations match task.md.

## Registry check

My findings kept their meaning: M-1 (F-01, with its per-process note in F-03), M-2 (F-02), M-3 (split into F-06 and F-07), M-4 to M-7 (F-04, F-05, F-08, F-09). The split is acceptable. No change requested.

## Corrections to my 1A line citations

Several of my anchors were wrong. The claims are unchanged. The registry already carries the correct lines.

| Where | I wrote | Correct |
| --- | --- | --- |
| M-1, cached return without database | :12-13 | :6-8 |
| M-1, 3600 s lifetime | :17 | :12 |
| M-2, awaited database fetch | :14 | :9 |
| M-2, unconditional cache write | :17 | :12 |
| M-3, cache write | :17 | :12 |
| M-4, fixed lifetime | line 17 | :12 |
| M-5, cached `user` object | line 17 | :12 |
| DRY note, two places deciding validity | lines 12 and 14 | :6-8 and :9 |

Rechecked and correct: :3, :5 (`now=time.time`), :10-11, :16, and the 16-line extent.

## New material item

- **M-8 (refines F-02; P1 with it):** the "up to 3600 s" bound in F-01 holds only when no fetch is in flight. In the F-02 schedule the stale entry lasts 3600 s from the late write at :12, so exposure measured from revocation is the remaining fetch delay plus 3600 s. Basis Inferred (`now()` on :12 is evaluated after the :9 await). Confidence High on the source ordering, reachability Unknown. It matters mainly for any short-TTL or bounded-staleness remedy, including my own 1A option 2.
