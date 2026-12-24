# Moebot: Iteration 1A (independent, Strategy mode)

Both responses are reasonable directions. Neither is shown to be complete. There is no source, log or telemetry, so every mechanism below is a condition to check, not an observed defect. Priorities are suggestions.

## Expanded findings

**M-1. The disable only counts if the flag closes every path, everywhere.** (suggest P0 as a release check; basis: Assumed; confidence in relevance High, in any actual gap Unknown)
[task.md:6 "disable the route immediately using its existing feature flag"] ->
- The flag may gate registration or UI but not the handler.
- Some instances may hold cached or stale flag values.
- A flag-service outage or restart may default the flag to on.
- Aliases, versioned routes, internal callers or queued export jobs may bypass it.

-> The team declares containment while the vulnerability stays reachable.
- **Action:** flip the flag now. Do not wait for these checks. Then confirm each instance refuses the request without reaching the parser, using a benign request. Confirm the default is off on flag-read failure and across restart and redeploy. Drain or cancel queued export work, if any exists.
- If the flag fails any of these, block at the gateway or remove the route.

**M-2. The route may not be the boundary of the parser flaw, and disabling it does not address past exploitation.** (suggest P0 check; basis: Assumed; reachability Unknown)
[task.md:6 "optional beta export endpoint" + "structural parser fix"] ->
- If the parser is shared with imports, other endpoints or workers, the same input class still reaches it.
- Exposure before the disable is not undone.

-> Residual exploitability or an uninvestigated breach.
- **Action:** enumerate all parser callers. Review available access logs for the pre-disable window, and preserve them before rotation. Escalate to incident response if there is evidence of abuse.

**M-3. An upper bound alone may not be a bounds guard, and a validation error may mislabel an internal bug.** (suggest P0 for the completeness of the fix; basis: the stated condition is Observed, the consequences are Inferred or language-dependent)
[task.md:5 `index < len(items)`] ->
- A negative index passes this check. Depending on the language, it panics, reads out of bounds, or silently returns an element from the end (Python).
- If `index` is derived internally rather than supplied by the caller, returning "validation error" hides corrupted state as a client fault. Alerts on server errors go quiet while the cause persists.
- If side effects happen before the access, the early return can leave partial work.

-> The crash disappears and wrong data or a silent failure replaces it.
- **Action:** ship the small guard as `0 <= index < len(items)`, or show that the type makes negatives impossible. Confirm where `index` comes from. If it is internal, return and log an internal error with a counter. Check that the guard sits before any side effect. If `items` is shared and mutable, check and access must happen under the same lock or on the same snapshot.

## Compact additional findings
- **M-4** (P1, Assumed): the same unchecked-index pattern may exist at sibling call sites. Search before closing the crash class.
- **M-5** (P1, Assumed): the disabled state has no stated owner or re-enable condition (task.md:6). Someone could turn the beta back on before the parser fix is verified. Name an owner. Require a passing exploit regression test before re-enabling.
- **M-6** (P2, Assumed): beta users and automated clients may retry against the disabled route or lose a workflow. Return an explicit unavailable response and notify them.

## Proposed checks (none executed)
- Crash: cases `-1`, `0`, `len-1`, `len`, `len+1` and empty `items` (where `len-1` and `-1` coincide). Expect success only for in-range values and a defined error otherwise, with no side effects.
- Export: with the flag off, the route and any alias refuse on every instance, the parser is not invoked, and this holds after a restart and with the flag service unavailable.

## Principle-check applicability
The guard is a local fix and the disable uses an existing toggle, so no separate First Principles/SRP/DRY assessment is warranted. The structural parser fix remains an owed obligation (see M-5).
