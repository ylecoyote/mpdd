# Curlytron, Iteration 3 (proposed, unexecuted)

Context is complete. I dispute no ruling.

- **One arm stamp.** The server assigns the arm once, logs it before render, and copies it with the price shown onto each order and subscription as an immutable field. Split counts, V, refunds, price honouring (F-12), rerun carry-over (F-13) and m-FOLLOW all read that field. Assignment owns the arm; billing owns charges. Residual: it does not link anonymous devices.

- **One per-visitor number, not a separate retention model.** At the read, use the same charge depth K for everyone (K=1 at day 63, K=2 at day 93):

```
Y_i = annual:    price paid - refunds
      monthly:   net charges k=0..K + P_arm * alive_i(K) * sum[j=K+1..11] r_j
      non-buyer: 0
r_j = predeclared P(pays charge j | paid charge K), per arm
Δ = mean_T(Y) - mean_C(Y)
```
One visitor-level interval on Δ then carries sampling error in observed retention automatically. It does not carry uncertainty in r_j; scenarios do that.

- **Two corners replace the scenario grid.** If each arm's r_j range is independent, ship needs only the worst case (treatment low, control high); drop needs only the opposite corner. This holds with thousands of buyers per arm. Linked scenarios must all be evaluated.

**New finding c-13 (P2, Assumed):** switches between monthly and annual after day 0 are not modelled in the tail; report observed switches by arm.

**Gate:** before launch, reconcile stamped orders against the billing ledger on test transactions; every test charge must map to exactly one arm.
