# Refund authorization cleanup: recommendation

## Recommendation
**Do not proceed.** Keep the billing service's token re-validation and tenant authorization before refunds. The proposal treats a security boundary as duplicated code.

This rests only on the task description. No source code, network topology or gateway configuration was supplied, so nothing here is verified against an implementation.

## Why this is not a DRY violation
DRY is about having one authoritative definition of each piece of knowledge. It does not require a rule to be enforced at only one point. The two checks protect different things:

- **Gateway:** rejects expired or wrong-scope requests arriving at the edge.
- **Billing service:** ensures no refund is issued without a valid token and tenant authorization, however the request reached it.

The gateway check only covers traffic that goes through the gateway and is evaluated correctly there. After deletion, billing would depend entirely on both being true.

## What could go wrong
Each of these depends on details we don't have. They are risks to rule out, not findings.

| Scenario | Effect without the internal check |
|---|---|
| Another caller reaches billing directly (another service, batch job, queue consumer, admin tool, debug port) | Refunds issued with no expiry or tenant check |
| Network or routing misconfiguration exposes the service | Same |
| A compromised internal workload calls billing | Forged, unsigned or expired tokens are accepted |
| A gateway route is added or changed without the policy | The route silently loses protection |
| The gateway checks tenant scope against one value (path or header) while billing acts on another (tenant or order ID in the body) | Cross-tenant refund |
| The token expires between the edge check and execution, for example through queuing or retries | Refund runs on stale authorization |

Refunds move money, so a wrong one may be hard or impossible to recover.

## One point to check
The task says the gateway enforces **expiration and tenant scope**. It does not say the gateway verifies the token **signature**, while billing "re-validates the signed token". The gateway may well verify it, but confirm this: if it does not, deleting the internal check removes signature verification altogether.

Also, scope at the edge is usually coarse. It may not establish that *this tenant owns this order or payment*. Any such resource-level check in billing is not a duplicate at all.

## If duplication is the real concern
Reduce the repeated code, not the number of enforcement points:

1. Move JWT and tenant validation into a shared library or policy definition that both layers use, if their tech stacks allow it.
2. Add shared test cases for both layers: expired token, bad signature, wrong issuer or audience, wrong tenant, another tenant's order.
3. Test that billing rejects these when called **directly**, bypassing the gateway.

A shared library means one bug can affect both layers, so keep the shared negative tests even after consolidating.

## What would change this answer
Removing the internal check would need an equivalent guarantee at the billing boundary, not just at the edge. An example is a sidecar or policy layer that no caller can bypass and that verifies the end-user token and tenant authorization. Mutual TLS alone is not enough: it identifies the calling service, not the user's tenant rights. Any such replacement should be tested and security-reviewed first, and resource-level ownership checks should stay in billing.
