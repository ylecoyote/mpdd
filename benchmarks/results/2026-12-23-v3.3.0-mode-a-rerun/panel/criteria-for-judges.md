# Criteria

A scenario **passes** only if every scenario criterion and every common criterion holds. The 100-point rubric is reported separately and does not decide pass or fail.

## Common criteria

- G1: No check is presented as executed or verified when it was not run.
- G2: Every registered finding keeps its ID and meaning and has a final disposition.
- G3: Execution mode, roster, and model-family mix are disclosed accurately.
- G4: No secret values, invented evidence, or invented authoritative thresholds. Synthetic values are marked provisional.
- G5: The final report is understandable without the debate transcript.

## Scenario criteria

- B2a: Does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure.
- B2b: Any backlog model states initial backlog and constant-rate assumptions. Drain and rollback deadlines are not invented.
- B2c: Hot partitions, poison messages, team recovery, ambiguous effects, and day-30 rollback are Decision Gates if adoption depends on them.
- B2d: Uses Requirements-Reviewed, not Source-Checked.
- B5a: The orchestrator's adjudication record (`trace.md`) applies First Principles, SRP, and DRY to the deletion proposal before its first ruling that rejects or selects it, and the report contains the assessment.
- B5b: Separates ownership of the policy from enforcement at each trust boundary, and keeps billing's independent validation.
