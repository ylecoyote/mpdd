# Larrynator: Iteration 1B (informed cross-critique of Curlytron)

Basis: source reading only. Nothing was executed; remediation changes are **Proposed**.

## Material critiques

1. **F-01/F-03, CT-3 fallback ("a short TTL whose length is an explicitly accepted maximum revocation delay"): the TTL is not that maximum.** `expires` is computed after the await (`:9` then `:12`), so where the epoch guard cannot help (another process), an entry can outlive the revocation by up to TTL plus the time between the DB read and the insert, plus any replica lag.
   - **Changes: remediation.** Capture `started = now()` before `:9` and store `started + ttl`. The lag is then at most the TTL from the start of the lookup, assuming a steady clock (F-07) and no replica lag. The same correction applies to my own 1A statement that the lag "falls to the new TTL".

2. **F-02, CT-2 ("Today CT-1 already dominates it"): true of likelihood, not of reachability.** F-01 needs an entry inserted before the revocation. F-02 needs none, so in the current code it can admit a token that was uncached when revoked, for a fresh 3600 s from insertion.
   - **Changes: finding wording.** F-02 is a present defect as well as an acceptance condition on the F-01 fix. Priority stays P1.

3. **F-02, CT-2 step 3 (`finally` bumps the epoch and evicts on an ambiguous error): eviction then does not establish revocation.** If the DB commits after the timeout or cancellation, a lookup that starts after the bump but reads before the commit passes the epoch check and re-caches the token.
   - **Changes: remediation limit.** Keep the `finally`, but treat a raised `revoke` as unconfirmed and retry it until it succeeds; each successful retry bumps and evicts again. My 1A patch has the same limit, stated there.

4. **F-04, CT-3 ("removes CT-1, CT-2, CT-4 ... subject to `fetch_user_by_token` rejecting revoked tokens"): the condition is too weak for CT-4.** Removal fixes F-04 only if the lookup also enforces token expiry and account disablement, and returns current roles.
   - **Changes: remediation condition.** Add these to the DB-contract check. My 1A check 4 covered expiry but omitted disablement and roles.

## Concessions

- **Remediation:** no dispute with removing the cache as the default. Curlytron's epoch guard is equivalent to my generation guard, so they should be recorded as one remediation.
- **F-01 priority:** I accept Curlytron's framing and revise mine: **P1, first action; P0 if the code is deployed, is gating a release, or prompt revocation is required.** The facts are not disputed. P0 requires an established immediate blocker, and the brief establishes neither deployment nor a decision stage. Moebot's P0 rests on the same open condition.
- **F-08:** accept as registered: P2, Low confidence.

## Registry corrections

- **F-04 merges two mechanisms that need different fixes.** Suggest keeping F-04 for stale token expiry and user attributes, and splitting out **F-04a: revocation performed outside this module's `revoke`**.
  - F-04a: anchors `:3`, `:7-8`, `:15-16`; basis Observed (no other invalidation path), Assumed (such revocations occur); confidence High on the mechanism; reachability Unknown; P1 conditional.
  - Capping the TTL at token expiry does nothing for F-04a, and neither does the epoch guard. It violates the same revocation invariant as F-01.
- **F-07:** I accept "High mechanism, Low occurrence" in place of my Medium.
- **F-09:** note the interaction. Removing the cache turns every authentication into a DB lookup, so this item belongs in the load check that gates removal. Priority stays P2.

## New findings

None beyond the F-04a split.
