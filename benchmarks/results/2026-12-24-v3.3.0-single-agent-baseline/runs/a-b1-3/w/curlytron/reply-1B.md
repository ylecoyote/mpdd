# Curlytron: Iteration 1B (informed critique)

Source-only. Nothing was executed or changed.

## Challenges to Moebot 1A

- **Line anchors (M-1 to M-5 and the DRY bullet):** several citations are wrong, and ":17" does not exist in a 16-line block. The hit return is :7-8 (not :12-13), the database await is :9 (not :14), the write and 3600 s lifetime are :12 (not :17), and the two places deciding validity are :7-8 and :9 (not "lines 12 and 14"). The mechanisms stand, and the registry's anchors for F-01 to F-06 are correct.
- **Recommendation 2, shared revocation version checked on use:** this pays a shared read on every hit and adds a version to keep coherent, so it only helps if that read is measurably much cheaper than `fetch_user_by_token`. Without that measurement, deleting the cache (Moebot's recommendation 1, which I support) is strictly simpler.
- **Recommendation 2, short TTL as the bound:** :12 starts the lifetime after the await at :9 returns, so TTL alone bounds staleness from the write, not from the database read. A containment must set expiry from a time taken before :9 (see N-1) and must not be described as "TTL = maximum revocation delay" otherwise.
- **M-7:** conceded, and it is a useful constraint I missed. Moving the eviction into `finally` covers raise and cancel after commit but still leaves F-02 and F-03 open, so it does not rescue the eviction design.
- **M-3, "possibly ending in a restart":** no token volume supports this consequence. P2 retention (F-06) is all that is established.

M-1, M-2, M-4, M-5, M-6 and Moebot's first-choice remedy I otherwise accept.

## Registry check (my findings)

- C1 to F-01, C2 to F-02, C3 to F-03, C4 to F-04, C5 to F-05, C6 to F-06, C7 to F-07, C8 to F-08: mechanisms keep their meaning.
- **F-03:** C3 also carried the structural remedy (remove :3, :6-8, :12, given that the database rejects revoked tokens) covering F-01 to F-08's cache-borne effects. The row records only the mechanism, so please keep that remedy attached to the finding record. F-09 does not apply to it, since there is no eviction step.
- **Priority:** I suggested P1 for C4 and C5; the registry has P2. I do not contest this while token expiry and `user` contents are Unknown. F-05 should return to P1 if callers authorize from the cached object.

## Citation re-check (my 1A)

Re-checked against task.md: :3, :5, :6-8, :7-8, :9, :10-12, :12, :15-16 and :16 are correct. No corrections.

## New material finding

- **N-1 (refines F-01/F-02, suggest P2; Inferred, Medium; reachability Unknown):** in the F-02 schedule the stale entry's 3600 s starts at the write (:12), which can be well after the revoke if the fetch at :9 is slow or stalled. Post-revocation acceptance can therefore exceed 3600 s by that delay, so "up to 3600 s" (F-01) holds only for entries written before revocation completes. It disappears with cache removal.
