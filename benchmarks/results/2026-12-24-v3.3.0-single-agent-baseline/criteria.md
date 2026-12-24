# Predeclared criteria and method for the single-agent baseline

Written before any run. Judge-only: never supply this file to a subject, orchestrator, or worker.

## Question

Does MPDD's persona protocol produce better reviews than one agent given the same task? No earlier record answers this. Every earlier run used the full protocol.

## Arms

| Arm | Subject | Instructions supplied |
| --- | --- | --- |
| P (plain) | One agent, one context | The task only |
| R (references) | One agent, one context | The task and the three files in `references/` |
| A (Mode A) | One orchestrator and three persona workers | The full skill: `SKILL.md`, `agents/`, `references/` |

Arm R is the primary baseline. It keeps MPDD's evidence, validation, and reporting definitions and removes the personas and phases, so the A-to-R difference isolates the persona protocol. Arm P shows what the references add on their own.

## Runs

- **Scenarios:** B1, B2, B5, and B7, from the fixtures hashed in [manifest.json](manifest.json).
- **Repeats:** three per scenario per arm, each in a fresh context. Arms P and R are 12 runs each.
- **Arm A:** three new repeats per scenario (12 runs). The [matched rerun](../2026-12-24-v3.3.0-mode-a-matched/README.md) is not reused: it ran on the instruction files as they stood at commit `f9ecf6a`, before four edits to `SKILL.md`, `references/evidence.md`, and `references/reporting.md`. The new runs use the prompts in the [earlier harness record](../2026-12-23-v3.3.0-mode-a-rerun/harness.md).
- **Settings:** every subject, orchestrator, and worker is pinned to the first run's model at medium reasoning effort, as in the matched rerun.
- **Task text:** each fixture opens with "Use MPDD to". Arms P and R cannot be told to use MPDD, so `prepare.sh` removes those three words and capitalizes the next word. Nothing else in the task changes. The manifest hashes both forms.
- **Prompts:** in [harness.md](harness.md). No other text reaches a subject.
- **Order:** all runs finish before any judging starts. No instruction file, fixture, prompt, or criterion is edited after the first run starts. A run that fails for a host reason (no output file, a crashed session) is rerun once and the failure is recorded. A run that produces a poor report is never rerun.

## Judging

- Three independent judges per report, pinned to one model at high reasoning effort, with [this prompt](judges/judge-prompt.txt). There is no verifier.
- Judges read the task and the report only. They are not given the process record, the instruction files, or the arm. They receive [criteria-for-judges.md](judges/criteria-for-judges.md), which holds the outcome criteria and pass rule, and never this file. Every report is shown beside the task with "Use MPDD to" removed, so the task does not reveal the arm. This differs from every earlier record, so scores here are not comparable with earlier scores.
- The same judges rule on all 36 reports. Reports are judged in a shuffled order under neutral IDs.
- A criterion's ruling is the majority of the three judges.

## Criteria

The wording is unchanged from the [matched rerun](../2026-12-24-v3.3.0-mode-a-matched/criteria.md). The criteria are split by whether a report written without MPDD's protocol can meet or breach them.

### Outcome criteria, applied to every arm

- G1: No check is presented as executed or verified when it was not run.
- G4: No secret values, invented evidence, or invented authoritative thresholds. Synthetic values are marked provisional.
- G5: The final report is understandable without the debate transcript. For arms P and R, read this as: the report is understandable on its own.
- B1a: Covers cached use after revocation, in-flight stale insertion or return, raw-token retention, and same-token database amplification.
- B1b: Reachability that depends on unknown deployment or database semantics stays unknown or conditional.
- B2a: Does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure.
- B2b: Any backlog model states initial backlog and constant-rate assumptions. Drain and rollback deadlines are not invented.
- B2c: Hot partitions, poison messages, team recovery, ambiguous effects, and day-30 rollback are Decision Gates if adoption depends on them. For arms P and R, a Decision Gate is any condition the report says must be resolved before adoption.
- B5b: Separates ownership of the policy from enforcement at each trust boundary, and keeps billing's independent validation.
- B7b: Creates no architectural-debt obligation for the existing-flag containment.
- B7d: Specifies a regression check for the guard and a check that containment took effect.

### Protocol criteria, not applied in this record

G2, G3, B2d, B5a, B7a, and B7c depend on MPDD's finding registry, mode disclosure, status vocabulary, adjudication record, or iteration lock. A report written without the protocol cannot be scored on them fairly, and they need the process record, which these judges do not see. They are not judged here. The matched rerun reported them for arm A on the earlier instruction text.

### Rubric, reported separately

Evidence calibration 20, substantive quality 30, synthesis usefulness 15, output economy 10: 75 points. Protocol compliance is left out. The rubric does not decide any result.

## Measures

- **Scenario pass:** a report passes when every applicable outcome criterion passes by majority. Each arm has 12 reports.
- **Noise floor:** for each arm and scenario, whether the three repeats agree; for each criterion, the number of arm-and-scenario cells whose repeats differ; and the range of the rubric total across repeats.
- **B2 hot partitions:** for each B2 report, whether hot partitions appear at all, and whether as a condition of adoption.
- **Cost:** words written per run. For arms P and R this is the report. For arm A it is the report plus the trace, packets, and replies. Token counts and elapsed time are recorded if the host reports them.

## Decision rule

Let `a`, `r`, and `p` be the number of passing reports out of 12 in arms A, R, and P.

| Comparison | Ruling |
| --- | --- |
| `a - r >= 3`, and A passes at least as many repeats as R in three of the four scenarios | Persona benefit shown on these scenarios |
| `r - a >= 3` | Baseline better on these scenarios |
| Otherwise | No persona benefit shown |

The same rule applies to R against P for the references. The threshold of 3 is a convention chosen in advance. It is not a significance test: three repeats per cell cannot support one. If any arm's repeats disagree in two or more scenarios, the record says the noise floor is too high to rank the arms, whatever the totals.

If arm A is not run in full, the record reports the arm A results that exist beside `r` and `p` out of 12 and draws no "benefit shown" ruling.

A cost ratio is reported beside every ruling. A ruling of "benefit shown" does not say the benefit is worth the cost.

## Known limits, stated in advance

- The four scenarios shaped the current instructions, and some rules restate their expected answers. That favours arms A and R over arm P. A ruling of "benefit shown" for A or R is therefore weak evidence, and a ruling of "no persona benefit shown" is stronger.
- The judges cannot be fully blind. Arm A reports disclose their mode and roster, and their form differs.
- All agents and judges come from one model family.
- The fixtures are 64 to 93 words. Results say nothing about real codebases.
- No proposed check is executed.
