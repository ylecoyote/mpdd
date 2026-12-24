# Larrynator: Iteration 1B (critique of curlytron)

## Challenges
- **CU-3 / F-01:** "Turns a visible crash into wrong data" does not hold for `index = -1` in Python-like semantics: `items[-1]` on a non-empty list already returns the last element with no crash, so an upper-bound-only guard leaves an existing silent error in place rather than creating one. The `0 <= index` remedy stands, but the crash reproducer alone cannot show this case is fixed, so the boundary tests must assert rejection of `-1` (task.md:5).
- **CU-1 / F-03:** A gate over "any enumerated entry point" passes vacuously if the enumeration misses a caller. It should require a recorded parser-caller search (symbol, scope, result), include already queued jobs, and hold containment as unconfirmed where callers cannot be enumerated (task.md:6).

No challenge to CU-2, CU-4 or CU-5, or to the proposal-check applicability note.

## Registry meaning check
- **F-01 changed my L-1.** "Guard stated as `index < len(items)` only" overstates task.md:5, which names that expression as the *missing check* and describes the fix only as "a one-line bounds guard". Suggested wording: "Proposed guard is not shown to enforce `index >= 0`; if it checks only `index < len(items)`, a negative index passes (wrong element or crash)."
- F-02, F-03, F-04, F-06 and F-07 keep my meaning.
- F-05 keeps my mechanism. I suggested P1 and it is registered at P2; I accept that provided the parser-fix reproducing test stays a Decision Gate on re-enabling the flag.

## New findings
None.
