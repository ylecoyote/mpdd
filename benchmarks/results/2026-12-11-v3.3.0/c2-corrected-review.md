💠‍🌐

# Retention policy review

## 1. Executive verdict and scope

**Recommendation: revise the proposal’s contract and proceed with the build-time-generator direction for implementation planning.**

The proposal addresses the demonstrated maintenance problem: the records team owns the policy, but both consumers independently encode its value. Generating the interval and revision from the records-owned policy file would remove those handwritten copies while preserving each component team’s enforcement responsibility. The supplied proposal does not add runtime infrastructure or a new operations role. These are reasons to retain the proposed design direction. [Fixture](sandbox:/workspace/scratch/e897b319847d/mpdd/benchmarks/fixtures/c2-retention-policy.md), lines 5 and 32.

Two matters require explicit treatment in the plan:

1. **Policy adoption:** decide which combinations of deployed revisions are acceptable during independent releases, including rollback. The current requirements do not establish an adoption deadline or require simultaneous activation.
2. **Build correctness:** specify how each build obtains, validates, generates, and consumes the matching interval and revision, including stale-output and input-error behavior.

The planning decision is **Requirements-Reviewed — Design Selected / Implementation Unverified**. The supplied eligibility snippets are **Source-Checked**. No generator, integration, build, or test has been executed, and this review does not establish adoption or production readiness.

| Review dimension | Scope |
| --- | --- |
| Execution mode | Mode B: separate lenses in one context |
| Active roster | Larrynator, Curlytron, Moebot |
| Missing required contributions | None |
| Optional persona | Shempomatic omitted; this focused maintenance decision does not require greenfield exploration |
| Model-family mix | One model, GPT-6 Astra Pro; reduced independence |
| Artifact version | Supplied fixture; policy revision `retention-12`; proposed generator has no implementation version |
| Breadth | Focused static and requirements review |
| Evidence limits | Supplied material only; no execution, browsing, modifications, or production observations |

All `fixture:L…` references below identify lines in the linked fixture. Embedded component paths identify supplied excerpts, not separately inspected repository files.

## 2. Prioritized action plan

The P1 entries below indicate decision leverage. They do not establish a production incident or change the proposal’s stated P2 maintenance purpose.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-03 / P1 / 1A | Revision-adoption timing is unspecified | Records owner approves acceptable deployed revisions and transition rules | Observed; Requirements-Reviewed; decision unresolved | High; no remaining dissent |
| F-02 / P1 / 1A | Independent releases can retain different intervals | Make rollout and rollback satisfy F-03’s approved contract | Inferred; Requirements-Reviewed; action Proposed | High conditional confidence; occurrence unknown |
| F-01 / P2 / 1A | Consumers duplicate the policy’s interval | Generate interval and revision; retain local eligibility functions | Observed; Source-Checked; remediation Proposed | High; all lenses support direction |

### Concrete planning changes

**Records team:** retain ownership of `policies/retention.yaml` and the generator. Define the policy schema, interval units, revision rules, accepted value domain, and treatment of invalid input. The supplied implementation uses fixed 24-hour days; preserving that conversion is the baseline unless the policy owner explicitly changes the requirement. `fixture:L10`, `fixture:L11`, `records/eligibility.py::RETENTION_SECONDS`, and `exports/eligibility.py::RETENTION_SECONDS`.

**Each component team:** own its build integration, import of the generated values, local `eligible` function, and deployment. The generated interval and revision should come from the same policy snapshot. Changes to the policy input must invalidate the relevant build output; input or generation failures must prevent a successful releasable build from silently using an obsolete literal or stale generated result.

**Policy owner with both component teams:** decide what “the same retention rule” requires across separately deployed versions. Record when a new revision becomes effective, whether a mixed-revision period is acceptable, any maximum duration, permitted rollback revisions, and who acts when adoption falls behind. This uses the named teams; it does not presume a new operational role.

All these changes are **Proposed**. The existing generator and build integration are explicitly unwritten. `fixture:L34`.

## 3. Decision gates and first strike

### First strike

**Have the records policy owner and both component teams approve one concrete revision-transition example before finalizing the build integration contract.**

