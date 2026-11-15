# MPDD

Multi-Perspective Deep Dive (MPDD) is an agent-agnostic set of Markdown skill and persona instructions for evidence-calibrated analysis through independent perspectives, informed adversarial critique, and prioritized remediation. It does not require Kimi or any specific agent runtime.

Current version: **v3.1.3**

## Personas

- **Larrynator:** formal invariants, control and data flow, state machines, and quantitative bounds.
- **Curlytron:** lateral failure chains, premise inversion, and structural simplification.
- **Moebot:** operational hazards, concurrency, recovery, capacity, and validation.
- **Shempomatic (optional):** blind zero-based design and genuinely distinct greenfield alternatives.

The orchestration uses blind independent analysis, informed critique, explicit evidence adjudication, an append-only finding registry, second-order analysis, and delta-only remediation. Final reports distinguish proposed checks from executed verification and preserve standalone matrices, recovery oracles, and concrete remediation mechanics.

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

v3.1.3 received focused static and live verification of its changed presentation contracts. All 16 requirement-removal mutation controls failed validation as expected, and independent judges passed the B1, B2, and B3 presentation probes without remaining identified defects.

The latest full-suite scores are for v3.1.2. No full v3.1.3 numerical score or runtime remediation verification is claimed. See `benchmarks/quality-suite.md` for results and limitations.
