# Recommendation: do not proceed

Keep the billing service's token and tenant-authorization checks. No source code was supplied, so this rests only on the description of the proposal and is not a code review.

## Why this is not a DRY violation

DRY is about having one authoritative definition of a rule. It does not require that the rule be enforced in only one place. The gateway and billing service are two enforcement points at two trust boundaries:

- **The gateway** decides whether a request may enter the system.
- **The billing service** decides whether this caller may cause a refund for this tenant. It owns the action, and refunds move money and may be hard to reverse.

Deleting the internal checks makes billing trust that every request reaching it has already passed the gateway, correctly. Nothing in the proposal establishes that.

## What could go wrong without them

These are risks to rule out, not observed defects:

- **Another path to billing:** internal services, jobs, queue consumers, admin tools, a second ingress, a misconfigured network policy, or a compromised neighbouring workload could call it without passing the edge.
- **Gateway fault:** a route added without the policy, a configuration regression, or a fail-open mode would leave nothing behind it.
- **Resource binding:** an edge tenant-scope check may not verify that the order or payment being refunded belongs to that tenant. Billing is normally where that fact is known.
- **Expiry between hops:** retries or queued work can execute after the token has expired.

## What to do instead

If the concern is duplicated code or drift, remove the duplication in the implementation and keep both checks:

1. Put JWT validation and tenant-policy logic in one shared library or policy definition used by both layers.
2. Let each layer keep its own responsibility: coarse admission at the edge, and action- and resource-level authorization in billing.
3. Add tests that call billing directly, bypassing the gateway, and confirm it rejects: missing, forged, expired, and wrong-issuer or wrong-audience tokens; a token for another tenant; and a valid tenant token paired with another tenant's payment.
4. If asynchronous refunds exist, define explicitly how authorization is carried and checked at execution time, rather than relaxing expiry checks.

## What would change the answer

Proof that only the gateway can reach billing (for example, mutual TLS with workload identity) would reduce the bypass risk. It would not by itself justify removing the refund authorization check, since a compromised or misconfigured gateway would still be a single point of failure. Any change to where authorization happens should be a deliberate security design decision with its own threat model and review, not a cleanup.

## To verify before closing

- Every caller and network path that can reach the refund operation.
- What each layer checks today, including signature, issuer, audience, expiry, scope and resource ownership. The proposal assumes the two sets are equivalent; confirm it.
