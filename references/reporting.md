# Decision-Focused Reporting

## Report Structure

Write the final report in two parts. Part 1 is for the person who must act on the review. Part 2 is the record that supports it. A reader who stops after Part 1 must be able to act. A reader who audits Part 2 must find everything accounted for.

## Part 1: Decision Brief

Write the brief last, from the finished record, for a reader who knows the task and nothing about this protocol.

1. **Recommendation:** the decision in one or two sentences, with its main condition.
2. **Why:** the few reasons the decision turns on, most important first. Give each reason's mechanism and consequence.
3. **What to do:** the actions in order, each concrete enough to start. Mark the first one. Say which actions block the decision and which can wait.
4. **What would change this:** the facts or results that would reverse or weaken the recommendation.
5. **How far to trust it:** one short paragraph. Say what was examined and how (read, run, or neither), what was not examined, and any dissent that bears on the decision.

Rules for the brief:

- Use plain language. Do not use finding IDs, persona names, phase or round labels, gate codes, matrix names, or evidence-label terms. Write "read in the source but not run", not "Source-Checked".
- Add no claim and soften no caveat. The brief selects and orders what the record holds. Where the record marks a mechanism as inferred or a fix as untested, say so in plain words.
- Include every action that blocks the decision. Leave lower-priority items to the record, and say in one sentence how many there are and of what kind.
- State each figure and threshold with what it measures, where it is used.
- Keep the brief as short as the decision allows. As a guide, most fit in 600 to 1,200 words. A longer brief should be longer because of the decision, not because of the process.
- End with one line that points to the record.

## Part 2: Review Record

The record may use IDs and labels freely. Do not repeat the brief's prose in it.

1. **Verdict & Scope:** restate the verdict in one line. State execution mode, active and missing personas, model-family mix, artifact/version, intended breadth, coverage limits, and achieved evidence/verification scope.
2. **Prioritized Action Plan:** show findings, concrete actions, evidence status, and material dissent.
3. **Decision Gates & First Strike:** give the consolidated validation plan, stating when its gates had no persona review, and the single highest-value next command, patch, experiment, or check with its expected decision value.
4. **Evidence, Mechanisms & Adjudications:** explain the decisive findings, relevant alternatives, substantive challenges, Accepted/Revised/Rejected outcomes, and changes to the recommendation.
5. **Finding Dispositions & Coverage:** account for every registered finding. Include the complete findings appendix and coverage ledger for comprehensive reviews; keep focused records proportionate to their scope.
6. **Unresolved Disagreements & Remaining Blind Spots:** report material unknowns and shared-family limitations. Reference already-described gaps rather than repeating them. State none identified when appropriate; do not invent two or three items.

Keep the depth needed to assess the decision. Provide full-width phase-by-phase review records when explicitly requested or required for an audit trail; otherwise preserve the decisive claim/evidence/challenge/adjudication trace without repeating every contribution. Do not equate a shorter presentation with less coverage.

## Synthesis Table

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Concrete mechanism; details under F-01 | Operation and responsible component | Inferred; Source-Checked; fix Proposed | Medium; named dissent |
| F-02 / P2 / 2 | Separate mechanism and consequence | Structural change and guardrail | Exact check status and target | High; one persona not asked |

Keep table cells compact, targeting at most 15 words each. Do not put HTML line breaks, multiline lists, or long procedures inside cells. Put detailed operations, derivations, and matrices below the table and reference their stable labels. Brevity must not erase mechanisms.

For requirements-only selection, use Requirements-Reviewed and Design Selected / Implementation Unverified. Do not present an overall highest evidence label as if every finding or remediation achieved it.

## Evidence-Preserving Completion Check

Before presentation:

- Preserve every finding's ID, meaning, original evidence basis, history, and explicit disposition. Do not merge observed and inferred mechanisms into one unqualified statement.
- Preserve the actor, transition, and concrete failure mechanism, or link to the detailed finding containing them. For acceptance claims, also preserve the responsible component, remediation operations, limits, ownership, and failure response.
- Define every referenced matrix, oracle, invariant, formula symbol, and acceptance threshold within the final report. A reference only to the debate, “above,” “same oracle,” or “as before” is insufficient.
- Confirm that each anchor behind the verdict was re-read at adjudication, and name any that was not.
- Check each "consensus" label against the last recorded position of every active persona. Include decisive adjudications and named dissent. Preserve actual architectural trade-offs, intentional principle deviations, and debt-increasing remediation obligations.
- Keep unresolved adoption/release conditions in Decision Gates, confirm that each one is traced to a criterion or case that tests its mechanism, and label proposed checks honestly.
- When Shempomatic was active, account for every concept label with its recorded outcome.
- Check the brief against the record. Each statement in the brief traces to a recorded finding or adjudication, each blocking gate appears in the brief as an action, and no evidence status is stronger in the brief than in the record.
- For a partial run, identify the unavailable contribution, uncompleted phase, and decisions that remain unsupported. Do not imply full protocol completion.

## Comprehensive Coverage

Maintain the complete findings appendix outside persona discussion caps. Include inspected and excluded areas, searches performed, checks executed or skipped, insufficient-evidence findings, and unresolved coverage gaps. Do not call a review comprehensive or exhaustive without a supporting ledger.

A focused review still accounts for every material finding it discovers within scope. Its capture record does not imply broader coverage.
