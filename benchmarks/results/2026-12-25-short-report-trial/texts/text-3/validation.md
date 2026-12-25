# Validation and Decision Gates

## Contents

- Common gate contract
- Gate types
- Empirical workloads and fault matrices
- Synchronization and recovery
- Operational capacity and decision stage
- Consolidation and execution

## Common Gate Contract

For each gate, state the decision affected, claim or mechanism being tested, method, explicit acceptance criterion, evidence state, expected decision value, and consequence of failure. Identify unresolved inputs or thresholds as open decisions. Do not invent authoritative production values.

Keep any adoption- or release-blocking condition in Decision Gates. Later Hardening contains only non-blocking improvements. Do not demote correctness, security, capacity, recovery, or ownership constraints because tests are expensive or evidence is unavailable.

Do not make a gate of something the supplied facts already state, or of an assumption that no evidence puts in doubt and whose failure would be cheap to undo. State it as an assumption instead.

The decision stage sets what a gate does. At exploration and prototype selection, gates advise: name the cheapest useful check, preserve the unresolved obligation, and hold no path. At adoption and release, gates block until their evidence exists.

Before finalizing the plan, trace each finding that could block an adoption or release path, including deferred and conditional findings, to a gate criterion or test case that would fail if that finding's mechanism occurred. Citing a gate's label is not coverage. When one finding combines several mechanisms, trace each one. If a mechanism matters only under an unanswered requirement, make that question a gate. Otherwise state that the mechanism is untested and keep the affected path blocked.

## Gate Types

Match the method to the claim. Several types can apply to one decision.

| Type | Required detail |
| --- | --- |
| Artifact or static | Artifact version, symbol/query or inspection method, invariant, expected and observed result |
| Requirement or business | Named requirement or assumption, decision authority, acceptance condition, unresolved choice |
| Empirical behavior | Defined workload/fault cases, expected outcomes, repetitions, units, controls, measured result when executed |
| Operational capacity | Commitment, allocation, ownership, measured build/recovery burden, applicable recovery drill |
| Synchronization or reconciliation | Identity-level oracle and independent expectations, in addition to applicable empirical detail |

Do not manufacture empirical matrices for non-empirical decisions. A static ownership query still needs a method and acceptance criterion. An empirical reliability claim still needs the matrix precision below, even when presented as a simple design recommendation.

## Empirical Workloads and Fault Matrices

For an empirical decision gate, define the workload and fault matrix as an explicit cell list or stated cross-product:

- Assign cell IDs and a cell count.
- Enumerate every dimension and value and each cell's expected outcome. A shared outcome rule is acceptable only when it maps unambiguously to every cell.
- Separate slash-combined alternatives into distinct cells or explicitly map every alternative to its cell and outcome. A label such as M1 alone is insufficient.
- Define every trial count, denominator, percentage population, unit, and synthetic threshold inline. For example: 30 trials per cell; pass only if all 30 meet the stated threshold.
- Include success controls that reject vacuous fixes, such as disabling every legitimate operation.
- Preserve the responsible actor/component, operations or transitions, limits, ownership, and failure response behind each claimed property. A component name is not an implementation mechanism.

Mark synthetic workloads, rates, deadlines, and capacity limits Assumed / Provisional until grounded in observed demand, service quotas, or an accepted product SLO. Treat unresolved acceptance thresholds as open decisions.

For finite tests, report zero observed failures across the named matrix when supported. Never infer universal absence of loss, duplication, or failure.

## Synchronization and Recovery

Apply this section to synchronization, recovery, reconciliation, or record-completeness claims; do not impose it on unrelated reviews.

Partition records into Expected and Unexpected. Independently expected identities must each be classified as retained, completed, or an explained injected permanent loss. Leave no expected identity unaccounted for; aggregate counts alone are insufficient.

For unexpected unavailable records, report a known minimum plus an unknown remainder. Do not claim an exact global loss count.

Registration or beaconing closes an omission-detection gap only if it creates an independent expectation before or during authorized record creation. A later beacon from the same unavailable device does not close that gap. If the product requires detecting unplanned never-synced records, gate selection on independent pre-creation registration or explicit prohibition of that unsupported behavior.

Use the identity oracle in the expected outcomes of applicable fault cells. Preserve the assumptions and physical visibility limits in the final report.

## Operational Capacity and Decision Stage

Apply this section when staffing, team size, or operational cost is a hard constraint.

For a selected greenfield concept, identify new control-plane components, accountable implementation roles or rotations, primary and backup on-call coverage, and estimated build and recovery burden. Label estimates and assumptions; naming an owner or an engineer-week estimate does not establish available capacity.

Before claiming the constraint is satisfied, require explicit capacity allocation or owner commitment, a completed recovery drill, measured effort within a predeclared provisional ceiling, and no unassigned reconciliation or recovery steps.

Until then, report Ownership proposed; operational feasibility unknown. Distinguish:

- **Prototype selection:** choose a candidate conditionally and name the cheapest useful experiment. Preserve unresolved capacity and recovery obligations.
- **Adoption or production acceptance:** keep the applicable capacity, recovery, correctness, and ownership checks as blocking gates until their evidence exists.

Conditional selection is not proof that the system fits the team. Missing deployment evidence is also not, by itself, evidence that a concept is unsuitable to prototype.

## Consolidation and Execution

Merge overlapping persona checks into one validation plan; retain each distinct failure mechanism and relevant control. Give stable labels to shared matrices and oracles and define them once in the final report.

Execute authorized checks against the final artifact when the environment supports them. Report commands or methods, artifact versions, inputs, and results. Otherwise leave the checks Proposed and the implementation unverified. A plan, debate, or agreement cannot upgrade a check's status.
