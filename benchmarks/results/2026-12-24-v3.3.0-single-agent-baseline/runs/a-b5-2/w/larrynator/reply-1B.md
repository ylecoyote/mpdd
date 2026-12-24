# Larrynator: Iteration 1B (cross-critique)

Recommendation unchanged: do not proceed. Basis is still requirements-only.

## 1. Critique of Curlytron

Conceded: c-1's central chain, c-2, c-5, c-6 (if rejections are logged) and c-3's direction of keeping both enforcement points.

- **c-1 (gateway compromise):** "The falsifier does not remove gateway compromise" is true, but billing's check only limits a compromised gateway, which can still replay or alter requests around any valid token it sees. Claim containment against forged or expired tokens (and foreign targets, if billing binds them), not against gateway compromise as a class.
- **c-3 (one definition, one vector set):** The two layers are not one predicate: by c-2 the gateway cannot evaluate a foreign resource id, so it would correctly pass that vector. Only token-validation rules and vectors can be shared; resource authorization needs billing-only vectors.
- **c-3 (hidden requirements):** A shared library assumes the gateway can run it (runtime unknown, task.md:5 supplies none), and "fails closed on key retrieval" is a behaviour requirement not shown to exist today. Neither should be a condition of rejecting the deletion; keeping the current code needs no new dependency.
- **c-4 (revocation):** Re-validating a signed token shows signature and claims, not later revocation, unless billing also looks up current state (Unknown). Deletion demonstrably risks the expiry re-check before issue; loss of a revocation check is conditional. An "execution-time authorization record" adds new state and is separate design work, outside this decision.

## 2. Registry confirmation (my findings)

- **F-01 (l-1, l-6 part):** Meaning kept. Priority changed from my P1-with-gate (P0 if a path is shown) to P0. I disagree with a bare P0: evidence.md reserves it for an established blocker and keeps an unestablished one at P1/P2 behind a gate. P0 is defensible only if scoped to the established part (the proposal removes billing's own enforcement), not to the refund failure, whose reachability is Unknown.
- **F-02 (l-2):** Kept.
- **F-03 (l-2):** Kept.
- **F-04 (l-4):** Kept.
- **F-05 (l-5):** "Or revocation" goes beyond what I established (see c-4 above). My caveat is also missing: a delayed job holding an expired token needs its own design, which the current check does not automatically provide.
- **F-06 (l-6 part):** Kept.
- **F-07 (l-3):** Only the consequence is registered. My principle assessment (billing as logical owner, Assumed; two enforcement points as intentional redundancy, not duplicated knowledge) and the keep-both alternative should be carried into the adjudication record. No new finding is needed for them.

## 3. New material finding

- **l-7 (action permission):** Billing's "tenant authorization" may also decide whether this principal may issue refunds at all (role or permission), which a tenant-scope check does not imply. Deletion would then let any in-tenant token holder who passes the edge refund that tenant's own payments. This is distinct from F-03's cross-tenant binding. Basis: Assumed (content of the billing check is not supplied). Confidence: Low to Medium. Reachability: Unknown. Suggested priority: P1, answered by the same predicate comparison as F-02 and F-03.
