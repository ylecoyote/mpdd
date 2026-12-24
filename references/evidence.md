# Evidence and Findings

## Contents

- Anchoring and claim basis
- Registry and history
- Remediations and checks
- Adjudication and synthesis

## Anchoring and Claim Basis

Use Artifact Mode for code, configuration, and specifications: cite exact filepath:line, symbol, or configuration keys and the concrete failure or transition. In Strategy Mode, use quantitative bounds, explicit bottlenecks, sourced precedents, or falsifiable assumptions. Use both in Hybrid Mode.

Label decisive claims Observed, Inferred, or Assumed. A source can establish a configuration value while its operational consequence remains inferred. Report confidence (High, Medium, Low) independently of priority. Cite external factual and historical claims; identify unsourced recollections as unverified. Validate the anchors that determine the verdict: at adjudication the orchestrator re-reads each cited source behind a decisive claim. A worker's citation alone leaves support Unreviewed; that re-reading moves it to Source-Checked.

State units and formal-model boundary conditions, including initial state, constant-rate assumptions, and nominal versus operational bounds. Do not derive a requirement, capacity, or threshold from a figure the analysis has found invalid or merely nominal for that purpose, even as a conditional example. Keep reachability, exploitability, or feasibility Unknown when evidence does not establish them. Use Not applicable when the dimension genuinely does not apply, rather than pretending it is known.

## Registry and History

Keep this compact nine-column view:

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status

Give the existing aggregate columns explicit meanings:

- **evidence_state.basis:** Observed, Inferred, or Assumed.
- **evidence_state.support:** Unreviewed, Requirements-Reviewed, or Source-Checked.
- **status.adjudication:** Pending, Accepted, Revised, or Rejected.
- **status.disposition:** Unresolved, Action planned, Implemented, Deferred, Risk accepted, Duplicate, or Rejected.

These are distinct dimensions, not a single ordered ladder. They can be rendered as labeled text inside the two aggregate columns or as structured subfields; do not add mandatory numerical scores. Keep evidence anchors, worker aliases, history, remediation details, and checks in the detailed finding linked by its ID.

For example, F-07 can have basis Inferred, support Source-Checked, adjudication Accepted, confidence Medium, priority P1, and disposition Action planned. Its fix can still be Proposed and its check unexecuted. Acceptance of a claim does not verify its remediation.

Rulings are made on challenges, and status.adjudication records what those rulings did to the finding's claim:

- A challenge ruled Accepted is upheld, Revised is upheld in part, and Rejected is not upheld.
- The finding is Accepted when its claim stands as registered: every decisive challenge was Rejected, or none was raised and its decisive anchors were re-read.
- The finding is Revised when an upheld challenge narrowed or changed the claim. Append the change to its history.
- The finding is Rejected when an upheld challenge defeats the claim.
- When several challenges were ruled differently, Rejected takes precedence over Revised, and Revised over Accepted.
- Leave the finding Pending, and say so, when it was neither challenged nor re-read.

- Assign each canonical finding the next unused F-01, F-02, and so on. Preserve worker-origin aliases when deduplicating.
- The orchestrator assigns each finding's priority at registration and may revise it at adjudication, recording the change. A persona may suggest a priority; a suggestion is not a ruling.
- Keep IDs, their original mechanisms, and provenance immutable. Do not recycle or repurpose them.
- Preserve the original record and append a concise dated or round-labeled update when evidence, confidence, wording, or disposition changes. The current view may change; history must not disappear.
- When splitting a finding, introduce submechanism IDs such as F-01a without moving an existing mechanism to a new ID. Keep the original parent's meaning and record the split.
- When merging duplicates after registration, retain all original IDs and aliases, with an explicit duplicate-of relationship. Give the merged record the disposition Duplicate and name the canonical ID, whose own disposition governs the action. Do not delete the earlier record.
- Keep observed and inferred mechanisms separate when their confidence or reachability differs. Shared priority must not transfer certainty.
- Register late findings with the next unused ID and route material ones into the lock or action plan. Discussion caps never limit capture within the declared scope.
- Give every finding a final disposition. Action planned means a concrete recommendation, not applied work. Implemented requires an applied-change record and still does not imply every check passed. Risk accepted requires a named decision-maker with authority over the risk and their rationale; neither a persona nor the orchestrator can accept risk on the user's behalf. Without that decision, use Unresolved or Deferred.
- Reject a supposedly complete synthesis when an ID changes meaning, a finding disappears, duplicate identity is ambiguous, or original evidence classification is lost.

When importing a v3.2 record with a scalar evidence/status label, retain that original label and populate only dimensions supported by the source. Mark missing dimensions unknown or pending; never infer verification or disposition from consensus.

## Remediations and Checks

Keep each material remediation and check associated with its target finding, claim, and artifact/version. Use stable local labels when referenced more than once. Record the operation proposed or applied; do not treat a finding's support state as its fix state.

| Label | Meaning |
| --- | --- |
| Proposed | A remediation, concept, or check is defined but has not been executed |
| Requirements-Reviewed | Supplied goals, constraints, and assumptions were reviewed; no implementation validation implied |
| Source-Checked | Relevant artifacts or external sources and decisive citations were inspected |
| Reproduced | The specific failure was demonstrated with recorded inputs or steps |
| Verified | The applicable stated check passed against the identified final artifact, with method and result recorded |

Requirements-Reviewed and Source-Checked are support values for a finding. Proposed, Verified, and Failed are states of a remediation or check. Reproduced records a demonstrated failure in the detailed finding; it does not change the finding's support value.

Record an executed failed check as Failed, not Proposed or Verified. A reproduced defect can coexist with an unverified fix. A passed unrelated or stale-version check cannot verify the final remediation. Preserve the check's scope and limitations; a source-only review does not establish runtime behavior.

For requirements-only design selection, report Requirements-Reviewed and Design Selected / Implementation Unverified. Merely reading a requirements document does not justify Source-Checked for implementation claims.

## Adjudication and Synthesis

Before locking issues and before final synthesis, explicitly adjudicate every decisive challenge as Accepted, Revised, or Rejected with its evidence basis. Apply the global Remediation Principle Check before selecting or rejecting architecturally consequential proposals, including proposals rejected during early critique. In the adjudication record, write that assessment before the ruling it supports. The final report may still lead with the verdict.

Mark a finding "consensus" only when every active persona supported its final mechanism, priority, and remediation. Otherwise name the dissenting persona and position, or name the persona who was not asked about the changed wording.

Shempomatic concepts are proposals, not findings. Label them C-1, C-2, and so on, and keep them out of the finding registry. Record each concept's selection, rejection, or revision in the adjudication record with its reasons. A risk raised about a concept is a finding and is registered.

Preserve material dissent. Agreement is neither independent corroboration in Mode B nor executed verification in any mode. Carry residual unknowns and decision consequences into the final action plan.

Use priority independently of confidence:

- **P0 — Blocker:** an established immediate release, decision, security, safety, or operational blocker requiring first action.
- **P1 — High leverage:** material risk or improvement that is not an established blocker.
- **P2 — Optimization:** longer-term simplification, hardening, or efficiency improvement.

Where these instructions call a finding, risk, or flaw critical, they mean P0.

A low-confidence catastrophic hypothesis may justify an urgent cheap falsification check. Do not describe the hypothesized defect as an established blocker without supporting evidence.

A finding that could block an adoption or release path, but is not established, keeps its P1 or P2 priority. The Decision Gate that tests it holds that path until the gate is answered. Report the finding with its gate named and state that the path is held by the gate, not by the priority.
