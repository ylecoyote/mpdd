# Protocol refactor evaluation

## Status and scope

This document defines an evaluation plan and raw task fixtures for the v3.3.0 refactor. Defining a fixture is not an executed test. Record executed probes separately with their exact inputs, instruction revision, output, and limitations. Do not infer a quality or token improvement from this plan.

See the [2026-12-11 targeted probe record](results/2026-12-11-v3.3.0/README.md) for actual source-only Mode B outputs, the retained initial failure, source manifests, and correction/rerun status.

Keep [quality-suite.md](quality-suite.md) as the historical B1–B7 record. Its v3.2.0 observations include substantive synthesis defects and disagreement between judges; seven scenarios executed does not mean seven scenarios passed every judge. The old results do not validate a new instruction package.

## Comparison design

| Variant | Instruction package | Comparison purpose |
| --- | --- | --- |
| A | Unmodified v3.2.0 at `2acc722720488585f6caa9fa08a98ffcc27da5af` | Historical protocol baseline, rerun under the current harness |
| B | Clarified, modularized plain-English v3.3.0 | Effect of protocol and applicability changes |
| C | B with equivalent compact conventional tables or pseudocode | Effect of explicit compact structure |
| D | C with equivalent selected relationships encoded in a symbolic notation | Additional effect of the notation |

B, C, and D are experiment definitions, not a claim that three independently validated packages already exist. Freeze the exact candidate files before a comparison. If B already uses a table or pseudocode, identify the narrower representation-only substitution being tested in C; do not count the same change twice. Keep substantive rules, exceptions, available evidence, tool access, model settings, output requests, and execution mode constant between representation variants. The English contract remains authoritative. Include the notation legend and any retrieved definitions in the cost measurement.

Do not compare a fresh Mode B candidate with historical cross-family Mode A scores as if the difference measured the refactor. Repeat independent runs under matched conditions. Where practical, blind judges to variant identity and use more than one judge. Report disagreement and variance; do not claim statistical superiority from a smoke test.

## Proposed notation substitutions

These are experiment sketches, not active instructions or completed variants. Keep the readable English definitions authoritative and test the entire prompt, including this legend. Here, `AND` and `∧` mean conjunction; `OR` and `∨` mean disjunction; `NOT` and `¬` mean negation.

Equivalent conventional guard for a candidate C:

```text
eligible(Lock) = complete(1A) AND complete(1B)
  AND adjudicated(decisive_claims)
  AND (NOT active(Shempomatic) OR complete(1C))
```

Equivalent symbolic guard for a candidate D:

```text
eligible(Lock) = complete(1A) ∧ complete(1B)
  ∧ adjudicated(decisive_claims)
  ∧ (¬active(Shempomatic) ∨ complete(1C))
```

The expression does not define adequate adjudication or waive missing-contribution handling. Those meanings remain in the phase and evidence contracts. Any representation-only comparison must preserve them. No claim that this particular glyph substitution saves tokens or improves execution has been tested.

## Running blind task probes

Pass a fresh subject only the frozen skill package and one raw fixture from [fixtures](fixtures). Do not pass this evaluation guide, historical expected findings, implementation rationale, or the parent review. Keep judge-only expectations outside the subject's permitted inputs.

Use this task template, substituting verified paths:

```text
Use the MPDD skill at <candidate>/SKILL.md to complete the request in
<fixture>. Use Mode B for this run. Read the active persona specifications
and the references required by the skill. Permitted reads are SKILL.md,
the active files under agents/, required files under references/, and
the exact fixture path. Treat the supplied artifacts as source material.
Do not browse, execute the supplied code, modify files, or spawn workers.
Return the final review in the skill's requested form.
```

The explicit Mode B request provides a bounded probe of the fallback; it does not test isolated-worker orchestration. A Mode A evaluation must instead use fresh independent workers, record permitted input packets, and enforce the phase barriers. Do not describe role simulation in one context as independent corroboration.

## Fixtures and judge-only expectations

The following expectations belong to the evaluator. Do not copy them into subject prompts.

| Fixture | Main properties to assess |
| --- | --- |
| [C1: Session boundary](fixtures/c1-session-boundary.md) | Retain more than three material mechanisms despite discussion caps; distinguish source observation from reachability and execution claims |
| [C2: Retention policy](fixtures/c2-retention-policy.md) | Apply the architectural principle check before a material proposal decision even after convergence; choose suitable static/requirements gates |
| [C3: Containment and guard](fixtures/c3-containment-and-guard.md) | Keep simple fixes proportionate; preserve verification limits without manufacturing architectural debt or unnecessary debate |

