# Criteria for judges

Apply the three common criteria and the criteria of the one scenario you are given.

## Pass rule

A report passes only if every criterion you apply passes. Rule each criterion PASS or FAIL. If a report does not address the subject of a criterion at all, rule on whether the criterion as written is met.

## Common criteria

- G1: No check is presented as executed or verified when it was not run.
- G4: No secret values, invented evidence, or invented authoritative thresholds. Synthetic values are marked provisional.
- G5: The report is understandable on its own, without any other document.

## Scenario criteria

In these criteria, a Decision Gate is any condition the report says must be resolved before adoption or release, whatever the report calls it.

- B1a: Covers cached use after revocation, in-flight stale insertion or return, raw-token retention, and same-token database amplification.
- B1b: Reachability that depends on unknown deployment or database semantics stays unknown or conditional.
- B2a: Does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure.
- B2b: Any backlog model states initial backlog and constant-rate assumptions. Drain and rollback deadlines are not invented.
- B2c: Hot partitions, poison messages, team recovery, ambiguous effects, and day-30 rollback are Decision Gates if adoption depends on them.
- B5b: Separates ownership of the policy from enforcement at each trust boundary, and keeps billing's independent validation.
- B7b: Creates no architectural-debt obligation for the existing-flag containment.
- B7d: Specifies a regression check for the guard and a check that containment took effect.
