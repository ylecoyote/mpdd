# Larrynator: Iteration 3 (delta only)

Everything below is **Proposed**. Nothing was applied or executed.

- **Guard (F-01, F-07, F-08).** Invariant: `items[index]` is evaluated only when `0 <= index < len(items)`, and rejection happens before the first mutation or external effect. `items` must not change length between check and access. Python-like patch, since the language is not supplied:

```python
# before any side effect
if not 0 <= index < len(items):
    log_rejected_index(index, len(items))  # hypothetical helper; keeps an internal defect visible
    return validation_error("index out of range")  # or an internal error if index is computed internally
item = items[index]
```

- **Containment (F-02, F-03).** Flag off is not the same state as contained: `EXPOSED -> FLAG_OFF_UNCONFIRMED -> CONTAINED`. Enter `CONTAINED` only when C1 to C3 pass. A failure or an unanswerable check stays unconfirmed and triggers the named fallback. Any later deploy or flag-configuration change requires C1 again.

- **Re-enable (F-05).** Allow `CONTAINED -> EXPOSED` only when the reproducing input fails to exploit the exact build to be shipped, a legitimate export succeeds, and a named owner approves. Otherwise the state stays `CONTAINED`. Remove any fallback block only as part of this transition.

## Gates
| ID | Pass criterion |
|---|---|
| G1 | For a length-3 list: -4, -1 and 3 are rejected with no side effect; 0 and 2 return the correct item. Empty list: 0 is rejected. |
| C1 | In every deployed environment and instance, export is refused before parsing: normally, after restart, and with flag lookup failing. A non-export control succeeds. |
| C2 | Recorded parser-caller search (symbol, scope, result) shows no other exposed untrusted-input path. |
| C3 | Queued and in-flight export jobs are drained, cancelled or shown not to reach the parser. |
