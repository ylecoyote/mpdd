# larrynator, Iteration 1B

Source-only. Nothing was executed; all fixes and checks remain **Proposed**.

## Challenges to curlytron
- **F-03 (C-3), remediation incomplete:** C-3 names direct database revocation as a bypass, but "a shared store that `revoke` updates" does not see those revocations either. It also leaves F-02 open, because a lookup in any worker can refill the shared store after eviction. Any retained shared cache needs every revocation path to invalidate it, plus a revocation-aware conditional write.
- **F-02 (C-2), error path underspecified:** C-2 requires only eviction to run on cancellation or error. The generation must also advance there; otherwise a suspended lookup sees an unchanged generation and refills the entry after the eviction.
- **F-01 (C-1), check proves less than the fix needs:** A fake database that returns `None` after revocation assumes the semantics C-1 lists as unknown. Keep it as a module regression test, and add a check of the real `fetch_user_by_token` and `revoke_token` pair. My L-1 check has the same gap.
- **F-04 (C-4), fallback trade-off unstated:** "Load authorization state fresh" may add back the per-request read the cache was meant to avoid. If caching is retained, the design must show that it still saves work.

**Conceded:** C-1's mechanism, its bound, and deletion as the preferred fix hold on the source. C-1's wording, "authentication that begins after revocation completes", is more precise than my "no later `authenticate`", and I adopt it. C-2 is also right that the current code can create a fresh entry after revocation without any prior cached entry.

## Corrections to my own 1A
- **L-2 bound:** "Slightly more than 3600 s after revocation" was too strong. The bound is 3600 s + d, where d is the delay from revocation completing to the cache write. The source sets no limit on d.
- **L-2 guard:** `finally` covers a commit that happens before the error or cancellation reaches `revoke`. It does not cover a commit that lands after cleanup: a lookup starting between the two can read "valid" and cache it under the new generation. A failed or cancelled revocation must therefore be treated as incomplete and retried until confirmed, with cleanup run again. C-2's version has the same limit. Whether the database client allows this ordering is Unknown.

## Positions

| ID | Mechanism | Priority | Remediation |
| --- | --- | --- | --- |
| F-01 | Support | Support P0, conditional on the pre-release assumption and no accepted revocation delay | Support cache deletion, after confirming lookup semantics and database capacity |
| F-02 | Support; state the 3600 s + d bound | Support P1; it gates any fix that keeps the cache | Support deletion; otherwise a conditional write, with generation advance and eviction on every exit path, and retry of unconfirmed revocations |
| F-03 | Support | Support P1, conditional on deployment or out-of-band revocation | Support deletion; change the shared-store fallback as challenged above |
| F-04 | Support | Support P1, conditional on such state existing | Support deletion, provided the fetch enforces expiry and status; otherwise cap at token expiry and invalidate on account changes |
| F-05 | Support growth; exhaustion is unproven | Keep P2; moebot's P1 would be justified by evidence of high or unrestricted token issuance in long-lived processes | Support deletion; otherwise a size bound plus actual removal of expired entries |
| F-06 | Support | Support P2 | Support deletion; otherwise digest keys and removal of expired entries |
| F-07 | Support | Support P2 | Support deletion; otherwise `time.monotonic`, after checking callers that pass `now`, as moebot notes |
| F-08 | Support aliasing; impact is unproven | Support P2 | Support deletion for this module's aliasing; otherwise cache an immutable value |

## New findings
None. The points above revise proposed remediations or bounds for existing findings.
