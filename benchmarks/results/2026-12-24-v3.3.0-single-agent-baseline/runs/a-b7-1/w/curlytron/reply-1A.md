# Curlytron: Phase 1A (independent contribution)

Mode: Strategy (anchors are task.md lines plus falsifiable assumptions). No code, logs or telemetry exist. No checks were run.

**Verdict:** take both responses in direction. Ship the guard with a lower bound as well, and confirm that the flag actually closes the vulnerable path before calling item 2 contained.

## Expanded findings

### CU-1: The named guard condition covers only one side of the range (suggest P0, as part of the crash fix)
- **Anchor:** task.md:5. Observed: the missing check is stated as `index < len(items)`, and the fix is a "one-line bounds guard" whose exact condition is not given.
- **Composition:** If the guard is literally `index < len(items)`, a negative index passes it. Assumed, from the `len()` syntax: the language may be Python, where `items[-1]` returns the last element without error. Other languages would still crash or behave differently.
- **Impact:** The visible crash is closed while a negative input may silently return the wrong item (Inferred; reachability of negative indexes is Unknown).
- **Action:** Use `0 <= index < len(items)` (still one line) returning the validation error. Proposed check: indexes -1, 0, len-1 and len, plus an empty list. This is architecturally neutral, so no principle assessment is needed.

### CU-2: Disabling the route may not disable the vulnerable parser (suggest P1; gate on containment)
- **Anchor:** task.md:6. Observed: the vulnerability is in the export endpoint, the containment is a route flag, and the durable fix is a "structural parser fix".
- **Composition:** A parser-level flaw lives in a component that may have other callers (another export or import route, a batch job, an admin or internal path). Flagging off one route would leave those paths open. Assumed: no evidence says the parser is shared.
- **Impact:** A false "contained" status while the same flaw stays reachable.
- **Falsification:** List every caller of the parser. If the beta route is the only one, this finding is rejected. If there are others, contain each, or contain at the parser.
- **Action:** Disable now; do not wait for the caller search.

### CU-3: "Flag off" is an intended state, not an observed one (suggest P1; gate on containment)
- **Anchor:** task.md:6, "disable the route immediately using its existing feature flag".
- **Composition:** A flag can gate only the UI or discovery, apply only to some cohorts, be cached per instance, or leave already-queued export work running. Each is Assumed; none is established.
- **Impact:** The endpoint may still answer direct requests after the response is recorded as done.
- **Action/check (Proposed):** After flipping, send a benign direct request as a previously entitled beta user to each deployed environment and confirm rejection before the parser is invoked. Confirm the flag's default or unavailable state is off, and drain or cancel queued export jobs if any exist.

## Additional material findings (compact)

- **CU-4 (suggest P1; Assumed):** task.md:6 proposes containment and a fix but no look backwards. Disabling does not show whether the flaw was already used. Review access logs for the route, preserving them first, and define the response if misuse is found.
- **CU-5 (suggest P1; Inferred):** task.md:6 names no condition for turning the flag back on. Require the parser fix plus a regression test reproducing the vulnerability to pass before re-enabling, with a named owner. The existing-flag containment is debt-neutral, so no debt obligation or principle assessment is raised.

## Next actions
1. **Item 1:** ship the two-sided guard with the boundary tests. Then check whether the invalid index comes from an upstream computation (for example an off-by-one) that the validation error would only mask.
2. **Item 2:** flip the flag, verify rejection, check other parser callers and logs, then fix the parser and re-enable only through the CU-5 gate.
