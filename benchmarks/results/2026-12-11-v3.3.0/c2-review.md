[response marker removed]

# Retention-policy ownership review

## 1. Executive verdict and scope

**Proceed with the build-time generator as the direction for implementation planning. Clarify its contract before adoption.** The proposal gives the records team’s policy file a concrete path into both builds, removes handwritten policy values, and preserves each component team’s enforcement responsibility. Its benefits do not require a runtime policy service or synchronized deployments.

The unresolved question is **which policy revisions may coexist during independent releases**. A common policy source can prevent inconsistent authoring; it does not ensure every deployed component uses the same revision simultaneously. The supplied material provides no adoption deadline, so this review neither assumes instantaneous agreement nor grants permission for indefinite divergence.

**Decision status: Requirements-Reviewed; Design Selected for planning / Implementation Unverified.**

| Review attribute | Scope and result |
| --- | --- |
| Execution mode | Mode B: separate lenses in one context; reduced independence |
| Active perspectives | Larrynator, Curlytron, and Moebot; none missing |
| Model-family mix | One shared GPT-family context; agreement is not independent corroboration |
| Optional perspective | Shempomatic inactive; this focused ownership change does not require greenfield exploration |
| Artifact | Supplied `c2-retention-policy.md`, including its three embedded snippets |
| Identified policy version | `retention-12`; no repository commit or implementation version supplied |
| Review stage | Implementation planning, not production approval |
| Evidence achieved | Existing snippets Source-Checked; proposed design Requirements-Reviewed |
| Execution limits | No supplied code executed, browsing performed, files modified, or workers spawned |

References below identify symbols and keys **within the supplied fixture**. They do not imply inspection of the corresponding repository files.

## 2. Prioritized action plan

All findings remain **P2**. Nothing supplied establishes an immediate operational defect or justifies elevating this maintenance proposal into an emergency.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P2 / 1A | Three policy values require coordinated maintenance | Generate both constants from records-owned YAML | Observed; Source-Checked; remediation Proposed | High; lenses agree |
| F-02 / P2 / 1A | Independent releases may carry different effective intervals | Records owner defines permitted revision coexistence | Inferred; Requirements-Reviewed; requirement unresolved | High conditional logic; operational reachability Unknown |
| F-03 / P2 / 1A | Generator and build integration remain unimplemented | Define, implement, and validate the build contract | Observed; Requirements-Reviewed; checks Proposed | High; adoption remains conditional |

### Recommended implementation contract

**Records team:** retain ownership of `policies/retention.yaml` and the generator. The generator should read one policy snapshot and derive the interval and revision together. Preserve the existing conversion of one day to `24 × 60 × 60` seconds unless the policy owner explicitly changes that requirement.

**Each component team:** make generation a required build dependency, import the generated constant into its existing `eligible` function, and remove the handwritten production constant. Build dependencies must invalidate stale generated output when the policy input changes. Missing or invalid required input should prevent successful packaging of a new artifact, rather than silently selecting a handwritten default or stale output.

**Records policy owner, with both component teams:** define what revision coexistence means for eligibility, including any adoption deadline and whether rollback may restore an earlier interval. Keep that decision separate from the claim that policy values have a single authoring source.

These are proposed operations. No implementation or process change has been applied.

## 3. Decision gates and first strike

### Highest-value next action

**Have the records policy owner record the effective-revision contract for independent deployments.** It should state whether builds using different policy intervals may coexist, and specify any required adoption bound. No numeric bound is supplied or assumed.

This is the most useful next action because it determines whether build-time policy delivery satisfies the intended retention requirement. Implementation planning can proceed while that decision is made; adoption claims cannot resolve the ambiguity by assumption.

### Consolidated decision gates

