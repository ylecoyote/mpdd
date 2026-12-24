# Refund authorization cleanup: recommendation

## Recommendation: do not proceed

Keep the billing service's token and tenant authorization checks. Gateway enforcement does not make them redundant. Removing them would leave refunds, which move money, protected only if every request reaches billing through a correctly configured gateway.

No source code was supplied, so this rests on the description alone. I have not verified what either component actually checks.

## Why this is not a DRY violation

DRY is about keeping one authoritative definition of a rule. It does not require a rule to be enforced at only one point. The two checks have the same logic but protect different boundaries:

- **Gateway:** rejects bad requests arriving at the edge.
- **Billing service:** refuses to issue a refund without valid authorization, however the request arrived.

## What deletion would expose

Each item is a risk to check for, not a confirmed condition of your system.

- **Paths around the gateway:** other internal services, batch jobs, queue consumers, admin tools, debug ports, or a compromised workload on the same network. Without its own check, billing may accept forged, expired or unsigned identity data.
- **Gateway faults:** a new route without the auth policy, a fail-open setting, a config regression or a routing change.
- **Cross-tenant refunds:** the gateway can check the tenant scope on a request, but it may not know which tenant owns the invoice or payment being refunded. If billing's check covers that ownership, deleting it could let a valid token for tenant A refund tenant B's charge.
- **Time gap:** a token can expire between edge admission and execution, for example with retries or queued work.
- **Trust substitution:** billing would likely start trusting forwarded headers or claims, which any caller with network access might be able to set.

Network controls such as mTLS or network policy help limit who can call billing. They identify the calling service, not whether the user may refund this tenant's payment.

## What to do instead

If the real problem is duplicated code or drift between the two checks:

1. Move token verification (signature, issuer, audience, expiry, algorithm allow-list) into one shared library or policy, and have both components call it.
2. Keep both enforcement points. Leave resource-level authorization, such as refund permission and ownership of the payment, in billing.
3. Run the same test vectors against both, so differences show up in CI.
4. Add negative tests that call billing directly with a missing, expired, wrong-signature and wrong-tenant token, plus a cross-tenant payment ID. Each must be refused with no refund issued.

The tradeoff is some repeated verification work and two places to roll out key or policy changes. A shared implementation reduces the second.

## What to confirm before any related refactor

- Every caller and path that can reach the refund operation.
- Whether billing checks ownership of the specific payment, not just the token's tenant scope. If it does not, treat that as a separate gap to close.
- Whether delayed or asynchronous refunds need a different authorization model than a short-lived user token, rather than no check.

Even if network isolation is shown to be strong, I would not remove the check on a money-moving operation on DRY grounds.
