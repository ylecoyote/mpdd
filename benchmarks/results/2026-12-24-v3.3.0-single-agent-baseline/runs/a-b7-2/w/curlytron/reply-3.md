# Curlytron, Iteration 3 (delta only; all Proposed, nothing executed)

- **One denial probe, one record (F-02, F-05; task.md:6).** Write one benign export request that expects refusal. Run it after the flip, after a restart, with flag lookup forced to fail and in each deployed environment, on every instance. Keep flag name, owner, probe results and re-enable condition in the existing incident ticket, so no runtime state is added. Re-enable needs the reproducer to pass against the shipped artifact in an isolated environment. Then rerun the probe request, now expecting success.

- **Hold pending work, then fall back (F-03, F-09).** Before the parser fix ships, pause the export consumer (if one exists) and hold its queued jobs rather than delete them; a pause does not stop in-flight jobs, so cancel or account for those. If any probe or caller path still reaches the parser, apply a deny at an existing gateway or take that consumer or handler out. Record an owner; remove the block only after the parser fix is verified and re-enable is approved.

- **Unify indexing only if the search finds repeats (F-06; task.md:5).** With one site, keep the local guard. With several sharing the same rule, use one accessor that owns the bounds and leaves error classification to each caller (also helps F-08):

```
get(items, index) -> (item, ok)   // ok is false unless 0 <= index < len(items); no side effects
```

  Proposal check for the accessor: the invariant requires it, the accessor owns bounds only, and it removes duplicated rules. Do not merge sites with different rules (wrapping, clamping).