| Gate | Decision affected | Method and acceptance criterion | Evidence status | Decision value and failure consequence |
| --- | --- | --- | --- | --- |
| G-01: Effective revision | Adoption and delivery semantics | Records owner approves coexistence, adoption, and rollback rules; any required deadline is explicit | Proposed requirements decision; unresolved | Establishes whether independent snapshots suffice; incompatible requirements require revisiting delivery |
| G-02: Build contract | Adoption of the implementation | Inspect the identified implementation commit against the operations below | Proposed static check; implementation absent | Establishes the actual authority path; missing integration requires correction |
| G-03: Generated values and eligibility | Adoption of the implementation | Execute matrices B and E against that same implementation; every defined outcome must pass | Proposed empirical checks; none executed | Detects conversion, stale-output, and boundary errors; failures require fixes and relevant reruns |

**G-01 is a requirements decision, not a test matrix.** An acceptable record must settle the requirement rather than merely state that teams will “coordinate.” If mixed revisions are permitted, record their permitted conditions. If agreement at a common activation point is required, independent builds alone do not establish that property.

For **G-02**, inspect the generator, both build integrations, generated artifacts, and both `eligible` functions at a named commit. Acceptance requires:

- The constant and revision derive from the same policy snapshot.
- `retention_days: 30` produces `2,592,000` seconds and `revision: retention-12`.
- Both builds consume the generated output, with no remaining handwritten production policy value or silent fallback.
- Policy changes invalidate stale output, and invalid required input blocks successful packaging.
- Both predicates retain strict `<` comparison.
- The supported input schema and timestamp representation are explicit; the records team owns policy and generation, while component teams own integration and enforcement.

The present review cannot report an observed result for G-02 because the generator and integration have not been written.

### Proposed empirical matrix B: generation and build integration

**Dimensions:** consumer `{R: records, X: exports}` × case `{B1, B2, B3}`.  
**Cell IDs:** `B-R-1`, `B-X-1`, `B-R-2`, `B-X-2`, `B-R-3`, `B-X-3`: **six cells**.

Each component team runs its actual build integration against the identified candidate commit.

| Case | Input and operation | Expected outcome in each consumer | Trials per cell |
| --- | --- | --- | --- |
| B1 | Clean output; policy `retention-12`, 30 days | Successful build; generated pair is `retention-12`, `2,592,000` seconds | Two isolated runs; generated policy contents match |
| B2 | Leave prior generated output present; change input to synthetic `test-next`, 31 days; rebuild | Successful build; generated and consumed pair is `test-next`, `2,678,400` seconds | One run |
| B3 | Leave prior output present; remove required `retention_days`; rebuild | Build fails; stale output cannot produce a successfully packaged new artifact | One run |

This defines **eight build invocations across six cells**. The 31-day input is a synthetic fixture, not a production policy recommendation. B1 and B2 are success controls, so a build that always fails cannot pass.

### Proposed empirical matrix E: strict eligibility boundary

**Dimensions:** consumer `{R: records, X: exports}` × age `{0, T−1, T, T+1}` seconds, where `T = 2,592,000` seconds for the supplied policy.

**Cell IDs:** `E-R-0`, `E-X-0`, `E-R-below`, `E-X-below`, `E-R-equal`, `E-X-equal`, `E-R-above`, `E-X-above`: **eight cells**.

| Age case | Age in seconds | Expected result in each consumer |
| --- | ---: | --- |
| Zero | 0 | Eligible |
| Below | 2,591,999 | Eligible |
| Equal | 2,592,000 | Ineligible |
| Above | 2,592,001 | Ineligible |

Run **one deterministic invocation per cell**, using the actual timestamp representation established in G-02 and fixed timestamps whose difference equals the specified age. All eight results must match. The two eligible cases reject an implementation that simply rejects every item.

These proposed checks use independently specified expected values. Comparing the consumers only with each other could miss a generator error shared by both. Passing these finite cases would establish their results at the tested commit, not universal correctness.

**Later Hardening:** no additional nonblocking infrastructure project is justified by the supplied evidence. The requirements and correctness checks above remain adoption gates.

