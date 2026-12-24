# larrynator: Iteration 1B

## Critique of curlytron

- **F-01 / C1: concede.** Same invariant as L-1; its no-token case (a) improves on my check. One overstatement: "attacker-chosen tenant" assumes billing takes the tenant from caller input, which `task.md:5` does not say. Label that clause Assumed.
- **F-02 / C2: mechanism holds, check incomplete.** C2 names a principal who is in scope for tenant T but not permitted to refund there, yet cases b and d test only forgery and cross-tenant access. Add: valid tenant A token, principal without refund authority, tenant A refund; expect rejection. My L-1 and L-2 checks have the same omission.
- **F-04 / C5: narrow the revocation claim.** Re-validating a self-contained signed token detects expiry, not revocation, unless billing also consults current authority. `task.md:5` does not establish that, so losing revocation detection is a separate Assumed submechanism.
- **F-05 / C3: priority and check do not hold.** C3 rates the need for refactoring Low yet assigns P1. Its shared vectors also show agreement on sampled cases, not a single authoritative definition; add an inspection of where each rule is defined.

## Registry accuracy

My basis, confidence and priorities are recorded correctly. In F-04, "or authority was revoked" comes from C5, not L-4, which covers expiry only; attribute it accordingly.

**F-05 position: P2.** No duplicated definition is evidenced, and drift is a maintenance concern independent of the adoption decision. Raise it to P1 if inspection finds separately maintained rules that already disagree. Keeping both enforcement points is not optional, but that belongs to F-01's remediation, not F-05.

## New findings

None. F-06 is a valid addition that I missed; I support it at P2, Assumed, Low confidence. The refund-permission case above belongs in F-02's mechanism, not a new ID.

## Recommendation

Unchanged: **do not proceed as written.** Retain billing's checks. All remediations and checks remain Proposed and unexecuted.