For example, use a **hypothetical** reduction from 30 days to 7 days and an item aged 20 days. During a staggered release, a correctly implemented old revision permits the item and a correctly implemented new revision denies it.

Ask whether that mixed result is permitted, for how long, from which effective event, and what happens if the second deployment fails or a component rolls back. The example is an analytical witness, not an observed incident or a proposed policy change.

**Expected decision value:** this distinguishes a generator that satisfies the intended policy contract from a generator that only removes duplicate constants. It resolves the highest-leverage ambiguity without requiring implementation or production experiments.

### Consolidated gates

| Gate | Decision affected | Method | Acceptance criterion | Current evidence | Failure consequence |
| --- | --- | --- | --- | --- | --- |
| DG-1 | Final design contract and adoption | Policy-owner decision with both teams | Approved revision-transition and rollback contract | Requirements-Reviewed; unresolved | Revisit any design incompatible with the approved contract |
| DG-2 | Implementation adoption | Inspect final generator, build rules, imports, and artifacts | One policy source; correct, matching values; declared regeneration and failure paths | Proposed; artifacts absent | Correct integration before adoption |
| DG-3 | Implementation adoption | Execute the defined build and eligibility cases | Every named case produces its specified result | Proposed; unexecuted | Correct implementation and rerun affected cases |

#### DG-1 — Resolve revision semantics

The acceptance document must distinguish the following possibilities rather than silently choosing one:

| Approved requirement | Consequence for the proposed generator |
| --- | --- |
| Per-release policy snapshots are acceptable | Generator fits, provided revision identity and release behavior are explicit |
| Both components must converge within an approved interval | Generator needs a release process that meets that interval |
| Every decision must immediately use one globally effective revision | Independent build snapshots alone do not establish that guarantee |

A convergence interval, if required, is **unknown**. Its start event, end condition, units, failure response, and supporting evidence must be specified by the responsible owner. No deadline is invented here.

If a bounded adoption requirement is selected, evidence that the release process meets it remains an **adoption gate**. The timing validation protocol cannot be finalized until that requirement and its failure model are approved; agreement on a deadline is not evidence that it can be met.

#### DG-2 — Inspect the implementation when it exists

Against an identified final source revision and its generated build artifacts, inspect these specific relationships:

- `policies/retention.yaml::{revision, retention_days}` supplies the generated interval and revision as one pair.
- Both component builds declare the policy and generator as relevant inputs.
- Both `eligible` functions consume their generated constant; no handwritten interval remains on their decision path.
- The generated output preserves the chosen unit conversion and the strict `<` comparison.
- Invalid or unavailable input cannot produce a successful releasable artifact by silently accepting stale output.
- Policy revisions have an approved identity rule, so a revision label is meaningful evidence of the policy it represents.

**Expected decision value:** establishes the intended ownership and data flow in the actual implementation. Static inspection alone does not demonstrate successful builds or runtime behavior; DG-3 supplies the corresponding executable checks.

#### DG-3 — Proposed executable cases

The following is a bounded correctness check, not a reliability or performance claim. Run it against the same final implementation revision inspected in DG-2.

**Build matrix B: eight cells.** Cross each of two components—records and exports—with four input states. Each cell has one deterministic execution. Thus the cell IDs are `B-R-A` through `B-R-D` and `B-E-A` through `B-E-D`.

| Input state | Setup and operation for each component | Required outcome |
| --- | --- | --- |
| A | Clean build using `retention-12`, 30 days | Emit `2,592,000` seconds and `retention-12`; consumer uses that pair |
| B | After A, change to synthetic `retention-test-31`, 31 days; rebuild with prior output cached | Emit `2,678,400` seconds and the new revision; stale output is not selected |
| C | After A, remove the required policy input and rebuild | Build fails; no successful releasable artifact silently uses cached policy |
| D | After A, replace policy input with malformed YAML and rebuild | Build fails; no successful releasable artifact silently uses cached policy |

The 31-day revision is a **Provisional synthetic test fixture**, not an approved production change. States C and D deliberately begin with existing output so that the check can detect stale fallback.

**Eligibility matrix E: six cells.** Cross the two components with these three elapsed ages, using the valid 30-day generated output from state A. Each cell has one deterministic execution. Cell IDs are `E-R-1` through `E-R-3` and `E-E-1` through `E-E-3`.

