# Larrynator 3: patch delta and state transitions (Proposed, nothing executed)

- **Guard (F-01, F-02, F-07a),** placed before any side effect:
  ```
  if not (0 <= index < len(items)):
      if index is the caller's own input: return validation_error
      else: return internal_error   # existing logging/alerting path
  item = items[index]
  ```
  The branch on origin is decided when writing the patch, not at runtime. If a caller value is transformed before use, validate the caller's value at the boundary; an out-of-range result from valid input is internal. If origin cannot be established, use internal_error so the defect stays visible.

- **Containment states (F-03, F-04):** `ENABLED` -> (flag off) -> `DISABLING` -> `CONTAINED` -> `DURABLE`.
  `CONTAINED` needs every serving instance rejecting without parser invocation, and every other parser entry point closed or shown unreachable.
  `DURABLE` needs off to survive restart, newly started instances and flag-source failure.
  Any failed condition: stay uncontained and apply the gateway block or route removal (other entry points: the parser rule).

- **Re-enable (F-06):** `DURABLE` -> `FIXED` -> `ENABLED`.
  `FIXED` needs the failure-class tests to pass on the released build, at every entry point, and that build on every instance that could serve once the flag turns on, including rollback targets; the named owner approves. A rollback to an unfixed build forces the flag off first.

No new material findings.