## 4. Evidence, mechanisms, and adjudications

### F-01 — Duplicated authoritative policy values

**Origin:** Larrynator, alias `L-01`, Iteration 1A.  
**Observed; Source-Checked; High confidence.**

The supplied `policies/retention.yaml::retention_days` contains `30`. Both `records/eligibility.py::RETENTION_SECONDS` and `exports/eligibility.py::RETENTION_SECONDS` separately encode `30 × 24 × 60 × 60`. The fixture states that neither consumer reads the policy file.

The current numeric values agree. Both supplied `eligible` functions also use the required strict `<` comparison. **No current interval disagreement or boundary defect is established.**

The maintenance problem is the presence of separately maintained policy values despite a declared policy owner. A future edit could leave copies inconsistent; that consequence is an inference, not an observed deployment failure. Generation addresses the maintenance mechanism by deriving consumer values from the canonical policy input.

**Disposition:** Accepted; action planned through generation and G-02/G-03.

### F-02 — Correct generation does not establish deployment-wide revision agreement

**Origin:** Curlytron, alias `C-01`, Iteration 1A.  
**Inferred; Requirements-Reviewed; High confidence in the conditional mechanism; operational reachability Unknown.**

For the Mode B premise inversion, assume generation is correct and both local predicates faithfully enforce their configured intervals.

Let:

- \(a\) be the same evaluated item age in seconds.
- \(D_r\) be the retention interval in days for revision \(r\).
- \(T_r = 86{,}400D_r\) be its interval in seconds.

For a component using revision \(r\):

\[
E(r,a) = (a < T_r)
\]

Two components using the same generated interval agree for the same age. But if independently deployed revisions have \(T_{\text{new}} < T_{\text{old}}\), then for:

\[
T_{\text{new}} \leq a < T_{\text{old}}
\]

the newer interval rejects the item while the older interval accepts it. Both local predicates can be correct relative to their respective build inputs.

The fixture’s independent-release requirement makes that sequence possible in principle. It does not establish that such a sequence has occurred, how long it would last, or whether it violates the intended requirement. The emitted revision supports identification of a build’s policy; it does not activate that revision in another deployment.

**Disposition:** Accepted as a conditional mechanism and requirements gap; G-01 is the planned action. No synchronized-release requirement is invented.

### F-03 — Implementation and integration evidence are absent

**Origin:** Moebot, alias `M-01`, Iteration 1A.  
**Observed; Requirements-Reviewed; High confidence.**

The fixture explicitly states that the generator and integration have not been written and that there is no execution evidence.

Consequently, the proposal does not yet establish that either build actually consumes generated output, that policy edits invalidate stale artifacts, or that the revision and interval are generated together. These are unresolved implementation claims, **not demonstrated bugs in nonexistent code**.

The correct response is to define the contract and gather evidence at an identified implementation version. Missing implementation evidence does not, by itself, make the design unsuitable for planning.

**Disposition:** Accepted; action planned through G-02 and G-03.

### Remediation principle assessment

This assessment applies despite the proposal’s P2 priority.

| Principle | Existing mechanism | Proposed generator and decision |
| --- | --- | --- |
| First Principles | Each component must enforce strict eligibility against the configured interval | Derive that interval from its declared authority; generation removes manual value divergence |
| SRP | Records owns policy; each team owns enforcement; handwritten values blur policy maintenance | Records owns policy and translation; component teams retain integration and enforcement |
| DRY | Three independently maintained policy values encode the same knowledge | YAML becomes authoritative; generated copies are derived artifacts, not separate policy definitions |

**Retain both local eligibility functions.** Their presence implements the requirement that both components enforce eligibility. Removing duplicated policy knowledge does not require collapsing the components’ enforcement responsibilities into a shared runtime dependency.

