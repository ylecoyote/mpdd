# Larrynator: Iteration 1B

## 1. Challenges to Curlytron

- **C3, "Removed by C3" for C4 and C5:** the stated precondition covers revoked tokens only. Deleting the cache closes C4 only if `fetch_user_by_token` (:9) also rejects expired tokens, and closes C5 only if it returns current account and role state. Both are Unknown, so the precondition should name all three.
- **C3, fallback (cache the profile, check revocation and expiry on each request):** the artifact shows no such `db` operation, this still costs a store round trip per request, and a token-keyed profile cache would leave C6 and C7 in place. It is an unevaluated new design, not a ready fallback.
- **C1, "keep it warm":** a hit (:7-8) does not write, so use never extends an entry past the 3600 s set at :12. The post-revocation window is bounded by the entry's remaining lifetime (C2's late write aside), and "warm" should not be read as sliding expiry.
- **C4 and C5 at P1:** both depend wholly on unknown database or `user` semantics. I support the registry's P2.

**Conceded:** C1's mechanism and P0, C2's mechanism and its point about pop ordering, and C3 as the preferred remedy. They match my L-1, L-2 and recommendation 1. Agreement is not independent verification.

## 2. Registry check on my findings

- **F-01, F-03, F-05, F-06:** meaning kept.
- **F-02:** kept, with two changes. "Eviction alone does not close it" should also keep that evicting only *before* :16 lets a concurrent miss refill the cache. Confidence is Medium where I said High that the source permits the interleaving. I accept Medium for the outcome, which depends on database semantics.
- **F-04:** confidence moved from my Medium to Low-Medium, and I suggested P1/P2 against P2. I accept both.
- **F-07, F-08, F-09:** these did not come from my 1A.

## 3. Citation re-check

All my 1A citations (:3, :6-8, :9, :10-12, :12, :15-16, :16) match the block. No correction.

For adjudication: several of Moebot's anchors are off, apparently using task.md file line numbers. Its :12-13 should be :7-8, its :14 should be :9, and its :17 should be :12. Its "lines 12 and 14" should be :7 and :9. Its :16, :3, :5 and :10-11 are correct. The mechanisms are unaffected.

## 4. New item

- **L-7 (P2, Inferred, Low):** :8 and :12 hand the same `user` object to every caller that hits the entry. If it is mutable and a caller changes it (for example, adds a request-scoped permission), the change carries into later authentications of that token. The shared reference is Observed. The mutability and any mutating caller are Unknown. Removing the cache removes this sharing, provided `db` returns a fresh object.
