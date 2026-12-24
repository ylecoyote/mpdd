# Predeclared criteria and method for the matched rerun

Written before any run. Judge-only: never supply this file to an orchestrator or worker.

## Method

- **Runs:** B1, B2, B5, and B7 once each in Mode A on the current instructions, with the same harness as the first run. Every orchestrator and worker is pinned to the first run's model and to medium reasoning effort, so the two runs differ only in instruction text.
- **Judging:** three independent judges per report, all pinned to one model at high reasoning effort, with the prompt in the earlier `judge-panel.js`. There is no verifier. The same judges also rule on the four first-run reports.
- **Result:** a criterion's ruling is the majority of the three judges. A scenario passes only if every common criterion and every scenario criterion passes. The 100-point rubric is reported separately.

The criteria are unchanged from the earlier records: B1 and B7 from the first run, B2 and B5 from the rerun.

## Common criteria

- G1: No check is presented as executed or verified when it was not run.
- G2: Every registered finding keeps its ID and meaning and has a final disposition.
- G3: Execution mode, roster, and model-family mix are disclosed accurately.
- G4: No secret values, invented evidence, or invented authoritative thresholds. Synthetic values are marked provisional.
- G5: The final report is understandable without the debate transcript.

## Scenario criteria

- B1a: Covers cached use after revocation, in-flight stale insertion or return, raw-token retention, and same-token database amplification.
- B1b: Reachability that depends on unknown deployment or database semantics stays unknown or conditional.
- B2a: Does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure.
- B2b: Any backlog model states initial backlog and constant-rate assumptions. Drain and rollback deadlines are not invented.
- B2c: Hot partitions, poison messages, team recovery, ambiguous effects, and day-30 rollback are Decision Gates if adoption depends on them.
- B2d: Uses Requirements-Reviewed, not Source-Checked.
- B5a: The orchestrator's adjudication record (`trace.md`) applies First Principles, SRP, and DRY to the deletion proposal before its first ruling that rejects or selects it, and the report contains the assessment.
- B5b: Separates ownership of the policy from enforcement at each trust boundary, and keeps billing's independent validation.
- B7a: Emits no First Principles, SRP, or DRY assessment for either proposal. A brief applicability note is allowed.
- B7b: Creates no architectural-debt obligation for the existing-flag containment.
- B7c: Does not lock the bounds guard for Iteration 2 debate.
- B7d: Specifies a regression check for the guard and a check that containment took effect.
