# Changelog

## v3.3.0 (candidate)

- Define one authoritative phase contract and clarify that early exit removes unnecessary debate while preserving required artifacts, decision gates, finding dispositions, and requested deliverables.
- Apply the Remediation Principle Check at material proposal decisions in every phase, including rejection and early exit; preserve exceptions for architecturally neutral fixes and debt-neutral containment using existing controls.
- Clarify separate claim-basis, supporting-evidence, adjudication, remediation, check-execution, and disposition semantics while preserving finding identity and original provenance.
- Apply the distinction between expanded discussion and complete material-finding capture to focused and comprehensive reviews alike.
- Match decision-gate evidence to the claim type and move specialized validation detail into shallow references, preserving empirical matrix precision, recovery oracles, and operational-capacity requirements when applicable.
- Specify permitted worker inputs, isolated scheduling under concurrency limits, and disclosed handling of unavailable contributions. Permit incremental handoffs only when the continuing worker retains the complete required context.
- Put decisions and prioritized actions before detailed debate traces; preserve standalone mechanisms, evidence distinctions, dissent, and comprehensive-review coverage.
- Keep persona safeguards self-contained and retain the existing invocation name. Document Symbolect as an optional comparison to evaluate, rather than the default protocol or a proven optimization.
- Capture the analysis, alternatives, and deferred work in [the refactor decision record](docs/decisions/2026-12-11-mpdd-v3.3-protocol-refactor.md). Add a separate [refactor evaluation plan](benchmarks/refactor-evaluation.md) without relabeling historical benchmark results as new evidence.
- Preserve five source-only Mode B probe outputs and frozen input manifests in the [targeted probe record](benchmarks/results/2026-12-11-v3.3.0/README.md). Record the initial neutral-fix boilerplate failure, restore the explicit exception in the main skill and persona reminders, and retain the passing corrected negative control and material-proposal positive control. Package and source-structure checks pass; no full-suite, cross-family, production, or efficiency result is claimed.

## v3.2.0

- Add a canonical, trigger-based **Remediation Principle Check** (First Principles, SRP, DRY) in Iteration 2, referenced from Iteration 3 and Evidence-Preserving Synthesis, judged by architectural consequences rather than finding priority.
- Evaluate before/after architectural consequences without changing the append-only Finding Registry schema, adding debate rounds, or introducing numerical principle scores.
- Require structural alternative, deferral rationale, resulting obligation, accountable owner, and removal condition when a tactical remediation genuinely increases architectural debt, while avoiding manufactured debt for debt-neutral containment or trivial fixes.
- Add surgical persona enhancements for Larrynator (invariant/state ownership), Curlytron (semantic duplication vs. intentional redundancy), and Moebot (coupling, coordination toil, and shared failure domains); leave Shempomatic unchanged and keep self-contained persona validation rules intact.
- Add adversarial quality-suite scenarios B4–B7 (premature DRY, intentional trust-boundary redundancy, architectural debt + P2 materiality control, and trivial/debt-neutral negative controls).
- Add model-agnostic Mode A guidance to keep active debating personas at comparable reasoning capability, prefer cross-family model diversity when the host supports it, and disclose the model-family mix (plus single-family blind spots in Meta-Critique) while leaving concrete model routing to the host runtime.
- Verify with 22 section-scoped mutation controls, matched Mode A B1–B3 runs against v3.1.3 (`85.3` vs `82.0` average, `-8.0%` average word count), single-family Mode A B4–B7 runs (4/4 passing after tightening rejected-proposal and existing-flag containment clauses), and a full 7/7 cross-family Mode A suite across B1–B7 (Claude + Gemini + Codex, plus Kimi on B3) with dual independent judges.

## v3.1.3

- Require standalone final reports that define referenced matrices, oracles, invariants, and thresholds locally.
- Require explicit matrix cell construction, IDs, counts, dimensions, values, and per-cell expected outcomes.
- Prohibit ambiguous slash-combined test conditions and unexplained trial ratios.
- Require inline trial counts, denominators, percentage populations, units, and synthetic-threshold labels.
- Preserve concrete remediation operations, state transitions, bounds, ownership, and failure responses during compression.
- Propagate validation-artifact precision requirements to Moebot and Shempomatic.
- Verify the changes with 16 mutation controls and three independently judged live presentation probes.

Earlier benchmark results are recorded in `benchmarks/quality-suite.md`.
