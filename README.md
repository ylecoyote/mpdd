# MPDD

Multi-Perspective Deep Dive (MPDD) is an agent-agnostic set of Markdown skill and persona instructions for evidence-calibrated analysis through independent perspectives, informed adversarial critique, and prioritized remediation. It does not require Kimi or any specific agent runtime.

Current version: **v3.3.0 candidate**

## Personas

- **Larrynator:** formal invariants, invariant/state ownership, control and data flow, state machines, and quantitative bounds.
- **Curlytron:** lateral failure chains, premise inversion, canonical knowledge unification, and structural simplification.
- **Moebot:** operational hazards, concurrency, recovery, coupling/coordination debt, capacity, and validation.
- **Shempomatic (optional):** blind zero-based design and genuinely distinct greenfield alternatives.

The orchestration uses independent analysis, informed critique, explicit evidence adjudication, stable finding identities, and delta-only remediation. A canonical phase contract defines sequencing and early exits. The Remediation Principle Check (First Principles, SRP, DRY) applies before architecturally consequential proposal decisions, including rejection and early-exit paths. Discussion caps limit expanded debate; every discovered material finding within scope remains recorded.

Concrete model routing stays with the host runtime. Mode A recommends comparable reasoning capability and cross-family diversity when supported, disclosing single-family runs as a residual blind spot. Independent contexts can execute concurrently or in isolated waves; Mode B explicitly has reduced independence. Persona files retain self-contained operational safeguards and concise reminders so isolated workers do not require the entire reference set.

Evidence records distinguish claim basis, supporting review, adjudication, remediation, check execution, and final disposition. Validation gates use the evidence appropriate to their claims; empirical and synchronization gates retain precise matrices and recovery oracles. Final reports put the decision and action plan first while preserving concrete mechanisms, dissent, and coverage limits.

## Use

Load [SKILL.md](SKILL.md) in any agent environment that can read Markdown and follow the orchestration model. The invocation name remains `multi-perspective-deep-dive-v3`. Follow its resource-loading instructions and pass each active worker its complete persona specification and permitted inputs. Prefer independent workers; schedule them in waves if concurrency is limited. Use the disclosed single-context fallback when independent contexts are unavailable. Activate Shempomatic for greenfield exploration, premise challenges, or new architecture options.

An example installation location is:

```text
~/.agents/skills/multi-perspective-deep-dive-v3
```

That path is an installation example, not a runtime requirement.

## Repository layout

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Core orchestration, phase transitions, invariants, and loading rules |
| [agents/](agents/) | Four persona specifications and worker safeguards |
| [references/evidence.md](references/evidence.md) | Evidence semantics, finding continuity, and adjudication |
| [references/validation.md](references/validation.md) | Typed decision gates and specialized validation requirements |
| [references/reporting.md](references/reporting.md) | Report structure, evidence preservation, and coverage |
| [benchmarks/quality-suite.md](benchmarks/quality-suite.md) | Existing B1–B7 scenarios and historical results |
| [benchmarks/refactor-evaluation.md](benchmarks/refactor-evaluation.md) | Refactor evaluation plan, cases, and evidence limits |
| [benchmarks/fixtures/](benchmarks/fixtures/) | Task inputs separated from evaluation expectations |
| [Targeted probe record](benchmarks/results/2026-12-11-v3.3.0/README.md) | Frozen input manifests, raw reviews, observed failure, correction, and results |
| [Mode A record](benchmarks/results/2026-12-23-v3.3.0-mode-a/README.md) | B1, B2, B5, and B7 on v3.3.0: criteria, raw runs, and judgments |
| [Mode A rerun record](benchmarks/results/2026-12-23-v3.3.0-mode-a-rerun/README.md) | B2 and B5 after rule changes, judged by a three-judge panel alongside the first-run reports |
| [Refactor decision record](docs/decisions/2026-12-11-mpdd-v3.3-protocol-refactor.md) | Analysis, alternatives, decisions, and deferred experiments |
| [CHANGELOG.md](CHANGELOG.md) | Version history |

## Symbolect status

The default protocol remains plain English with explicit tables and named states. Symbolect is an optional evaluation direction for stable phase relationships and guards. It is not a required runtime dependency, an alternative source of authority, or a proven token optimization. See the [decision record](docs/decisions/2026-12-11-mpdd-v3.3-protocol-refactor.md#symbolect-decision) and [evaluation plan](benchmarks/refactor-evaluation.md).

## Verification status

The [historical quality suite](benchmarks/quality-suite.md) records v3.1–v3.2.0 synthetic runs, including a matched v3.1.3/v3.2.0 comparison and cross-family B1–B7 runs. Those results belong to their recorded artifacts and harnesses; they are not v3.3.0 results. Execution of all seven scenarios did not mean every scenario passed every judge.

In the v3.2.0 cross-family runs, the Gemini judge passed 6 of 7 scenarios (B2 failed) and the Claude judge passed 3 of 7 (B1, B2, B5, and B7 failed). Read the comparisons with these limits:

- The `+1.3` cross-family score difference comes from single runs whose per-scenario differences range from `-4` to `+5`; it does not establish an improvement.
- Most of the `-11.3%` word reduction comes from B2, a cross-family report that both judges failed. Excluding B2, the reduction is about `3%`.
- The single-family B1–B3 runs predate the final v3.2.0 instruction edits, so those comparisons also differ in instruction text.
- The Claude judge did not score the single-family reports, so its lower scores and higher defect count do not separate stricter judging from better detection.
- No run compares MPDD with a single-prompt review, so no benefit over that simpler approach has been shown.

The v3.3.0 candidate passed package and source-structure checks. Five targeted Mode B probes are preserved in the [probe record](benchmarks/results/2026-12-11-v3.3.0/README.md): initial C1 and C2 passed their stated criteria; initial C3 exposed unnecessary principle boilerplate for neutral fixes; corrected C3 and the C2 positive control passed after an explicit exception clarification. These are individual output observations, not a full-suite regression or independently observed worker-isolation test.

A later [Mode A run](benchmarks/results/2026-12-23-v3.3.0-mode-a/README.md) covered B1, B2, B5, and B7 with one model family. B1 and B7 passed; B2 and B5 failed. B2 left hot partitions without a decision gate. B5 failed on where the report placed the principle check, a criterion that conflicts with the reporting instructions.

Four reference rules were then tightened, and B2 and B5 were [rerun](benchmarks/results/2026-12-23-v3.3.0-mode-a-rerun/README.md) under a three-judge panel that also re-judged the first-run reports. B5 now passes. B2 still fails: no worker raised hot partitions, and its report grew from 4,780 to 16,739 words, partly because the new rule on "consensus" labels led orchestrators to poll every worker on every finding. This version therefore remains a candidate.

The [refactor evaluation plan](benchmarks/refactor-evaluation.md) describes remaining comparisons and limits. No improvement in token use, latency, or cross-family performance is claimed. Source checks and synthetic prompt probes do not verify a production implementation.
