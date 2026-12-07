# MPDD

Multi-Perspective Deep Dive (MPDD) is an agent-agnostic set of Markdown skill and persona instructions for evidence-calibrated analysis through independent perspectives, informed adversarial critique, and prioritized remediation. It does not require Kimi or any specific agent runtime.

Current version: **v3.2.0**

## Personas

- **Larrynator:** formal invariants, invariant/state ownership, control and data flow, state machines, and quantitative bounds.
- **Curlytron:** lateral failure chains, premise inversion, canonical knowledge unification, and structural simplification.
- **Moebot:** operational hazards, concurrency, recovery, coupling/coordination debt, capacity, and validation.
- **Shempomatic (optional):** blind zero-based design and genuinely distinct greenfield alternatives.

The orchestration uses blind independent analysis, informed critique, explicit evidence adjudication, an append-only finding registry, second-order analysis with a trigger-based Remediation Principle Check (First Principles, SRP, DRY), and delta-only remediation. Persona files intentionally keep self-contained validation rules so isolated workers do not depend on multi-file prompt assembly. Final reports distinguish proposed checks from executed verification and preserve standalone matrices, recovery oracles, and concrete remediation mechanics.

## Use

Load the instructions in any agent environment that can read Markdown and follow the orchestration model. The skill invocation name is `multi-perspective-deep-dive-v3`; adapt instruction loading and worker spawning to the host environment. Parallel subagents are preferred, with a single-context fallback provided. Ask for Shempomatic explicitly when you need greenfield exploration, premise challenges, or new architecture options.

This checkout currently serves as the canonical installed copy at:

```text
~/.agents/skills/multi-perspective-deep-dive-v3
```

That path is an installation example, not a runtime requirement.

## Repository layout

```text
SKILL.md                    Orchestration and reporting contract
agents/larrynator.md        Analytical persona
agents/curlytron.md         Lateral persona
agents/moebot.md            Operational persona
agents/shempomatic.md       Generative persona
benchmarks/quality-suite.md Scenarios, scores, and verification limits
CHANGELOG.md                Release history
```

## Verification status

v3.2.0 received static and whitespace checks, 18 section-scoped requirement-removal mutation controls (18/18 failed on removal), a matched Mode A B1–B3 comparison against v3.1.3 (`85.3` vs `82.0` average across B1–B3, `-8.0%` average word count, `9.0/10` vs `8.0/10` output economy), and Mode A adversarial runs across B4–B7 with independent judges (4/4 passing after tightening the rejected-proposal and existing-flag containment clauses).

These are synthetic same-model runs with single-run judges and no executed runtime remediation. See `benchmarks/quality-suite.md` for full tables, defect notes, and verification limits.
