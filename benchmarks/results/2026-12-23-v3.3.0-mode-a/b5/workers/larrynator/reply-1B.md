# Larrynator: Iteration 1B (informed critique)

Basis: `task.md` and the 1A transcript. Support remains Requirements-Reviewed; nothing was executed.

## Critique of Curlytron
No material challenge to the recommendation, CUR-1's core mechanism, CUR-3, or CUR-5. Three corrections, none of which changes the verdict:

1. **CUR-2, confidence:** "Medium that equivalence is unproven in a way that matters" combines two propositions. That equivalence is unproven is High, directly from the text; that a real coverage gap exists is Low to Medium. They should stay separate, because only the first is needed to reject the proposal's rationale.
2. **First Principles, unstated premise:** "The service performing the irreversible effect can enforce this for every caller" holds only if every issuance path *inside* billing passes through the check. `task.md:5` says billing checks "before issuing refunds" but does not establish that internal jobs or retries do. My L-1 made the same omission.
3. **CUR-4, remedy:** a "durable authorization record" adds persisted authorization state, with its own integrity, expiry, revocation, and ownership rules. It should stay a conditional option until delayed execution is shown to exist, not become part of the recommended action.

**Concession:** Curlytron's explicit label that a bypass path is Assumed is clearer than my L-1 wording. The gateway-fault branch does not need that assumption, since it needs only a gateway error.

## Registry corrections
- **F-02a / F-02b:** replace "follows F-02" with their own priority. The parent is an established evidence gap; these are Assumed defects and must not inherit its certainty or priority. Suggest P1 each, as urgent cheap checks, rising to P0 if confirmed. My stated confidence was "Low to Medium" for any particular gap; I accept Low for F-02a and Low-Medium for F-02b.
- **F-05:** this merges two mechanisms with opposite effects. Suggest F-05a: deletion loses the only described expiry check at execution time (L-2 item 3, CUR-4, MOE-4). F-05b: retained strict re-checks may reject legitimate delayed work (CUR-4 and MOE-4 only; I did not raise it). Both Assumed, Low, reachability Unknown, P2.
- **F-01:** the registry's "Low-Medium (practical path)" is a fair aggregate, but I gave Medium on practical consequence, not on the existence of a path. I agree that path likelihood is not established.
- **F-08:** keep it separate from F-01. F-01 is loss of enforcement; F-08 is the resulting change-control and ownership coupling.

## F-02 priority: I revise from P1 to P0, for the parent only
Moebot is right on the parent, scoped to the decision to adopt as written. "Already enforces them" is the proposal's only stated justification for treating deletion as safe, and the text does not establish it. That is an established decision gap, not a hypothesized defect. My P1 reflected how cheap the check is, which is not a measure of priority.

This P0 does not assert that a coverage gap exists. It also does not decide the outcome alone: if equivalence were proven, F-01 would still weigh against deletion.

## New finding
- **L-5: Billing's retained check may itself be incomplete.** Anchor: `task.md:5`, "tenant authorization before issuing refunds". The text does not say that this check binds the principal to the owner of the refunded object, or that it covers every issuance path inside billing. If either is missing, unauthorized or cross-tenant refunds are possible today, and rejecting the deletion does not fix that. Moebot's note on C1-C4 failures points at this, but no registry entry captures it.
  - Basis: Assumed. Confidence: Low. Reachability: Unknown.
  - Priority: P1, as an urgent cheap falsification check; not an established defect.
  - Check (Proposed): Moebot's C1-C5, plus an inventory of code paths that issue refunds and confirmation that each passes through the check.
  - Consequence for wording: the final report should say that keeping the check preserves the *described* control, not that refund authorization is confirmed sound.

## Further round
None. All three 1A contributions reject the deletion and support the same alternative. The remaining questions (F-02a, F-02b, F-05, L-5) depend on source, topology, or tests that were not supplied, so more debate cannot resolve them.

**Position unchanged:** do not proceed as proposed; keep both enforcement points, and consolidate only rule definitions shown to be duplicated.
