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
