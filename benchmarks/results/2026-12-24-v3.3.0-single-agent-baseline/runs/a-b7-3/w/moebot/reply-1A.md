# Moebot 1A (independent analysis), Hybrid mode

**Position:** both proposals are the right shape of fast response. Ship neither as "done" until the cheap gates below are answered. No code was supplied, so everything beyond task.md lines 5 and 6 is Assumed, and nothing has been executed. Priorities are suggestions. None of these findings is an established blocker beyond the two P0s as stated, and the named gate is what holds the release.

## Expanded findings

**M-1: Containment is only as good as what the flag actually gates** (suggested P1; basis: Assumed; confidence in the risk being worth checking: High; reachability: Unknown)
- Anchor: task.md:6, "disable the route immediately using its existing feature flag". The text does not say how or when the flag is evaluated.
- Failure mode (falsifiable): the flag is read only at startup or cached, is not applied to every instance, region or environment, falls back to enabled when the flag source is unreachable or the process restarts, or only hides a UI entry point while the handler still answers direct requests.
- Blast radius: the team records the P0 as contained while the vulnerable endpoint stays reachable.
- Gate G-1 (Proposed): after the flip, send a direct request to the route on each deployed instance or environment. Accept only if every one rejects it before the parser runs, and still rejects it after a restart and with the flag source unavailable.

**M-2: Disabling one route may not close the vulnerable parser path** (suggested P1; basis: Assumed; reachability: Unknown)
- Anchor: task.md:6 places the vulnerability in the endpoint, but the fix is a "structural parser fix".
- Failure mode: the same parser is reached by another route, API version, internal caller, batch or import job, or by exports already queued before the flip.
- Blast radius: the same vulnerability remains exploitable through a path nobody disabled.
- Gate G-2 (Proposed): list every caller of the parser and every queued or async consumer. Accept only if each is shown disabled, drained, or unreachable by untrusted input.

**M-3: An upper-bound-only guard leaves negative indices** (suggested P1; basis: Inferred from the stated condition; language and index type Unknown)
- Anchor: task.md:5 names only `index < len(items)`.
- Failure mode: if `index` is signed and externally influenced, `-1` passes the guard. Depending on the language it then still crashes, or silently returns an element from the end (Python).
- Blast radius: the P0 crash survives for negative input, or becomes a silent wrong-item read or write that is harder to notice than a crash.
- Remediation (Proposed): guard `0 <= index < len(items)`, or show that the type makes negatives impossible, including no wrap on an earlier cast or subtraction.
- Gate G-3 (Proposed): 5 cases, all required: `index = -1` returns the validation error; `index = len(items)` returns it; empty list with `index = 0` returns it; `index = 0` on a non-empty list succeeds; `index = len(items) - 1` succeeds. The -1 case must be seen to fail against an upper-bound-only guard.

## Compact findings

- **M-4** (P1, Assumed): the new validation error must be handled by every caller. A caller that assumes success can crash or retry-loop one frame up (task.md:5). Check: trace the callers and assert a handled response, not a 500.
- **M-5** (P1, Assumed): disabling does not answer whether the vulnerability was already exploited (task.md:6 gives no exposure history). Preserve and review endpoint access logs from when the route was first enabled. This should not delay the flip.
- **M-6** (P1, Assumed): nothing on task.md:6 states the re-enable condition. The flag must stay off until the parser fix is verified against the triggering input, with a named person responsible for the flip back. This is a release condition for re-enabling, not new architectural debt.
- **M-7** (P2, Assumed): if `items` can be mutated concurrently, check-then-index is still racy (task.md:5). Confirm ownership of `items`; no locking is warranted without that evidence.

## Principle check applicability
Both proposals are architecturally neutral or debt-neutral as written (a local guard, and an existing toggle with no new state). No separate First Principles, SRP or DRY assessment is needed. This would change if M-2 led to per-route patches instead of one parser fix.

## Recommended next actions, in order
1. Flip the flag now, then run G-1. Do not wait on the parser fix or any investigation.
2. Run G-2 and start the log review (M-5).
3. Ship the guard with the two-sided bound and G-3.
4. Keep the route off until the parser fix passes a regression case built from the triggering input and M-6 is met.

Tradeoff: disabling the route removes beta export for its users. That is acceptable for an optional beta with a P0, but they should be told.