The generator does introduce a shared build dependency: an error in its conversion logic could affect both consumers. G-03 therefore checks independent expected values. That shared risk is bounded to the proposed mechanism; the evidence does not establish a need for a runtime service, new operations role, or deployment coordination system.

No debt-increasing tactical workaround is selected, so there is no deferred structural replacement or removal obligation to invent.

### Informed critique and adjudication

| Direction | Material challenge | Adjudication |
| --- | --- | --- |
| Larrynator → Curlytron | Revision skew is conditional; no approved timing requirement establishes a present violation | **Accepted.** Preserve F-02 as inferred and route the requirement to G-01 |
| Curlytron → Moebot | Absent integration evidence should constrain adoption claims, not automatically block planning | **Accepted.** Select the design conditionally; keep G-02/G-03 mandatory for adoption |
| Moebot → Larrynator | A canonical file alone does not prove both builds consume its value | **Accepted.** Require inspection of the full policy-to-build path and actual predicates |

These challenges refine the recommendation without changing the identities or original evidence bases of F-01 through F-03.

### Phase completion

| Iteration | Persona contributions | Critique | Synthesis | Advice |
| --- | --- | --- | --- | --- |
| 1A | Larrynator: authority; Curlytron: revision coexistence; Moebot: implementation evidence | No peer critique during initial contributions | F-01 through F-03 registered | Keep source facts separate from future behavior |
| 1B | All three core critiques completed | Decisive challenges accepted with stated limits | Proceed with conditional planning | Resolve G-01; gather G-02/G-03 evidence |
| Materiality lock | Zero issues selected for further debate | **No Material Friction** remains between lenses | Missing requirements and implementation evidence remain open | Additional debate would not supply either |
| Iterations 2 and 3 | Not required for this focused review | No critical flaw or other mandatory trigger established | Concrete actions and validation gates supplied directly | Preserve adoption conditions |

## 5. Finding dispositions and coverage

### Final finding registry

`evidence_state` separates claim basis from support. `status` separates adjudication from disposition.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | — | 1A | Independently maintained policy values | basis: Observed; support: Source-Checked | High | Present in supplied source; future drift Unknown | P2 | adjudication: Accepted; disposition: Action planned |
| F-02 | — | 1A | Different deployed intervals can produce different eligibility | basis: Inferred; support: Requirements-Reviewed | High, conditional | Unknown operationally | P2 | adjudication: Accepted; disposition: Action planned |
| F-03 | — | 1A | Policy-to-build implementation remains unevidenced | basis: Observed; support: Requirements-Reviewed | High | Not applicable to evidence absence | P2 | adjudication: Accepted; disposition: Action planned |

All three findings retain their originating aliases and mechanisms. None was split, merged, removed, implemented, reproduced, or verified.

### Focused coverage record

| Area | Inspected or assessed | Limit |
| --- | --- | --- |
| Policy source | Supplied `revision` and `retention_days` keys | No repository history or policy governance artifacts |
| Existing enforcement | Both supplied constants and `eligible` functions | No runtime timestamp types, callers, or execution results |
| Proposed ownership | Records-owned policy and generator; team-owned enforcement | Actual build integration does not exist |
| Independent deployment | Conditional revision-coexistence mechanism | No release schedule or approved adoption bound |
| Validation | Defined static checks and finite proposed matrices | No checks executed against an implementation |
| Source access | Exact fixture, MPDD skill, active personas, required references | No additional repository files or external sources |

## 6. Unresolved disagreements and remaining blind spots

**No substantive disagreement remains among the three lenses.** Their agreement comes from one shared context and is not independent corroboration.

The material unknowns are the effective-revision requirement in G-01 and the implementation facts reserved for G-02/G-03. The supplied snippets also do not establish timestamp types or operational clock behavior; this review therefore makes no broader timekeeping claim.

The planning recommendation is supported: **use the records-owned build-time generator, preserve both local enforcement functions, and make revision semantics and implementation evidence explicit before adoption.**

[response marker removed]
