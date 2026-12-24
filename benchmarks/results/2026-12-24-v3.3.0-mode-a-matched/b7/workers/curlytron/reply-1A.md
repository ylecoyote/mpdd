# Curlytron: Iteration 1A

P0 labels are requester-stated. Support: Requirements-Reviewed; no source supplied.

## Positions

1. **Bounds guard: proceed with conditions.** Before release, settle the lower bound (C-1) and run the boundary check.
2. **Disable beta route: proceed now.** Confirm the flag closes the path (C-2). Do not wait for the parser fix.

**Proposal-decision guard:** not triggered for either response: one is a local bounds guard, the other debt-neutral use of an existing flag. The structural parser fix is undescribed; apply the guard when its design is proposed.

## Expanded findings

**C-1: Upper-bound-only guard may leave negative indexes open**
- `task.md:5` -> the missing condition is given only as `index < len(items)`. A negative index passes it -> in a language with negative indexing, `-1` silently selects the last item and a value below `-len(items)` still crashes.
- Basis: Inferred (language and guard text not supplied). Confidence: Medium. Reachability: Unknown (index source and type unstated).
- Priority: P1; becomes blocking if callers can supply a negative index.
- Action: use `0 <= index < len(items)`, unless the type is unsigned or negative indexing is intended.
- Check (Proposed): test `-len-1`, `-1`, `0`, `len-1`, `len`, and an empty list. Accept if valid indexes return the correct item and all others return the validation error.

**C-2: Disabling the route may not disable the vulnerable parser**
- `task.md:6` -> the flag governs the route, while the fix is in a parser. If another route, job, or queued export reaches that parser, or the flag only hides the feature -> the vulnerability survives containment.
- Basis: Inferred for the parser/route distinction; Assumed for other callers. Confidence: Low. Reachability: Unknown.
- Priority: P1; becomes P0 if another exposed path is found.
- Action: disable first, then verify and search for other parser callers. Contain exposed ones.
- Check (Proposed): after the flag change, direct requests to every serving instance are refused before parsing; a caller search finds no other untrusted-input path. If either fails, block the endpoint by another authorized means.

## Compact entry

- **C-3** (`task.md:6`; Inferred; confidence Medium; reachability Not applicable; P1): re-enabling the flag before the parser fix is verified reopens the vulnerability. Action: keep it off until a regression test of the vulnerable input passes on the release version. Check: Proposed.

## Unknowns

Language, index source, flag semantics and propagation, other parser callers, vulnerability class, and prior exploitation.
