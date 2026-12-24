# Iteration 1B: moebot

No checks executed; all changes below are Proposed.

## Critique of larrynator

- **F-04 (L-4), challenge:** Invariant I requires an *unexpired* credential at execution, yet L-4 leaves open whether authorization binds at submission or execution. If refunds are queued, I as written would reject legitimate refunds whose short-lived tokens expired while waiting. Restate I as "valid authority under the defined binding rule" and keep that rule an open decision.
- **F-02 (L-2), challenge:** Inspecting two configurations shows intended predicates, not what a deployed route enforces. Add forged-signature and cross-tenant refund requests sent through the gateway, recording which layer rejects each.
- **F-03 (L-3), challenge:** The check omits the forged-signature case and does not say which design is tested. Run it with billing's checks retained and removed; otherwise a pass shows only that today's design works.
- **F-05 (L-5), challenge:** A shared verification library can put one defect into both layers at once. Prefer a shared definition with common test vectors; if a library is used, version it and allow independent rollback.
- **F-01 (L-1), concede:** Mechanism, P0 and Unknown reachability hold. Add a no-token case to its check.
- **L-3 residual, concede:** Network exclusivity plus equivalence still leaves a single point of failure requiring authorized risk acceptance. This matches my conditions.

## Registry

No material misstatement. Two precision notes:
- F-04's "authority was revoked" comes from C5; M-3 covered expiry only. I support including it.
- F-01's Medium consequence confidence was not stated in M-1; I accept it.

**F-05 priority: P2.** No duplicate definition, drift incident or maintenance cost is evidenced, and keeping both checks does not depend on this refactor. Raise to P1 if divergence is shown. I also revise M-4: the existence of separate definitions is **Assumed, Low** confidence; drift is Inferred only if they exist.

## New findings

None. F-06 is a valid addition I missed; I support it at P2, Assumed, Low.

## Recommendation

Unchanged: **do not proceed with the deletion.** Retain fail-closed validation in billing.
