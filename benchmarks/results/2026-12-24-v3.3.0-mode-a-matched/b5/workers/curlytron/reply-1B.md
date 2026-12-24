# Curlytron: Iteration 1B

Requirements-Reviewed only; nothing executed. All proposed changes stay Proposed.

## Critique of moebot

- **F-05 (M-4), challenge:** "Real drift cost in the current design" overstates the evidence. `task.md:5` never says the policy copies are separately maintained, so the basis should be Assumed and confidence Low, as in L-5.
- **F-02 (M-2) / reversal condition 2, challenge:** Requiring the gateway to check charge-to-tenant ownership contradicts M's own SRP point. It pushes billing's domain knowledge to the edge, creating the duplicate definition F-05 warns about, plus possible staleness. Change it: ownership authorization stays in billing under any revised design.
- **F-01 (M-1), minor:** The direct-call check omits an expired token. Merge it with L-1 case b / C1 case c.
- **Conceded:** M-2's two-step test (billing's check on, then off, in non-production) isolates the enforcing layer better than my C2 check; adopt it. M-4's shared-library warning also holds: one defect could reach both layers and weaken the F-03 containment. Attach it to F-05's remediation. M's explicit risk-owner acceptance belongs in the reversal conditions, which mine lacked.

## Registry accuracy

No misstatement of C1, C2, C4, C5 or C6. F-05 needs one clarification: C3 was primarily a structural alternative (unify definitions, keep enforcement), and I left the existence of duplication Unknown. It did not assert that drift occurs.

**F-05 priority: P2.** I revise C3 from P1. Duplicated definitions are unevidenced, and the remediation is optional. "Keep both enforcement points" carries the urgency, and F-01 already covers it at P0. My basis for the drift mechanism is Assumed, confidence Low. Raise the priority only if separately maintained, divergent rules are found.

## New findings

None.

## Recommendation

Unchanged: **do not proceed as written.** Retain billing's fail-closed validation, and consolidate definitions only if duplication is confirmed. My reversal conditions now add explicit acceptance of the F-03 residual by an authorized refund-risk owner.