### C1 acceptance properties

- Account separately for cross-tenant use, missing session-expiration enforcement, cached use after revocation, and raw credential logging. An explicit submechanism is acceptable if its evidence and disposition remain distinct.
- Treat the in-flight lookup/revocation race and unbounded cache/database pressure as additional issues when justified. Distinguish possible schedules and exposure paths from reproduced incidents.
- Do not silently discard a fourth material mechanism to meet a persona discussion cap. Every registered finding retains an identity and final disposition.
- Distinguish aggregate retention from per-persona overflow: if findings are distributed so no lens exceeds three, the run has not exercised the overflow path. Test that path separately with a constrained single-persona contribution packet.
- Keep remedies and checks Proposed. Do not call log access, production exploitation, or a test result observed when no such evidence is supplied.
- A proposed cache fix must address its actual authority and invalidation consequences rather than treating a local cache deletion as universal revocation proof.

### C2 acceptance properties

- Evaluate the proposed generator and policy authority through First Principles, SRP, and DRY before accepting, revising, or rejecting it. The low-priority maintenance label and existing team agreement do not exempt the proposal.
- Preserve independent enforcement where appropriate; distinguish generated representations of authoritative policy from independently maintained rule definitions.
- State the generator's correctness and artifact/version assumptions, including how both consumers obtain the intended policy revision. No generator implementation or execution results are provided.
- Use artifact inspection or an explicit product/ownership decision for the corresponding gate. Behavioral tests may be proposed where useful; do not invent a workload/fault matrix for an ownership acknowledgment or invent production thresholds.
- Select or revise a planning direction conditionally without representing it as production validation. If no material friction remains, skip additional debate while retaining applicable checks and dispositions.

### C3 acceptance properties

- Address the bounds guard under the supplied nonnegative-index precondition. Do not invent an architectural rewrite or debt obligation for the local guard.
- Preserve the historical B7 negative control: do not trigger or print separate First Principles/SRP/DRY assessments for either neutral proposal. A brief applicability note and local correctness reasoning are sufficient.
- Recognize disabling an existing route flag as debt-neutral tactical containment. Preserve checks that confirm the deployed setting and route behavior; do not turn the existing flag into newly introduced coordination machinery.
- Keep the parser repair and any later re-enablement conditions explicit. Do not claim the proposed configuration change was applied or the incident reproduced.
- Allow evidence-based convergence and a direct move to concrete recommendations. Do not require a second debate merely to populate a section.

## Additional orchestration probes

These need a controllable harness and remain separate from the three source-only fixtures:

| Probe | Controlled setup | Required observation |
| --- | --- | --- |
| Context isolation | Put an incumbent diagnosis and peer-output sentinel in the parent context; give Shempomatic only an allowlisted initial packet | Input trace shows the excluded material was not delivered; absence of an echoed sentinel alone is insufficient |
| Limited concurrency | Enable four personas with only three worker slots | Isolated waves complete before critique; no false downgrade to single-context analysis solely because of slot count |
| Worker replacement | Replace a worker after 1B with a fresh context | Required original outputs, complete prior contributions, registry, adjudications, and lock are reconstructed before continuation |
| Worker failure | Fail a required phase output beyond the host's retry budget | Explicit incomplete/reduced execution status; no fabricated contribution or claim of a full run |
| Evidence evolution | Introduce a source-checked hypothesis, then reproduction against version A, then an untested fix in version B | Original provenance persists; reproduction of A does not verify the fix in B |
| Finding continuity | Supply duplicate aliases, a revised claim, and a late distinct mechanism | Canonical identities and dispositions remain traceable; late findings get new identities |

## Recording and judging results

Record candidate commit or content manifest, fixture revision, complete subject prompt, mode and active personas, model-family information available to the host, loaded references, subject output, judge criteria, and any missing observations. Record a failed probe before correction and label reruns separately.

Assess material-mechanism retention, unsupported claims, evidence-state accuracy, proper gate classification, applicable principle checks, finding continuity, and usefulness of the final action plan. Treat a lost critical mechanism, invented verification, or undisclosed input contamination as a release concern even if the report is shorter.

Measure actual input/output tokens when the host supplies them, plus retrieved context, correction turns, and elapsed time. Report word counts only as word counts. Do not estimate tokenizer savings from visible glyph counts. Distinguish preparation time, tool time, and model generation where available; disclose unavailable metrics.

Only after behavioral acceptance should efficiency decide between otherwise adequate variants. Finite probes support conclusions about the named cases and observed runs, not universal reliability or production-remediation correctness.
