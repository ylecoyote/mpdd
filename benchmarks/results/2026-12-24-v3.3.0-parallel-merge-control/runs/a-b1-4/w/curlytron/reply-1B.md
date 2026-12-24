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
