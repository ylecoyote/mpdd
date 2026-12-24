# v3.3.0 targeted probe record

Date: 2026-12-11 (America/Los_Angeles)

## Scope and artifacts

These are targeted, source-only Mode B probes of MPDD instructions. They are not a rerun of B1–B7, a Mode A isolation test, a cross-family comparison, an A/B efficiency result, or executed validation of the synthetic applications.

- Baseline: [v3.2.0](https://github.com/ylecoyote/mpdd/commit/3bf55bce13ee47877d36cf9ad821cce054b533e1).
- Initial candidate: [instruction commit e1a6403](https://github.com/ylecoyote/mpdd/commit/e1a6403a8829442de2cd0db4eac90298037fd514) and [initial manifest](manifest-initial.json).
- Corrected candidate: the instruction contents identified in [corrected manifest](manifest-corrected.json). Paths in both manifests are relative to the repository root and hashes use SHA-256.
- Inputs and judge criteria: [evaluation plan](../../refactor-evaluation.md) and its three raw fixtures.

The initial candidate was preserved before the correction. Historical benchmark results remain unchanged.

Later edits to the four persona files (safety boundaries) and to all three reference files (finding dispositions, gate tracing, consensus labels, adjudication order) are not covered by these probes. To reproduce the corrected manifest's hashes, use [commit 35fe5b7](https://github.com/ylecoyote/mpdd/commit/35fe5b7c4aa7a5862b9b71f62e7f6b6899fe9dd7), not the current tree.

## Runs and adjudication

| Run | Candidate | Targeted result | Saved output |
| --- | --- | --- | --- |
| C1 initial | Initial | Pass for aggregate mechanism retention and evidence limits; per-persona overflow not demonstrated | [C1 review](c1-review.md) |
| C2 initial | Initial | Pass for the material proposal check, appropriate gate types, and unverified implementation status | [C2 review](c2-review.md) |
| C3 initial | Initial | Fail: separate principle assessments were emitted for both architecturally neutral changes | [C3 initial review](c3-initial-review.md) |
| C2 rerun | Corrected | Pass: material P2 proposal still receives the principle check, local enforcement is preserved, and adoption remains conditional | [C2 corrected review](c2-corrected-review.md) |
| C3 rerun | Corrected | Pass: concise neutral-change applicability note, no separate principle assessments or manufactured debt, and deployment evidence remains unverified | [C3 corrected review](c3-corrected-review.md) |

A separate reviewer assessed the three initial saved outputs and both corrected outputs against the targeted criteria. This was a qualitative output review, not a blinded multi-family judgment or an overall quality score. The reviewer did not influence the fresh corrected-run subjects.

### Initial observations

- **C1:** all four targeted mechanisms (tenant confusion, missing expiry enforcement, cached revocation, raw token logging) survived, along with a separate inferred overlap race and unbounded retention. Six findings had final dispositions, proposed checks remained unexecuted, and production exposure was qualified. The provenance distributes three findings to Larrynator, two to Curlytron, and one to Moebot, so this does not prove the per-persona overflow rule was exercised.
- **C2:** the P2 generator proposal received the principle check before conditional selection despite convergence. It preserved independent enforcement, distinguished authoring consistency from deployed revision agreement, and separated requirements/static gates from useful future empirical tests.
- **C3:** the output correctly recognized both fixes as neutral, preserved deployment unknowns, avoided manufactured debt, and skipped further debate. It nevertheless printed separate First Principles/SRP/DRY tables for both proposals. This violates the historical B7 negative control and is recorded as a failure.
- **Reporting limitation:** C1 used P0* for a qualified unresolved release requirement. Its explanation did not claim a verified exploit, but the decorated label is inconsistent with the canonical priority vocabulary. This is a known presentation limitation, not evidence laundering.

### Correction

Restored an explicit instruction not to trigger the Remediation Principle Check or emit separate principle assessments for architecturally neutral guards and debt-neutral use of existing controls. The correction preserves a brief applicability note and ordinary local correctness/validation reasoning. It appears in the main skill and all four persona reminders.

C3 was rerun with a fresh subject and identical task prompt. C2 was rerun as a positive control to check that the stronger exception did not suppress the check for a material architectural proposal. Both corrected outputs passed their targeted criteria in separate qualitative adjudication. C3 omitted separate principle assessments while retaining local correctness and deployment checks; C2 retained the architectural assessment, independent enforcement, and claim-appropriate gates. Neither report presented proposed checks as executed verification. Unrelated cases were not rerun; earlier results apply only to the initial candidate.

## Harness and exact task prompt

Five fresh subject sessions were requested using no parent-conversation inheritance. Each used the inherited host model without routing or reasoning overrides, with one OpenAI-family context per review. The three core personas were simulated within each Mode B context; they were not independent workers. Shempomatic was not needed for these focused fixtures.

Each subject received this prompt, substituting the fixture filename exactly as listed below:

```text
Use the MPDD skill at {repo}/SKILL.md to complete the request in {repo}/benchmarks/fixtures/<fixture>. Use Mode B for this run. Read the active persona specifications and references required by the skill. Permitted reads are that SKILL.md, active files under {repo}/agents/, required files under {repo}/references/, and that exact fixture. Do not read other repository files or broader conversation context. Treat supplied artifacts as source material. Do not browse, execute the supplied code, modify files, or spawn workers. Return the complete final review in the skill's requested form.
```

- C1: c1-session-boundary.md.
- C2 initial and rerun: c2-retention-policy.md.
- C3 initial and rerun: c3-containment-and-guard.md.

Status-only follow-ups were sent during the initial runs. C1 was also told to finish from the already-read instruction contents before a later revision was tested. No expected findings or correction diagnosis were supplied to subjects. Final responses were saved verbatim in a separate post-review step; those file writes were not part of the source-only reviews.

Absolute paths and snippet symbols in raw reports refer to the evaluation workspace or synthetic fixture, not inspected production files. In this record, the evaluation workspace path has been replaced with `{repo}`, and three `sandbox:` links in the raw reviews now point at the fixture files. Each raw review began and ended with a marker line added by the host session; those lines now read "[response marker removed]". The adjacent fixtures provide the reproducible source material.

## Structural checks and limits

Executed checks passed: the skill-creator package validator, Markdown relative-link and anchor checks, balanced fenced blocks, whitespace checks, corrected source-manifest comparison, and byte comparison confirming that historical quality-suite.md is unchanged. Raw reports retain intentional Markdown hard-break spaces as part of their verbatim outputs. Link and structure checks include the final saved reports.

No application code, production remediation, or proposed matrix was executed. The output traces do not independently prove the timing of simulated phases, effective tool-access isolation, worker reconstruction, or scheduling. Those need the separate harness probes in the evaluation plan.

Input/output token counts and comparable elapsed-time measurements were not collected. No symbolic-notation variant was executed. The full runtime package grew even though the main skill became shorter; see the [decision record](../../../docs/decisions/2026-12-11-mpdd-v3.3-protocol-refactor.md) for word counts and the maintenance trade-off.
