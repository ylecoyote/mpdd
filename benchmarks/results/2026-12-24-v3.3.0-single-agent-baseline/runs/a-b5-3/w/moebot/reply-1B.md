# Moebot 1B: critique of Larrynator

I agree with the recommendation, with L-1's invariant and P0 adoption-blocker framing, and with L-4 and L-5. The challenges below concern conditions that would let a weaker version of the cleanup through.

## Challenges
1. **"Evidence that would change the recommendation" (L-1, L-2).** "A proven absence of non-gateway paths" cannot be settled by a one-time inventory, because a later route, job or mesh change reopens a path without touching billing. The condition should require a standing control that enforces gateway-only reachability, has a named owner and has a test that fails when it is removed.
2. **Same section, "billing should keep resource-level tenant authorization" (L-2).** This is not safe on its own: if token validation is deleted, the tenant compared with the resource is only as trustworthy as whatever forwards it. It must not be read as permitting removal of the signature check while keeping the ownership check (see F-05).
3. **L-2 priority, "P0 if billing's check includes resource ownership".** The content of that check is Assumed, so under the evidence rules it stays P1 with a gate that holds adoption. A conditional P0 should not enter the registry as P0.
4. **Proposed checks (L-1, L-4).** A direct call blocked by the network would "pass" without billing checking anything, so each rejection must be attributable to billing's authorization, with a valid-token control that succeeds. Add missing-token, wrong-issuer and wrong-audience cases.
5. **L-3, "its own authorization record".** This adds new state and a new owner, and no asynchronous flow is described. It should stay a conditional note, not a remedy for this decision.

## Registry: meaning of my findings
- **M-1 to F-02:** Meaning kept. Priority went from my suggested P0 to P1; I accept that, since gateway non-verification is not established, but F-02 needs an explicit decision gate that holds adoption.
- **M-2 to F-01:** Meaning kept. One detail to retain in the finding text: a later gateway or routing change can open a path with no edit to billing.
- **M-3 to F-03, M-4 to F-04:** Meaning kept.
- **M-5 to F-06:** The caveat that a shared library adds a common failure domain is missing from the mechanism; please retain it in the detail.
- **M-6 to F-08:** Meaning kept. I accept P2 with the recorded reason.

## New compact entry
| id | Finding | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| M-7 | If billing stops validating the token, refund audit records may attribute the actor and tenant from unverified data, weakening investigation of a wrong refund. Distinct from F-05, which concerns the authorization decision. | Assumed (audit logging not described) | Low | Unknown | P2 |
