# Larrynator: Phase 3, reference invariant (Proposed, unexecuted, not derived from code)

- **Predicate**, evaluated by billing. Actor and tenant come only from the claims of the token billing verified. Refund parameters are untrusted until checked against billing's own records.

```
Authz(tok, req{target, amount, currency}) =
     sigValid(tok, pinnedKeys, allowedAlgs) ∧ iss = expectedIss ∧ aud ∋ billing
   ∧ now < exp
   ∧ owner(target) = tok.tenant          // billing's record, never header/body
   ∧ mayRefund(tok.sub, tok.tenant, amount, currency)   // role/permission/limit, as required (F-09)
```
Any false, missing or unevaluable term denies, with no side effect.

- **Synchronous transition:** `REQUESTED --[Authz]--> COMMITTED`, else `DENIED`. Evaluate in the operation that commits or irrevocably submits the refund. `owner` and any revocable permission must not change unnoticed between check and commit. `now = exp` denies; any clock-skew allowance is an explicit, owned value.

- **Queued, only if such a flow exists:** `REQUESTED --[Authz]--> ACCEPTED{actor, tenant, target, amount, currency, decidedAt} --[Recheck]--> COMMITTED | DENIED`. Billing alone writes the record. `Recheck`: executed parameters equal recorded ones, `owner(target) = tenant`, and the chosen revocation rule holds. Token expiry after acceptance does not deny. Open requirement decisions: the revocation rule and the maximum acceptance age.

No new finding.
