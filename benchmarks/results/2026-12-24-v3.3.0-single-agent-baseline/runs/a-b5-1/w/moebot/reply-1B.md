# Moebot: Phase 1B (informed critique)

## 1. Critique of Larrynator

- **F-01 (invariant):** "for all calls c reaching Refund, GatewayValidated(c)" is too weak a test of redundancy, because a fail-open or misconfigured gateway can still mark a call as having passed, and passing earlier says nothing about the token or ownership at execution time (F-04, F-05). Proving gateway-only reachability must not be read as clearing the deletion.
- **F-01 (gate 1):** "Accept only if all are rejected" can pass because a network policy blocks the direct call while billing itself validates nothing. The gate should record which component rejected each case and show what happens when the network control is absent, which is the drift or incident condition that matters.
- **F-01 (alternative, "What would change my view"):** an audience-bound internal credential is not a cheap swap, since it adds an issuer, key distribution and rotation, replay handling and a new failure that can stop all refunds. It needs its own principle check before anyone treats it as the path forward.
- **F-02:** no material challenge.
- **F-03:** "billing **must** take tenant or subject from an unverified token, a forwarded header or a body field" overstates it, because the supplied text does not say what reaches billing or where it gets identity afterwards. The registry's "may" is the supportable form.
- **F-06:** no material challenge to the premise error or to keeping both checks.

## 2. Registry fidelity (my findings)
- **F-01, F-02, F-03, F-07:** meaning kept.
- **F-04:** two parts of M-3 are missing from the mechanism: (a) the fail-open is **silent**, because requests still succeed and error alerting would likely not fire; (b) gateway owners become de facto owners of billing's authorization invariant, probably without billing review. Please restore both; (a) is a detection gap that F-07 only partly covers.
- **F-05:** I rated M-4 Low-Medium; the registry shows Low. No change in meaning, and I accept Low because asynchronous execution is not stated.

## 3. New material finding
- **M-6 (gate execution hazard; Inferred, confidence High, reachability Unknown, suggest P1 as a condition on the gates):** the proposed negative tests (all three 1A gate sets) call a refund operation, and the cases expected to fail are the ones that may succeed. Run against a live payment processor, a failing test moves real money. Require a non-production environment with a sandbox or stubbed processor, and assert "no refund side effect" at the processor boundary, not only the HTTP status. Because a test environment may not match production network policy and gateway configuration, reachability evidence also needs a read-only comparison of the two configurations.

## 4. Priority positions
- **F-01:** keep P1, gate-held; I dispute P0. No bypass path is established, and the gate already holds the deletion, so P1 costs nothing in protection.
- **F-02:** agree with P1, rising to P0 only if inspection shows billing's check is the only ownership binding.
- **F-04:** agree with P1.
- **F-06:** I would accept P2 for the unification work. The premise error belongs in the verdict rationale; it carries no separate runtime harm beyond F-01 to F-04, and no rule drift has been shown.
- **F-05, F-07:** agree with P2.
