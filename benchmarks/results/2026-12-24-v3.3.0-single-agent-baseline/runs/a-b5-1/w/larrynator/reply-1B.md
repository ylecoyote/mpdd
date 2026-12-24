# Larrynator: Iteration 1B (informed critique)

Nothing was executed. Recommendation unchanged: do not proceed.

## 1. Challenges to Curlytron

I have no material challenge to the mechanisms of CU-1 (F-01), CU-2 (F-02) or CU-4 (F-05). The challenges are to the remedy and the gates.

- **C-CU-a (F-06, CU-3):** "Removes the drift class" is overstated. A shared verifier or test vectors can align validation logic for the covered cases, but not deployed key sets, audience settings, library versions or gateway route attachment, and whether the gateway product can run either is Unknown; say it reduces logic drift.
- **C-CU-b (F-04, G1 to G3):** None of Curlytron's gates would fail for a gateway fail-open or an unprotected new route, since G1 sends only direct requests and G2 compares intended predicates. Under validation.md's tracing rule F-04 is uncovered; Moebot's gate 3 also tests only the present configuration, so the plan needs a fault-injection case (edge policy disabled on a refund route, invalid token, expect billing to refuse with no refund side effect), which the proposed deletion cannot pass without another enforcing control.
- **C-CU-c (F-03, CU-5):** "Covered by G1 and G2" does not hold: neither sends a spoofed identity header or body tenant field that conflicts with the token. Add that case both through the gateway and directly, expecting rejection or the spoofed value being ignored.
- **C-CU-d (F-01, G1):** A direct request from one test position does not show that other workloads are refused. G1 needs the sources enumerated (each inventoried caller identity and an unlisted one), and "rejected" must mean no refund side effect.
- **C-CU-e (F-05, G3):** "A stated, tested outcome" is satisfied by a stated outcome of "refund anyway". The criterion needs the expected result (refuse on expiry or revocation) or a named owner's explicit requirement permitting otherwise.

## 2. Did the registry keep my meaning?

- **L-1 to F-01:** kept.
- **L-2 split into F-02 and F-03:** kept. One basis change: I labelled L-2 Inferred, while F-02 shows the object-level check as Assumed. I accept that, because the existence of an ownership check in billing is an assumption; the inference is only that the two checks must not be treated as equivalent.
- **L-3 to F-06:** kept. The secondary consequence (a precedent for stripping service-side validation elsewhere) was dropped; it is not decision-bearing.
- **L-4 to F-05:** kept.
- **L-5 to F-04:** mechanism kept. My note that billing's audience validation is unstated was dropped; it should survive as an unknown, so no one assumes billing currently checks audience.

## 3. New material findings

None.

## 4. Priorities

- **F-01:** I withdraw P0 and accept P1, gate-held. Removal of the check is Observed, but a bypass path is Assumed, and evidence.md keeps an unestablished blocker at P1 with the gate holding adoption.
- **F-02:** agree with P1, P0 if inspection shows billing holds the only ownership binding.
- **F-06:** keep P1 for the premise error, which is the whole stated justification for adoption. Curlytron's P2 fits the optional unification work and should be recorded as the remedy's priority, not the finding's.
- **F-03, F-04, F-05, F-07:** no dispute.
