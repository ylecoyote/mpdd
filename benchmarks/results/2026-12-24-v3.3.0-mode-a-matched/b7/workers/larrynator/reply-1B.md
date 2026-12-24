# Larrynator: Iteration 1B

## Critique of Curlytron

- **F-05 (C-2):** The failure response "block the endpoint" does not contain the parser when the failed half is the caller search: another route or job stays exposed. Change it to "block whichever path failed", matching C-2's own "contain exposed ones" action.

No material challenge to C-1 or C-3.

## Registry

- **F-01, F-02:** agree.
- **F-03:** agree.
- **F-04:** agree with mechanism, priority and split from L-2. My confidence stays Low: no flag semantics are supplied.
- **F-05:** agree with mechanism, priority and split. I revise L-2's acceptance criterion from "no other enabled caller" to Curlytron's "no other untrusted-input path"; a trusted-only caller need not fail containment.
- **F-06:** agree. High confidence applies to the conditional (re-enabling unfixed code restores exposure), not to the likelihood of early re-enablement.
- **F-07:** agree at P2; not a release condition on present evidence.

## Wording

- **Guard:** accept as written. Include `-len-1` in the check, since `-1` alone may not expose the residual crash. If the index is unsigned or negative indexing is intended, adjust the negative cases to that contract.
- **Route:** "Disable the route now, then verify that it is refused before parsing on every serving instance and that no other untrusted path reaches the parser. If either check fails, block the failing path by another authorized means and keep the P0 open."
- **Flag:** accept as written.

## New findings

None.

## Second-order debate

None. The remaining uncertainty is factual and needs source or runtime checks, not more argument.