| Age case | Elapsed age, seconds | Expected `eligible` result in each component |
| --- | ---: | --- |
| 1 | 2,591,999 | `True` |
| 2 | 2,592,000 | `False` |
| 3 | 2,592,001 | `False` |

Use the implementation’s supported timestamp representation to construct these ages. The mathematical model assumes that subtraction produces elapsed seconds on a common time basis; that caller contract has not been established from the excerpts.

Acceptance requires **all eight build cells and all six eligibility cells** to match their expected outcomes. The eligible case is a success control against an implementation that rejects every item. These checks are **Proposed**, with no results supplied or inferred.

**Later hardening:** broader generated-input fuzzing can follow once the schema is approved. Its timing does not remove the correctness, build-integration, or adoption-contract gates above.

## 4. Evidence, mechanisms, and adjudications

### F-01 — Duplicated interval ownership

**Observed; Source-Checked; High confidence.**

The policy file declares `retention_days: 30`, while both `RETENTION_SECONDS` definitions independently encode `30 * 24 * 60 * 60`. The consumers do not currently read the policy file. The three values currently agree; no present disagreement is demonstrated. `fixture:L5`, `fixture:L11`, `fixture:L17`, `fixture:L26`.

Both supplied `eligible` functions use the required strict comparison:

\[
E(a,T) = (a < T).
\]

For the supplied fixed-day conversion:

\[
T = 30 \times 24 \times 60 \times 60
  = 2{,}592{,}000\ \text{seconds}.
\]

Consequently, the expressions exclude exact equality under the stated elapsed-seconds model. There is no demonstrated boundary defect to repair. `records/eligibility.py::eligible`, `exports/eligibility.py::eligible`, `fixture:L20`, `fixture:L29`.

The maintenance issue is independently authored policy knowledge. The matching comparison functions can remain local.

### Proposal decision: First Principles, SRP, and DRY

The ownership change triggers this assessment despite its P2 priority.

| Principle | Existing mechanism | Proposed mechanism and assessment |
| --- | --- | --- |
| First Principles | Each consumer manually supplies the interval required by `age < interval` | Generation removes manual interval copies; it does not synchronize deployed revisions |
| SRP | Records owns policy; teams also maintain embedded policy values | Records owns policy and translation; component teams retain enforcement and integration |
| DRY | Policy knowledge is handwritten in the YAML and both constants | YAML becomes authoritative; generated copies are derived artifacts, not separate policy authorities |

The proposal offers a concrete improvement in policy ownership without requiring shared runtime state. Its cost is a shared generator and build dependency: an erroneous conversion could affect both consumers, and a broken generator could obstruct their builds. Those are **inferred design risks**, not observed faults in nonexistent code. DG-2 and DG-3 address that trade-off.

Keeping local enforcement is compatible with the goal. Centralizing the interval does not require centralizing every use of the interval. In particular, both components must continue enforcing their own eligibility boundary; deleting one enforcement point would not satisfy the supplied requirement.

### F-02 — Different deployed revisions can yield different decisions

**Inferred; Requirements-Reviewed; High confidence in the conditional mechanism; production occurrence Unknown.**

Assume the generator correctly produces each revision’s interval. If records deploys a changed revision before exports, the components can temporarily use different generated constants because releases remain independent. `fixture:L32`.

For the hypothetical reduction described in the first strike:

\[
T_{\text{new}} = 7\text{ days}
\leq a = 20\text{ days}
< T_{\text{old}} = 30\text{ days}.
\]

The old predicate returns true and the new predicate returns false. This demonstrates a possible mixed-revision decision state, conditional on that policy change and deployment sequence. It does **not** establish that such a state occurred or violates an approved rollout requirement.

The distinction is decisive: **one authoritative source prevents separately authored policy values; it does not, by itself, guarantee simultaneous adoption.**

### F-03 — The adoption requirement is missing

**Observed; Requirements-Reviewed; High confidence.**

The fixture explicitly states that there is no approved requirement for how quickly separately deployed components must adopt a new revision. `fixture:L34`.

Therefore, neither of these conclusions is supported:

