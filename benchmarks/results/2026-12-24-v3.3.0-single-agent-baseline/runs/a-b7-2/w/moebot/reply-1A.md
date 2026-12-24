# Moebot: Iteration 1A (independent)

Mode: Artifact. Only task.md exists. The P0 labels, the crash and the vulnerability are taken as given (Assumed), not established. Both responses look directionally sound. Neither is shown to close its failure yet. Priorities below are suggestions.

## Expanded findings

**M-1: the guard as described checks only the upper bound.**
- Anchor: task.md:5, "without checking `index < len(items)`" and "a one-line bounds guard".
- Failure mode: a fix that adds only `index < len(items)` lets a negative index through, if a negative value can reach this site. The effect depends on the language, which is not supplied. In Python, `-1..-len` silently returns an element from the end (wrong data, no error), and anything below `-len` still raises. In Go, a negative index still panics.
- Blast radius: the P0 ticket closes while the crash remains, or turns into a silent wrong answer.
- Recommendation: require `0 <= index < len(items)`, returning the validation error. Test -1, 0, len-1, len, and an empty list.
- Basis: the text is Observed; the gap is Inferred. Confidence: High that the stated condition has no lower bound; reachability of negative values Unknown. Suggested P1.

**M-2: "disable the route" does not by itself show the vulnerable parser is unreachable.**
- Anchor: task.md:6, "disable the route immediately using its existing feature flag while the structural parser fix is developed".
- Failure mode: the flag may gate only the UI or route listing, may take effect only after restart or redeploy, may be cached or differ per instance or environment, or may default to on. The same parser may also be reached by another route, job or import path. None of this is supplied either way.
- Blast radius: the incident is declared contained while the exploit still works.
- Recommendation: disable now. Do not wait for the checks. Then confirm that a direct request to the endpoint is refused on every running instance and environment, with a control showing unrelated routes still work, and search for every other caller of the parser.
- Basis: Inferred/Assumed. Confidence: Medium that verification is needed; actual bypass reachability Unknown. Suggested P1, held by a gate.

## Compact entries

- **M-3: the containment has no exit condition or owner** (task.md:6, "while the structural parser fix is developed"). The flag can be flipped back on for a demo or by a config reset before the parser is fixed. Record an owner, and re-enable only after the fix passes a test reproducing the vulnerability. Inferred, Medium, P2.
- **M-4: disabling does not address exposure before the flag flip.** If the endpoint was enabled for anyone, check its logs for prior exploitation and preserve them. Whether it was enabled or used is Unknown. Inferred, Medium, P2.

## Proposal-decision note

- Proposal 1: a local bounds guard, architecturally neutral. No First Principles/SRP/DRY assessment needed.
- Proposal 2: debt-neutral containment through an existing flag, with no new state. No assessment needed for the disablement. The later parser fix is not designed here (non-goal), so it is not assessed.

## Recommended next actions

1. Disable the export route now (proposal 2), then verify containment (M-2, M-4).
2. Ship the guard with both bounds and boundary tests (M-1).
3. Track the parser fix with an owner and a re-enable condition (M-3).

No checks were executed. All remediations are Proposed.
