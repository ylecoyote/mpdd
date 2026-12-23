# Larrynator: Iteration 1A (blind initial contribution)

Scope: Hybrid review of the text of `task.md` only. No code, configuration, topology, or traffic data was supplied, so nothing about implementation is source-checked. "Observed" means stated in `task.md`, not confirmed in a running system. Support state for all findings: Requirements-Reviewed.

**Required invariant (I1):** a refund executes only if, at the point of execution, (a) the credential is authentic and unexpired, and (b) its principal is authorized for the tenant that owns the refunded charge.

## Expanded findings

### L-1: Deletion leaves the refund operation without its own authorization check
- **Anchor:** `task.md:5`: billing "re-validates the signed token and tenant authorization before issuing refunds"; the proposal "deletes the internal service's checks".
- **Invariant:** I1 must hold on every path to the refund operation. After deletion it holds only if every path crosses a correctly configured gateway *and* billing can tell that it did.
- **Mechanism / failure state:** a request arriving by another route (compromised or misconfigured internal workload, direct service call, queue or batch job, debug port, gateway route error) reaches billing, which no longer checks anything. A refund is issued without authentication or for another tenant. A single gateway fault also becomes sufficient by itself, where today it must coincide with a billing-side fault.
- **Basis:** Observed for the existing check and its proposed removal. Inferred for the loss of protection on non-gateway paths. No bypass path is claimed to exist.
- **Confidence:** High that the proposal removes enforcement at the refund operation; Medium on practical consequence.
- **Reachability:** Unknown. Network isolation, workload identity, and the set of billing callers are not stated.
- **Suggested priority:** P0 for the decision to adopt as written: the proposal removes an explicit authorization control on a money-moving operation and supplies no substitute or evidence of exclusivity. This is not a claim that a vulnerability exists today.

### L-2: The stated premise, "the gateway already enforces them", is not established by the supplied facts
- **Anchor:** `task.md:5`: the gateway enforces "JWT expiration and tenant-scope checks"; billing re-validates "the signed token and tenant authorization".
- **Invariant:** removing check B because of check A is behavior-preserving only if A implies B for every request B sees, on the same inputs, at the time B runs.
- **Mechanism / failure state:** the two descriptions are not the same set.
  1. **Signature:** gateway signature verification is not mentioned. If it is absent, billing is the only stated point that establishes authenticity, and deletion would let forged claims through. A gateway that checks expiration probably verifies signatures too, but that is an assumption.
  2. **Tenant authorization:** a "tenant-scope" check at the edge may compare a claim with a route or header. Billing's "tenant authorization" may bind the principal to the tenant owning the specific charge. If so, deletion permits a caller valid for tenant A to refund tenant B's charge even through the gateway, with no bypass needed.
  3. **Time:** a token can expire between the edge check and refund execution, particularly if work is queued or retried.
- **Basis:** Observed for the difference in wording. Inferred for non-equivalence. Assumed for each concrete semantic gap; the wording may just be loose summary.
- **Confidence:** High that equivalence is unproven; Low to Medium that any particular gap is real.
- **Reachability:** Unknown. Gap 2 would be reachable by ordinary gateway traffic if it exists, so it is the first to check.
- **Suggested priority:** P1, as the cheapest decisive check. It would become P0 if gap 1 or 2 is confirmed.

## Compact entries
- **L-3: Possible drift between two copies of token/tenant rules.** Anchor: `task.md:5`, "DRY violation". This is the legitimate part of the proposal: separately maintained issuer, audience, key, clock-skew, or scope rules can diverge. Whether the rules are actually duplicated in source is not stated. Basis: Assumed. Confidence: Low. Reachability: Unknown. Priority: P2. It supports sharing definitions, not removing enforcement.
- **L-4: No motivating cost is given.** The only rationale in `task.md:5` is DRY; no latency, incident, or maintenance burden is cited. Basis: Observed (absence from the text). Confidence: High. Reachability: Not applicable. Priority: P2. The benefit side is therefore unquantified.

## Remediation Principle Check
Triggered: the proposal moves an authorization responsibility and changes a trust boundary.

| | Proposal: delete billing checks | Alternative: keep both enforcement points, share rule definitions where duplicated |
| --- | --- | --- |
| **First Principles** | Does not preserve I1 by itself; makes it depend on unstated topology and gateway correctness | Preserves I1 at the operation it protects; also reduces drift, if drift exists |
| **SRP** | Moves the refund authorization decision to an edge component not shown to know charge ownership | Gateway owns edge admission; billing owns "may this refund execute?" |
| **DRY** | Treats two executions of a check as duplicated knowledge | Separates the two: one authoritative definition of the rules, enforced at two boundaries |

DRY concerns authoritative knowledge, not how many times a rule is enforced. On the supplied facts, billing's validation is justified trust-boundary redundancy.

The alternative has a cost: a shared library or policy bundle couples releases, and a defect in it would affect both boundaries at once. Prefer sharing configuration and policy definitions (issuer, audience, key source, scope names) with an established JWT library on each side. Do not make billing call the gateway or a new central service at runtime for this purpose. If no real duplication is found, change nothing.

## Recommendation
**Do not proceed as proposed.** Keep billing's token validation and tenant authorization. Confidence: High, because the case rests on what the proposal removes and on its unproven premise, not on an assumed exploit.

**Alternative I would support:** retain both checks; compare the two rule sets; consolidate only definitions shown to be duplicated; add billing-level negative tests that call the service directly with an invalid signature, an expired token, and a valid token for the wrong tenant. All of this is Proposed; nothing has been implemented or executed.

**What would change my mind**
- *Toward narrowing billing's token check (not tenant authorization):* evidence that every caller reaches billing through an authenticated channel limited to the gateway, that the gateway verifies signature, issuer, audience, and expiry, and that it passes billing an integrity-protected identity which billing verifies. That replaces the control; it does not simply delete it.
- *Toward removing billing's tenant check:* evidence that the same principal-to-charge-owner decision is enforced elsewhere on every refund path, at or immediately before execution. An edge claim check alone would not suffice.
- *Toward greater urgency:* a non-gateway path to billing, no signature verification at the gateway, or an edge scope check that does not examine charge ownership.

**Material unknowns:** billing's callers and network exposure; gateway signature verification; exact semantics of the two tenant checks; synchronous or queued refund execution; whether rule definitions are actually duplicated; the cost motivating the change.