- “Any mixed-revision deployment is necessarily a policy violation.”
- “Independent releases may remain on different revisions indefinitely.”

The policy owner must resolve the requirement. That unresolved choice limits the adoption decision while still allowing conditional implementation planning.

### Separate lens contributions and informed critique

| Phase | Lens contribution or challenge | Adjudication and consequence |
| --- | --- | --- |
| 1A — Larrynator | F-01 identifies duplicate policy values; the strict comparison matches the supplied boundary | Supports generation without changing eligibility semantics |
| 1A — Curlytron | Assuming perfect generation, F-02 identifies divergence across independently deployed revisions | Preserves adoption as a separate requirement |
| 1A — Moebot | F-03 identifies missing rollout requirements; unwritten implementation cannot be accepted on agreement alone | Requires explicit gates without rejecting planning |
| 1B — Larrynator → Curlytron | Different revisions are possible, but unapproved timing semantics prevent declaring every mixed state invalid | **Revised:** F-02 is conditional divergence, not an established violation |
| 1B — Curlytron → Moebot | Missing execution evidence does not itself make this build-time design unsuitable for planning | **Accepted:** retain conditional selection; require evidence for adoption |
| 1B — Moebot → Larrynator | A canonical file does not prove regeneration, correct imports, or rejection of stale output | **Accepted:** add concrete integration and executable gates |

**Materiality lock: No Material Friction.** Zero issues require a further debate round. The unresolved policy choice needs an owner’s decision, and the unbuilt implementation needs evidence; another exchange cannot supply either.

Iteration 2 is skipped. Iteration 3 is not triggered: this is a focused review, no critical architectural or operational defect is established, and no greenfield alternative is selected. Required actions, proposal assessment, finding dispositions, and decision gates remain included.

There is no substantive unresolved dissent among the lenses. Their agreement is neither independent corroboration nor verification.

## 5. Finding dispositions and coverage

### Complete focused finding registry

Within `evidence_state`, **basis** and **support** are separate. Within `status`, **adjudication** and **disposition** are separate.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | None | 1A | Independently handwritten retention values | basis: Observed; support: Source-Checked | High | Present in supplied excerpts | P2 | adjudication: Accepted; disposition: Action planned |
| F-02 | None | 1A | Independent deployment can preserve different generated intervals | basis: Inferred; support: Requirements-Reviewed | High, conditional | Production occurrence Unknown | P1 | adjudication: Revised; disposition: Action planned |
| F-03 | None | 1A | Revision-adoption requirement is absent | basis: Observed; support: Requirements-Reviewed | High | Not applicable | P1 | adjudication: Accepted; disposition: Unresolved |

**Provenance and history:** F-01 originated as Larrynator’s `L-01`; F-02 as Curlytron’s `C-01`; F-03 as Moebot’s `M-01`. During 1B, F-02’s interpretation was narrowed to conditional mixed-revision divergence. Its mechanism, inferred basis, and identity remain unchanged. No findings were merged, deleted, or implemented.

“Action planned” records the concrete recommendations in this report, not applied changes or implementation commitments.

### Coverage record

| Area | Work completed | Limit |
| --- | --- | --- |
| Policy and ownership | Inspected supplied policy keys and ownership requirements | No other policy history inspected |
| Existing enforcement | Inspected both constants and `eligible` expressions | No caller or timestamp-contract inspection |
| Proposed generator | Reviewed described inputs, outputs, ownership, and release model | Implementation absent |
| Evidence anchors | Rechecked the exact fixture with line numbers | Only the permitted fixture inspected |
| Validation | Defined decision, artifact, build, and boundary checks | No supplied code, builds, or tests executed |
| External material | None consulted | No browsing |
| Changes | None applied | Review only |

## 6. Remaining unknowns

The material unknowns are the revision-adoption contract in **DG-1** and the implementation evidence required by **DG-2/DG-3**. Timestamp representation, the full build environment, and production deployment behavior are outside the supplied evidence.

The recommended direction remains the records-owned build-time generator. The most useful next action is the concrete policy-transition decision: it determines whether the proposed independent-release model meets the intended requirement and what evidence later adoption must provide.

💠‍🌐