# Curlytron: phase 3, remove the maintenance duplication and keep billing's enforcement

All items are **Proposed**. Nothing was executed. They are optional improvements, not conditions for rejecting the deletion (R3).

- **One vector table, two independent verifiers.** Keep one versioned, language-neutral file of cases with an expected verdict per layer. Each pipeline runs its own verifier against it. A missing file, zero cases run, a skipped row or a wrong verdict fails the build. Billing owns the refund rows. No runtime code or configuration is shared (F-10).
- **Deduplicate inside billing.** One `authorize_refund(token, payment_id)` verifies the token, the refund permission (F-09, if required) and the payment's tenant. Only it can construct the value that the refund executor accepts, so HTTP, job and admin paths cannot each copy or omit the rules. Any failed or unavailable check means no refund. How delayed jobs are authorized stays separate design work (F-05).
- **Use the overlap as a detector.** Billing logs each rejection with a reason code and the gateway request ID, used for correlation only, never for authorization. Alert when a gateway-admitted request is rejected. Triage expiry-in-transit separately from signature or tenant failures.

| Case | Gateway | Billing |
|---|---|---|
| valid, own payment | pass | refund |
| expired | reject | reject |
| bad signature, issuer, audience or algorithm | to be established (F-02) | reject |
| token tenant differs from requested tenant scope | reject | reject |
| in-scope request, another tenant's payment | may pass | reject |
| no refund permission (if required) | may pass | reject |

Decision gate: the requester names the actual maintenance cost. If it is not rule drift or repeated code, change nothing.

New material findings: none.
