# Larrynator: Iteration 1B (cross-critique of Curlytron)

## Challenges

**X-1 (C-2 remedy, F-03):** "Contain at the narrowest common parser entry, using an existing switch" is not automatically debt-neutral containment. A shared parser entry may also serve legitimate non-beta callers, so blocking it widens the outage, and if no existing switch covers it the change adds new code or state that triggers the principle check; make that branch conditional, with per-caller impact assessed first.

**X-2 (C-3 gate, F-02):** A refused request from one previously enabled tenant does not establish "no untrusted input reaches the parser": it can miss unauthenticated callers, other tenants or overrides, and requests already in flight. A refusal status alone also does not show the parser did not run, so the gate needs a parser-invocation observable (log, trace or counter) and a success control showing that unrelated routes still work.

No challenge to C-1. Its gate would be tighter with `-len-1` and with the index stated for the empty-list case (`0`), since in Python `-1` and `-len-1` take different paths under an upper-bound-only guard.

## Registry check
My findings kept their meaning. L-2 is split across F-02 and F-03, and L-3 across F-06, F-07 and F-09; both splits are accurate.

Priority on F-01: I withdraw my suggested P0 and accept P1. The reported crash is P0, but a surviving negative-index path is not established (language, index type and actual patch unknown), so it should hold the release through its boundary gate rather than through its priority.

## New material findings
None.
