# Larrynator: Iteration 3 (refund authorization invariant)

Status: Proposed. Requirements-level only, not checked against any code.

```
accept(token, payment, t_a) =            // evaluated inside billing; t_a = billing's acceptance time
     signature_ok(token)                  // stated (task.md:5)
 and t_a < token.exp + δ                  // δ = allowed clock skew, seconds; value unset
 and tenant_authorized(token, payment)    // stated; exact meaning unknown
 and [alg, iss, aud, nbf checks]          // Assumed; confirm against current code
 and [may_refund(principal)]              // Assumed (F-09)
 and [owner(payment) == token.tenant]     // Assumed (F-03)

refund_issued(payment)  =>  accept(...) was true for that request
any input missing or unevaluable  =>  reject
```

- **Boundary:** bracketed terms are an inventory to confirm, not new conditions on rejecting the deletion. Keeping current code changes nothing. Unbracketed gateway results, headers or network origin never substitute for a term.
- **Delayed execution (only if it exists):** `requested → accepted (billing-owned record: principal, tenant, payment, amount, t_a) → issued`. Issue only the recorded payment and amount, once, after rechecking current revocation or permission state. The maximum `t_issue − t_a` needs an owner-set limit (unset).
- **Narrowing test:** a change preserves the invariant only if billing still evaluates every confirmed term on a signed assertion. A replacement assertion must bind principal, tenant, payment, amount and expiry, and its issuer becomes a newly trusted component to be reviewed.

No new material finding.
